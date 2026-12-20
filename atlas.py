"""Local development POC. Parse Python, Java and JS/TS source as data; never import the target."""
import argparse
import ast
import hashlib
import json
import os
import re
import tempfile
import subprocess
import posixpath
from pathlib import Path

VERSION = 'poc-python-1'
SKIP = {'venv', 'env', '__pycache__', 'node_modules', 'vendor', 'dist', 'build', 'site-packages', 'target', 'coverage', 'out'}
SENSITIVE = re.compile(r'(secret|credentials?|private_key|password|tokens?)', re.I)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dump(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True) + '\n').encode()


def inventory(root):
    files = {}
    size = 0
    def fail(error):
        raise error
    for parent, dirs, names in os.walk(root, onerror=fail):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d not in SKIP
                         and not SENSITIVE.search(d) and not (Path(parent) / d).is_symlink()
                         and not (Path(parent) / d / 'pyvenv.cfg').exists())
        for name in sorted(names):
            if not name.endswith(('.py', '.java', '.js', '.jsx', '.ts', '.tsx')) or name.endswith(('.min.js', '.d.ts')) or name.startswith('.') or SENSITIVE.search(name):
                continue
            path = Path(parent) / name
            if path.is_symlink() or not path.is_file():
                continue
            with path.open('rb') as stream:
                data = stream.read(1024 * 1024 + 1)
            size += len(data)
            if len(files) >= 500 or len(data) > 1024 * 1024 or size > 16 * 1024 * 1024:
                raise ValueError('Inventory limit exceeded; choose a narrower root')
            files[path.relative_to(root).as_posix()] = data
    return files


def route_matches(pattern, url):
    parts, values = pattern.split('/'), url.split('/')
    return len(parts) == len(values) and all(a == b or (b and re.fullmatch(r'\{\w+\}', a))
                                             for a, b in zip(parts, values))


def web_facts(files):
    java = [p for p in files if p.endswith('.java')]
    if java:
        helper = Path(__file__).resolve().with_name('SpringMap.java')
        if helper.is_symlink() or not helper.is_file():
            raise ValueError('Missing trusted SpringMap.java')
        payload = b''.join(len(files[p]).to_bytes(4, 'big') + files[p] for p in java) + b'\xff' * 4
        with tempfile.TemporaryDirectory() as work:
            try:
                proc = subprocess.run(['java', '-Dfile.encoding=UTF-8', '--source', '17', str(helper)],
                                      cwd=work, input=payload, capture_output=True, timeout=30,
                                      env={'PATH': os.environ['PATH']})
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise ValueError('Spring parser needs JDK 17+ and must finish within 30s') from exc
        if proc.returncode:
            raise ValueError('Java syntax or JDK 17+ parser failure: ' + proc.stderr[:300].decode(errors='replace'))
        lines = {p: files[p].splitlines(keepends=True) for p in java}
        for row in proc.stdout.decode().splitlines():
            index, start, kind, name, *args = row.split('\t')
            path, line = java[int(index)], int(start)
            if kind == 'fn':
                args = [sha(b''.join(lines[path][line-1:int(args[0])]))]
            yield path, line, kind, name, *args
    parsers = {}
    for path, data in files.items():
        if path.endswith('.java'):
            continue
        ext = Path(path).suffix
        if ext not in parsers:
            try:
                from tree_sitter import Language, Parser
                if ext in ('.js', '.jsx'):
                    from tree_sitter_javascript import language
                elif ext == '.tsx':
                    from tree_sitter_typescript import language_tsx as language
                else:
                    from tree_sitter_typescript import language_typescript as language
                parsers[ext] = Parser(Language(language()))
            except ImportError as exc:
                raise ValueError(f'Missing local React parser: {exc}') from exc
        tree = parsers[ext].parse(data)
        if tree.root_node.has_error:
            raise ValueError('JS/TS syntax error: ' + path)
        yield from react_facts(path, tree.root_node, files)


def react_facts(path, root, files):
    def text(n):
        return n.text.decode() if n else ''

    def descendants(n):
        stack = [n]
        while stack:
            item = stack.pop()
            yield item
            stack.extend(reversed(item.named_children))

    imports, functions = {}, []
    for stmt in root.named_children:
        if stmt.type == 'import_statement':
            source = text(stmt.child_by_field_name('source'))[1:-1]
            if not source.startswith('.'):
                continue
            base = posixpath.normpath(posixpath.join(posixpath.dirname(path), source))
            paths = [base] if base in files else [base + suffix for suffix in
                     ('.js', '.jsx', '.ts', '.tsx', '/index.js', '/index.jsx', '/index.ts', '/index.tsx') if base + suffix in files]
            for spec in descendants(stmt):
                if spec.type == 'import_specifier':
                    name = text(spec.child_by_field_name('name'))
                    imports[text(spec.child_by_field_name('alias')) or name] = [p + ':' + name for p in paths]
                elif spec.type == 'identifier' and spec.parent.type == 'import_clause':
                    imports[text(spec)] = [p + ':default' for p in paths]
            continue
        default = stmt.type == 'export_statement' and any(c.type == 'default' for c in stmt.children)
        decl = stmt
        if stmt.type == 'export_statement':
            decl = stmt.child_by_field_name('declaration') or stmt.child_by_field_name('value')
        if not decl:
            continue
        if default and decl.type == 'identifier':
            yield path, decl.start_point.row + 1, 'default', path + ':' + text(decl)
        if decl.type in ('function_declaration', 'function_expression', 'arrow_function'):
            functions.append((text(decl.child_by_field_name('name')) or 'default', decl, default))
        elif decl.type in ('lexical_declaration', 'variable_declaration'):
            for var in decl.named_children:
                value = var.child_by_field_name('value')
                if value and value.type in ('arrow_function', 'function_expression'):
                    functions.append((text(var.child_by_field_name('name')), value, False))
    for name, fn, default in functions:
        key = path + ':' + name
        yield path, fn.start_point.row + 1, 'fn', key, sha(fn.text), default
        for expr in descendants(fn):
            line = expr.start_point.row + 1
            if expr.type in ('jsx_opening_element', 'jsx_self_closing_element'):
                target = text(expr.child_by_field_name('name'))
                if not target[:1].isupper():
                    continue
            elif expr.type == 'call_expression':
                target = text(expr.child_by_field_name('function'))
                if target == 'fetch' or re.fullmatch(r'axios\.(get|post|put|patch|delete|head|options)', target):
                    args = expr.child_by_field_name('arguments').named_children
                    url = text(args[0]) if args else ''
                    verb = 'GET' if target == 'fetch' else target[6:].upper()
                    if target == 'fetch' and len(args) > 1:
                        options = args[1]
                        if options.type != 'object' or any(p.type != 'pair' for p in options.named_children):
                            verb = ''
                        else:
                            for pair in options.named_children:
                                if text(pair.child_by_field_name('key')).strip('\"\'') == 'method':
                                    value = pair.child_by_field_name('value')
                                    verb = text(value)[1:-1].upper() if value.type == 'string' else ''
                    if args and args[0].type in ('string', 'template_string') and verb:
                        url = re.sub(r'\$\{[^{}]+\}', '{}', url[1:-1].split('?')[0])
                        if re.fullmatch(r'/(?!/)[\w./{}~-]*', url):
                            yield path, line, 'http', key, verb, url
                            continue
                    yield path, line, 'dynamic-http', key
                    continue
            else:
                continue
            yield path, line, 'js', key, *imports.get(target, [path + ':' + target])


def graph(files):
    nodes, edges, unknown, methods = {}, {}, set(), []
    modules = {}
    for path in files:
        if not path.endswith('.py'):
            continue
        mod = path[:-3].replace('/', '.').removesuffix('.__init__')
        if mod in modules:
            raise ValueError('Ambiguous Python module: ' + mod)
        modules[mod] = path

    def node(key, kind, line, **attrs):
        if key in nodes:
            raise ValueError('Duplicate symbol or route: ' + key)
        nodes[key] = dict(id=key, namespace='project', type=kind, attributes=attrs,
                          provenance=f'{path}:{line}', certainty='extracted', status='draft')

    def link(start, rel, end, line, certainty='extracted'):
        ref = f'{path}:{line}'
        if start not in nodes or end not in nodes:
            raise ValueError('Dangling relationship')
        key = 'project:edge:' + sha(dump([start, rel, end]))[:20]
        if key in edges:
            edges[key]['evidence_refs'].append(ref)
        else:
            edges[key] = dict(id=key, source=start, relation=rel, target=end, provenance=ref,
                              evidence_refs=[ref], certainty=certainty)

    for mod, path in modules.items():
        tree = ast.parse(files[path], filename=path)
        file_id = 'project:file:' + path
        node(file_id, 'File', 1)
        aliases = {}
        for stmt in tree.body:
            if isinstance(stmt, ast.ImportFrom):
                prefix = stmt.module or ''
                if stmt.level:
                    package = mod.split('.') if path.endswith('/__init__.py') else mod.split('.')[:-1]
                    prefix = '.'.join(package[:len(package) - stmt.level + 1] + ([prefix] if prefix else []))
                for item in stmt.names:
                    aliases[item.asname or item.name] = (prefix + '.' + item.name).strip('.')
            if isinstance(stmt, ast.Import):
                for item in stmt.names:
                    first = item.name.split('.')[0]
                    aliases[item.asname or first] = item.name if item.asname else first
        bodies = [('', tree.body)] + [(c.name + '.', c.body) for c in tree.body if isinstance(c, ast.ClassDef)]
        for owner, body in bodies:
            for fn in body:
                if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                key = 'project:fn:' + mod + '.' + owner + fn.name
                node(key, 'Function', fn.lineno, body_hash=sha(ast.dump(fn).encode()))
                link(file_id, 'CONTAINS', key, fn.lineno)
                methods.append((mod, path, owner, aliases, key, fn))
                for dec in fn.decorator_list:
                    if not isinstance(dec, ast.Call) or not isinstance(dec.func, ast.Attribute):
                        unknown.add(f'{path}:{dec.lineno} decorator')
                        continue
                    verb = dec.func.attr.upper()
                    if (verb not in {'GET','POST','PUT','DELETE','PATCH','HEAD','OPTIONS'} or not dec.args
                            or not isinstance(dec.args[0], ast.Constant) or not isinstance(dec.args[0].value, str)
                            or not re.fullmatch(r'/[a-zA-Z0-9_/{.}:~-]*', dec.args[0].value)):
                        unknown.add(f'{path}:{dec.lineno} decorator')
                        continue
                    route = 'project:endpoint:' + mod + ':' + verb + ' ' + dec.args[0].value
                    node(route, 'Endpoint', dec.lineno)
                    link(route, 'HANDLED_BY', key, dec.lineno)
    for mod, path, owner, aliases, key, fn in methods:
        stack = list(fn.body)
        while stack:
            expr = stack.pop()
            if isinstance(expr, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
                unknown.add(f'{path}:{expr.lineno} nested scope')
                continue
            stack.extend(ast.iter_child_nodes(expr))
            if not isinstance(expr, ast.Call):
                continue
            name = ast.unparse(expr.func)
            first, _, rest = name.partition('.')
            if first in ('self', 'cls') and owner:
                qualified = mod + '.' + owner + rest
            elif first in aliases:
                qualified = aliases[first] + ('.' + rest if rest else '')
            else:
                qualified = mod + '.' + name
            target = 'project:fn:' + qualified
            if target in nodes:
                link(key, 'CALLS', target, expr.lineno)
            else:
                unknown.add(f'{path}:{expr.lineno} unresolved call')
    web = {p: data for p, data in files.items() if not p.endswith('.py')}
    for path in web:
        node('project:file:' + path, 'File', 1)
    routes, targets, defaults, pending = {}, {}, {}, []
    for path, line, kind, name, *args in web_facts(web):
        key = 'project:fn:' + name
        if kind == 'fn':
            node(key, 'Function', line, body_hash=args[0])
            link('project:file:' + path, 'CONTAINS', key, line)
            if path.endswith('.java'):
                symbol = name.split('(')[0]
                for alias in {symbol, '.'.join(symbol.split('.')[-2:])}:
                    targets.setdefault(alias, []).append(key)
            elif args[1]:
                defaults[path + ':default'] = name
        elif kind == 'default':
            defaults[path + ':default'] = name
        elif kind == 'route':
            owner, verb, url = args
            route = f'project:endpoint:{owner}:{verb} {url}'
            if route not in nodes:
                node(route, 'Endpoint', line)
            else:
                unknown.add(f'{path}:{line} ambiguous Spring mapping')
            link(route, 'HANDLED_BY', key, line)
            routes.setdefault((verb, url), []).append(route)
        else:
            pending.append((path, line, kind, key, args))
    for path, line, kind, key, args in pending:
        matches = []
        if kind == 'http':
            verb, url = args
            matches = [r for (v, pattern), ids in routes.items() if v == verb and route_matches(pattern, url) for r in ids]
        elif kind == 'call':
            matches = targets.get(args[0], [])
        elif kind == 'js':
            candidates = ['project:fn:' + defaults.get(a, a) for a in args]
            matches = [a for a in candidates if a in nodes]
        if len(matches) == 1:
            link(key, 'INVOKES' if kind == 'http' else 'CALLS', matches[0], line, 'inferred')
        else:
            unknown.add(f'{path}:{line} unresolved {kind}')
    return nodes, edges, sorted(unknown)


def changes(old, new):
    return dict(added=sorted(new.keys() - old.keys()), removed=sorted(old.keys() - new.keys()),
                modified=sorted(k for k in old.keys() & new.keys() if old[k] != new[k]))


def impact(ids, *graphs):
    reverse = {}
    for edges in graphs:
        for e in edges.values():
            reverse.setdefault(e['target'], set()).add(e['source'])
    seen, pending = set(ids), list(ids)
    while pending:
        for source in reverse.get(pending.pop(), set()) - seen:
            seen.add(source)
            pending.append(source)
    return sorted(seen)


def read_previous(store):
    pointer = store / 'CURRENT.json'
    if pointer.is_symlink():
        raise ValueError('Unsafe pointer')
    if not pointer.exists():
        return {}, {}, {}
    pin = json.loads(pointer.read_bytes())
    rev = pin['revision']
    if not re.fullmatch('[0-9a-f]{64}', rev):
        raise ValueError('Invalid revision')
    folder = store / rev
    def load(name, expected):
        path = folder / name
        if folder.is_symlink() or path.parent.is_symlink() or path.is_symlink() or path.resolve() != path:
            raise ValueError('Unsafe snapshot')
        data = path.read_bytes()
        if sha(data) != expected:
            raise ValueError('Snapshot digest mismatch')
        return data
    manifest = json.loads(load('manifest.json', pin['manifest_digest']))
    if manifest['revision'] != rev or manifest['schema_version'] not in (VERSION, 'poc-web-1'):
        raise ValueError('Incompatible manifest')
    def records(name):
        lines = load(name, manifest['file_hashes'][name]).splitlines()
        return {r['id']: r for r in map(json.loads, lines)}
    return manifest, records('graph/nodes.jsonl'), records('graph/edges.jsonl')


def scan(root, expect=None, allow=(), require=(), check=False, preview=None):
    if (allow or require or check or preview) and not expect:
        raise ValueError('Scoped changes need --expect')
    if expect and not check and not preview:
        raise ValueError('Run --check first, then supply --preview REVISION')
    root = Path(root).resolve(strict=True)
    if not root.is_dir() or root == Path(root.anchor) or root == Path.home():
        raise ValueError('Choose a project directory')
    store = root / '.atlas' / 'poc'
    for p in (store.parent, store):
        if p.is_symlink():
            raise ValueError('Unsafe state directory')
    store.mkdir(parents=True, exist_ok=True)
    with (store / 'writer.lock').open('x') as lock:
        try:
            return update(root, store, expect, allow, require, check, preview)
        finally:
            Path(lock.name).unlink()


def update(root, store, expect, allow, require, check, preview):
    prev, old_nodes, old_edges = read_previous(store)
    parent = prev.get('revision')
    if expect is not None and expect != parent:
        raise ValueError('STALE_REVISION')
    files = inventory(root)
    hashes = {p: sha(data) for p, data in files.items()}
    before = prev.get('source_hashes', {})
    paths = sorted(p for p in hashes.keys() | before.keys() if hashes.get(p) != before.get(p))
    if expect and (not allow or set(paths) - set(allow)):
        raise ValueError('SCOPE_VIOLATION: ' + json.dumps(paths))
    version = 'poc-web-1' if any(not p.endswith('.py') for p in files) else VERSION
    if parent and not paths and prev['schema_version'] == version:
        nodes, edges, unknown = old_nodes, old_edges, prev['coverage']['unknown']
    else:
        nodes, edges, unknown = graph(files)
    if missing := set(require) - nodes.keys():
        raise ValueError('Missing intended nodes: ' + json.dumps(sorted(missing)))
    fingerprint = sha(dump(hashes))
    revision = parent if parent and not paths else sha(dump([version, parent, fingerprint]))
    if preview and preview != revision:
        raise ValueError('STALE_REVISION: preview no longer matches source')
    if parent and not paths:
        return dict(revision=parent, unchanged=True, nodes=len(nodes), edges=len(edges),
                    unresolved=len(unknown), map=str(store / parent / 'map.md'))
    nd, ed = changes(old_nodes, nodes), changes(old_edges, edges)
    touched = set(nd['added'] + nd['modified'] + nd['removed'])
    for key in ed['added'] + ed['removed'] + ed['modified']:
        touched.add((edges.get(key) or old_edges[key])['source'])
    delta = dict(parent=parent, revision=revision, paths=paths, nodes=nd, edges=ed,
                 affected=impact(touched, old_edges, edges), coverage='partial; absence is not proof of deletion')
    result = dict(revision=revision, nodes=len(nodes), edges=len(edges), unresolved=len(unknown),
                  changed_paths=paths, map=str(store / revision / 'map.md'))
    if check:
        return dict(result, preview_only=True, delta=delta, map=None)
    artifacts = {'delta.json': dump(delta)}
    for kind, rows in [('nodes', nodes), ('edges', edges)]:
        artifacts[f'graph/{kind}.jsonl'] = b''.join(dump(rows[k]) for k in sorted(rows))
    lines = ['# Local project map', '', f'Revision `{revision}` | source `{fingerprint}`',
             'Partial static view. Limited route and call coverage. JS/Java calls and HTTP matches are inferred. No runtime or policy verification.',
             '', '## Symbols', '```text']
    lines += [f"{k} | {nodes[k]['type']} | {nodes[k]['provenance']}" for k in sorted(nodes)]
    lines += ['```', '## Relationships', '```text']
    lines += ['{source} --{relation}--> {target} | {id} | {provenance} | {certainty}'.format(**edges[k]) for k in sorted(edges)]
    lines += ['```', '## Unknowns', '```text', *unknown, '```']
    artifacts['map.md'] = ('\n'.join(lines) + '\n').encode()
    manifest = dict(schema_version=version, revision=revision, parent=parent, source_fingerprint=fingerprint,
                    source_hashes=hashes, view='local-draft', tool_versions={'atlas': version},
                    coverage={'scope':'Python, Java, JS/JSX and TS/TSX subsets; excludes hidden, vendor, environments, sensitive names and links',
                              'unknown':unknown}, file_hashes={k:sha(v) for k,v in artifacts.items()})
    artifacts['manifest.json'] = dump(manifest)
    with tempfile.TemporaryDirectory(dir=store) as temp:
        stage = Path(temp) / 'snapshot'
        (stage / 'graph').mkdir(parents=True)
        for name, data in artifacts.items():
            (stage / name).write_bytes(data)
        if inventory(root) != files:
            raise ValueError('STALE_REVISION: source changed while scanning')
        stage.rename(store / revision)
        pin = Path(temp) / 'pin'
        pin.write_bytes(dump(dict(revision=revision, manifest_digest=sha(artifacts['manifest.json']))))
        pin.replace(store / 'CURRENT.json')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--expect', help='Previous local revision for a scoped refresh')
    parser.add_argument('--preview', help='Candidate revision returned by --check')
    parser.add_argument('--allow', action='append', default=[], help='Exact relative source path; repeatable')
    parser.add_argument('--require', action='append', default=[], help='Required node ID; repeatable')
    parser.add_argument('--check', action='store_true', help='Preview without moving CURRENT')
    args = parser.parse_args()
    try:
        print(json.dumps(scan(**vars(args)), indent=2))
    except (OSError, ValueError, SyntaxError, KeyError, TypeError, RecursionError) as exc:
        parser.error(str(exc))

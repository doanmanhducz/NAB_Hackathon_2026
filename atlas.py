"""Local development POC. Parse Python source as data; never import the target."""
import argparse
import ast
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path

VERSION = 'poc-python-1'
SKIP = {'venv', 'env', '__pycache__', 'node_modules', 'vendor', 'dist', 'build', 'site-packages'}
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
            if not name.endswith('.py') or name.startswith('.') or SENSITIVE.search(name):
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


def graph(files):
    nodes, edges, unknown, methods = {}, {}, set(), []
    modules = {}
    for path in files:
        mod = path[:-3].replace('/', '.').removesuffix('.__init__')
        if mod in modules:
            raise ValueError('Ambiguous Python module: ' + mod)
        modules[mod] = path

    def node(key, kind, line, **attrs):
        if key in nodes:
            raise ValueError('Duplicate symbol or route: ' + key)
        nodes[key] = dict(id=key, namespace='project', type=kind, attributes=attrs,
                          provenance=f'{path}:{line}', certainty='extracted', status='draft')

    def link(start, rel, end, line):
        ref = f'{path}:{line}'
        if start not in nodes or end not in nodes:
            raise ValueError('Dangling relationship')
        key = 'project:edge:' + sha(dump([start, rel, end]))[:20]
        if key in edges:
            edges[key]['evidence_refs'].append(ref)
        else:
            edges[key] = dict(id=key, source=start, relation=rel, target=end, provenance=ref,
                              evidence_refs=[ref], certainty='extracted')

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
    if manifest['revision'] != rev or manifest['schema_version'] != VERSION:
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
    nodes, edges, unknown = graph(files)
    if missing := set(require) - nodes.keys():
        raise ValueError('Missing intended nodes: ' + json.dumps(sorted(missing)))
    fingerprint = sha(dump(hashes))
    revision = parent if parent and not paths else sha(dump([VERSION, parent, fingerprint]))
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
    lines = ['# Local Python map', '', f'Revision `{revision}` | source `{fingerprint}`',
             'Partial static view. Literal route decorators and direct calls only. No runtime or policy verification.',
             '', '## Symbols', '```text']
    lines += [f"{k} | {nodes[k]['type']} | {nodes[k]['provenance']}" for k in sorted(nodes)]
    lines += ['```', '## Relationships', '```text']
    lines += ['{source} --{relation}--> {target} | {id} | {provenance}'.format(**edges[k]) for k in sorted(edges)]
    lines += ['```', '## Unknowns', '```text', *unknown, '```']
    artifacts['map.md'] = ('\n'.join(lines) + '\n').encode()
    manifest = dict(schema_version=VERSION, revision=revision, parent=parent, source_fingerprint=fingerprint,
                    source_hashes=hashes, view='local-draft', tool_versions={'atlas': VERSION},
                    coverage={'scope':'Python only; excludes hidden, vendor, environments, sensitive names and links',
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
    parser.add_argument('--allow', action='append', default=[], help='Exact relative Python path; repeatable')
    parser.add_argument('--require', action='append', default=[], help='Required node ID; repeatable')
    parser.add_argument('--check', action='store_true', help='Preview without moving CURRENT')
    args = parser.parse_args()
    try:
        print(json.dumps(scan(**vars(args)), indent=2))
    except (OSError, ValueError, SyntaxError, KeyError, TypeError, RecursionError) as exc:
        parser.error(str(exc))

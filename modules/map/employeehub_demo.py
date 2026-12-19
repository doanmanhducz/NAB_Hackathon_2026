"""Offline EmployeeHub rehearsal. Parse the bundled examples as data; never import them."""
import ast
import hashlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUMMARY = 'hub:fn:Employee.summary'
LEGACY = 'hub:fn:Employee.legacy'
ROUTE = 'hub:endpoint:GET /employees/summary'


def fixture(name):
    path = ROOT
    for part in ('fixtures', 'graph', 'employeehub', name):
        path /= part
        if path.is_symlink():
            raise ValueError('Symlink in fixture path')
    if not path.is_file():
        raise ValueError('Expected regular fixture file')
    with path.open('rb') as stream:
        data = stream.read(65537)
    if len(data) > 65536:
        raise ValueError('Fixture exceeds 64 KiB')
    return data


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True) + '\n').encode()


def extract(source, domain):
    nodes, edges = {}, {}
    unknown = []

    def node(key, kind, ref, certainty='extracted'):
        if key in nodes:
            raise ValueError('Duplicate node: ' + key)
        nodes[key] = dict(id=key, type=kind, namespace='hub', attributes={},
                          provenance=ref, certainty=certainty, status='demo')

    def edge(key, start, relation, end, ref, certainty='extracted'):
        if key in edges or start not in nodes or end not in nodes:
            raise ValueError('Invalid edge: ' + key)
        edges[key] = dict(id=key, source=start, relation=relation, target=end,
                          provenance=ref, certainty=certainty, evidence_refs=[ref])

    # ponytail: one module of plain classes; widen the parser before adding other syntax.
    methods = {}
    for cls in ast.parse(source).body:
        if not isinstance(cls, ast.ClassDef) or cls.bases or cls.decorator_list or cls.keywords:
            unknown.append(f'Unsupported declaration at line {cls.lineno}')
            continue
        for fn in cls.body:
            if not isinstance(fn, ast.FunctionDef):
                unknown.append(f'Unsupported member at line {fn.lineno}')
                continue
            key = f'hub:fn:{cls.name}.{fn.name}'
            node(key, 'Function', f'source:{fn.lineno}')
            methods[key] = fn

    for key, fn in methods.items():
        for dec in fn.decorator_list:
            if isinstance(dec, ast.Call) and ast.unparse(dec.func) == 'app.get' and not dec.keywords and len(dec.args) == 1 and isinstance(dec.args[0], ast.Constant) and isinstance(dec.args[0].value, str):
                endpoint = 'hub:endpoint:GET ' + dec.args[0].value
                ref = f'source:{dec.lineno}'
                node(endpoint, 'Endpoint', ref)
                edge(endpoint + ':handler', endpoint, 'HANDLED_BY', key, ref)
            else:
                unknown.append(f'Unsupported decorator at line {dec.lineno}')
        if len(fn.body) != 1 or not isinstance(fn.body[0], ast.Return):
            unknown.append(f'Unsupported body: {key}')
            continue
        for call in ast.walk(fn.body[0]):
            if not isinstance(call, ast.Call):
                continue
            target = 'hub:fn:' + ast.unparse(call.func)
            if target not in methods:
                unknown.append(f'Unresolved call at line {call.lineno}')
                continue
            # Preserve the published fixture aliases only when the matching call exists.
            alias = {(SUMMARY, 'hub:fn:Employee.name'): 'hub:e1', (SUMMARY, LEGACY): 'hub:e2'}
            edge(alias.get((key, target), key + ':calls:' + target), key, 'CALLS', target,
                 f'source:{call.lineno}')

    for key, kind in [('hub:op:Directory', 'Operation'), ('hub:op:Payroll', 'Operation'),
                      ('hub:inv:Self', 'Invariant')]:
        node(key, kind, 'domain.json', 'declared')
    for key, start, relation, end in domain['bindings']:
        types = (nodes[start]['type'], nodes[end]['type'])
        if (relation, *types) not in {('IMPLEMENTS', 'Function', 'Operation'),
                                     ('SUBJECT_TO', 'Operation', 'Invariant')}:
            raise ValueError('Invalid business binding: ' + key)
        edge(key, start, relation, end, 'domain.json#bindings', 'declared')
    return dict(nodes=nodes, edges=edges, unknown=unknown)


def compare(before, after):
    if before['unknown'] or after['unknown']:
        return {'status': 'UNKNOWN', 'reason': 'Incomplete extraction; review source'}
    result = {}
    for kind in ('nodes', 'edges'):
        a, b = before[kind], after[kind]
        result[kind] = dict(added=sorted(b.keys() - a.keys()), removed=sorted(a.keys() - b.keys()),
                            changed=sorted(k for k in a.keys() & b.keys() if a[k] != b[k]))
    return result


def impact(graph, seed):
    # Reverse callers/handlers first; retain direct callees and business obligations.
    selected = {seed}
    edges = graph['edges'].values()
    for reverse in (True, False):
        for _ in range(8):
            prior = selected.copy()
            for e in edges:
                if reverse and e['target'] in prior:
                    selected.add(e['source'])
                elif not reverse and e['source'] in prior:
                    selected.add(e['target'])
            if prior == selected:
                break
        else:
            raise ValueError('Impact depth exceeded')
    return dict(nodes=[graph['nodes'][k] for k in sorted(selected)],
                edges=[e for e in edges if {e['source'], e['target']} <= selected])


def snapshot(graph, filename, source, declarations, parent=None):
    files = {f'graph/{kind}.jsonl': b''.join(encode(rows[k]) for k in sorted(rows))
             for kind in ('nodes', 'edges') for rows in [graph[kind]]}
    manifest = dict(schema_version='demo-0.1', parent=parent, source_file=filename,
                    source_fingerprint=digest(source), domain_hash=digest(declarations),
                    view='baseline' if parent is None else 'candidate-extraction',
                    tool_versions={'employeehub': '0.1', 'python': sys.version.split()[0]},
                    coverage={'scope': 'Literal GET, local direct method calls and declared bindings only',
                              'omitted': 'Runtime behavior, SSO and payroll authorization',
                              'unknown': graph['unknown']},
                    file_hashes={k: digest(v) for k, v in files.items()})
    manifest['revision'] = digest(encode(manifest))
    files['manifest.json'] = encode(manifest)
    return manifest, files


def packet(case, graph, base, current, domain):
    if base['revision'] != current['revision'] or base['source_fingerprint'] != current['source_fingerprint']:
        raise ValueError('STALE_REVISION')
    if graph['unknown']:
        raise ValueError('Incomplete map; no dispatch')
    seed = SUMMARY if case == 'REF' else 'hub:fn:Payroll.pdf'
    pins = dict(graph_revision=base['revision'], source_fingerprint=base['source_fingerprint'])
    return dict(**domain[case], case=case, plan_id='hub-plan', source_kind='synthetic',
                profile=domain['profile'], base_revision='r4', current_revision='r4',
                base_source_fingerprint=pins['source_fingerprint'], current_source_fingerprint=pins['source_fingerprint'],
                graph_revision=base['revision'], current_graph_revision=current['revision'],
                map=base, impact={**pins, **impact(graph, seed), 'omitted': 'Other disconnected component'},
                allowed_read=['baseline.py', 'domain.json'], policy='demo-policy@1',
                mandatory_rules=['scope@1: proposal only within listed path and budget; no migrations or dependencies',
                                 'evidence@1: require candidate-specific evidence for every acceptance check'],
                dependencies=[], skills=['atlas'], tools=[], evidence='MISSING', permissions='Manual proposal only')


def check(before, after, delta, base, candidate, domain):
    expected = {'added': [], 'removed': [], 'changed': []}
    if delta != {'nodes': expected, 'edges': {**expected, 'removed': ['hub:e2']}}:
        raise ValueError('REF mismatch: ' + json.dumps(delta))
    if LEGACY not in after['nodes'] or ROUTE not in before['nodes'] or len(before['nodes']) != 8 or len(before['edges']) != 6:
        raise ValueError('Incomplete EmployeeHub baseline or lost legacy function')
    if candidate['parent'] != base['revision'] or candidate['domain_hash'] != base['domain_hash']:
        raise ValueError('Invalid lineage')
    if impact(before, 'hub:fn:Payroll.pdf') != impact(after, 'hub:fn:Payroll.pdf'):
        raise ValueError('Unexpected payroll change')
    call = before['edges']['hub:e2']
    if (call['source'], call['relation'], call['target']) != (SUMMARY, 'CALLS', LEGACY):
        raise ValueError('Wrong call removed')
    if any(LEGACY in (e['source'], e['target']) for e in after['edges'].values()):
        raise ValueError('Expected an isolated legacy function')
    if compare(before, before)['edges']['removed'] == delta['edges']['removed']:
        raise ValueError('Retained call mistaken for removal')
    try:
        packet('REF', before, base, candidate, domain)
    except ValueError as exc:
        if str(exc) != 'STALE_REVISION':
            raise
    else:
        raise ValueError('Accepted stale packet')


def main():
    declarations = fixture('domain.json')
    domain = json.loads(declarations)
    original, edited = fixture('baseline.py'), fixture('candidate.py')
    before, after = extract(original, domain), extract(edited, domain)
    base, first = snapshot(before, 'baseline.py', original, declarations)
    candidate, second = snapshot(after, 'candidate.py', edited, declarations, base['revision'])
    delta = compare(before, after)
    check(before, after, delta, base, candidate, domain)
    dynamic = extract(original.replace(b'Employee.legacy(', b'unknown('), domain)
    if compare(before, dynamic).get('status') != 'UNKNOWN':
        raise ValueError('Unresolved call mistaken for deletion')
    if snapshot(extract(original, domain), 'baseline.py', original, declarations) != (base, first):
        raise ValueError('Non-repeatable baseline')
    output = Path(tempfile.mkdtemp(prefix='atlas-employeehub-'))
    for folder, files in [('baseline', first), ('candidate', second)]:
        target = output / folder
        (target / 'graph').mkdir(parents=True)
        for name, data in files.items():
            (target / name).write_bytes(data)
    lines = ['# EmployeeHub baseline (synthetic, unpublished)', '', '```json',
             json.dumps(base, indent=2), '```', '', '## Nodes',
             '| ID | Type | Certainty | Source |', '|---|---|---|---|']
    for n in before['nodes'].values():
        lines.append('| {id} | {type} | {certainty} | {provenance} |'.format(**n))
    lines.extend(['', '## Directed edges', '| ID | From | Relation | To | Certainty | Evidence |',
                  '|---|---|---|---|---|---|'])
    for e in before['edges'].values():
        lines.append('| {id} | {source} | {relation} | {target} | {certainty} | {provenance} |'.format(**e))
    (output / 'map.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    for case in ('REF', 'PAY'):
        data = packet(case, before, base, base, domain)
        (output / f'{case}.json').write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
    (output / 'delta.json').write_bytes(encode(dict(parent=base['revision'], candidate='r5-ref',
                                                   extraction=candidate, delta=delta)))
    print('Synthetic map check PASS: 8 nodes, 6 baseline edges, 5 candidate edges. Removed hub:e2 only.')
    print('Manual review files:', output)


if __name__ == '__main__':
    main()

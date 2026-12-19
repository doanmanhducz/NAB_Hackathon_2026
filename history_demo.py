"""Build a disposable Scenario 01 project or reconcile its reviewed candidate."""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCENE = ROOT / 'demo/scenario_01'
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(SCENE / 'tools'))
import atlas
import atlas_map


def create():
    project = Path(tempfile.mkdtemp(prefix='atlas-history-')).resolve()
    for name in ('bank.py', 'request.md'):
        shutil.copyfile(ROOT / 'fixtures/history_portal' / name, project / name)
    skill = project / '.claude/skills/atlas'
    skill.mkdir(parents=True)
    shutil.copyfile(ROOT / '.claude/skills/atlas/SKILL.md', skill / 'SKILL.md')
    shutil.copyfile(ROOT / 'skills/atlas/OUTPUT-CONTRACT.md', skill / 'OUTPUT-CONTRACT.md')
    shutil.copytree(SCENE / 'target-repo-kit/knowledge', project / 'knowledge')
    (project / '.gitignore').write_text('.atlas/\n__pycache__/\n')
    state = project / '.atlas'
    (state / 'proposals/atlas').mkdir(parents=True)
    rev = atlas.scan(project)['revision']
    folder = state / 'revisions' / rev
    shutil.copytree(state / 'poc' / rev / 'graph', folder / 'graph')
    manifest = json.loads((state / 'poc' / rev / 'manifest.json').read_bytes())
    manifest.update(view='baseline', status='synthetic', source_fingerprint={'commit': 'synthetic-sha256:' + manifest['source_fingerprint']})
    manifest['file_hashes'].pop('map.md')
    manifest['file_hashes'].pop('delta.json')
    data = atlas.dump(manifest)
    (folder / 'manifest.json').write_bytes(data)
    (state / 'CURRENT.json').write_bytes(atlas.dump(dict(revision=rev, manifest_digest=atlas.sha(data))))
    atlas_map.render_revision(str(state), rev)
    return project


def reconcile(project):
    state = project / '.atlas'
    pin = json.loads((state / 'CURRENT.json').read_bytes())
    base = pin['revision']
    if not re.fullmatch('[0-9a-f]{64}', base) or state.resolve() != state:
        raise ValueError('Invalid baseline')
    baseline = state / 'revisions' / base
    manifest = (baseline / 'manifest.json').read_bytes()
    if atlas.sha(manifest) != pin['manifest_digest']:
        raise ValueError('Baseline changed')
    meta = json.loads(manifest)
    for name in ('graph/nodes.jsonl', 'graph/edges.jsonl'):
        record = baseline / name
        if record.resolve() != record or atlas.sha(record.read_bytes()) != meta['file_hashes'][name]:
            raise ValueError('Corrupt baseline graph')
    if atlas.sha((project / 'bank.py').read_bytes()) != meta['source_hashes']['bank.py']:
        raise ValueError('STALE_REVISION: bank.py changed')
    path = state / 'proposals/atlas/history-csv-p1.json'
    if path.resolve() != path or path.with_suffix('.md').is_symlink():
        raise ValueError('Unsafe proposal path')
    p = json.loads(path.read_bytes())
    if (p['schema'], p['proposal_id'], p['worker'], p['status'], p['source_commit']) != (
            'atlas-proposal/0.1', path.stem, 'atlas', 'proposed', json.loads(manifest)['source_fingerprint']['commit']):
        raise ValueError('Proposal identity mismatch')
    if {rule['id'] for rule in p['domain_rules'] if 'pending' in rule['approval'].lower()} != {'H1','H2','H3','H4'}:
        raise ValueError('Missing H1–H4 or pending approval')
    report = atlas_map.validate(str(state), str(path))
    if not report['ok'] or report['warnings']:
        raise ValueError(report)
    print('Proposal validation:', report['stats'])
    if not (project / 'exports.py').exists():
        print('Proposal only. Review before implementing exports.py.')
        return
    local, _, _ = atlas.read_previous(state / 'poc')
    if local['revision'] != base and local['parent'] != base:
        raise ValueError('Unexpected draft parent')
    scope = dict(expect=local['revision'], allow=['exports.py'])
    preview = atlas.scan(project, **scope, check=True)
    if local['revision'] != base and not preview.get('unchanged'):
        raise ValueError('Changed after reconciliation; start a fresh demo')
    files = atlas.inventory(project)
    if set(files) != {'bank.py', 'exports.py'} or files['bank.py'] != (ROOT / 'fixtures/history_portal/bank.py').read_bytes():
        raise ValueError('Unexpected source scope')
    before, prior, _ = atlas.graph({'bank.py': files['bank.py']})
    after, current, unknown = atlas.graph(files)
    delta = p['graph_delta']
    planned = {n['id'] for n in delta['add_nodes'] if n['type'] in {'File','Function','Endpoint'}}
    def links(edges):
        return {(e['source'], e['relation'], e['target']) for e in edges if e['relation'] in {'CONTAINS','CALLS','HANDLED_BY'}}
    expected, actual = links(delta['add_edges']), links(current.values()) - links(prior.values())
    observed = after.keys() - before.keys()
    if planned != observed or expected != actual or delta['remove_node_ids'] or delta['remove_edge_ids']:
        raise ValueError(f'Drift: nodes {planned ^ observed}; missing {expected - actual}; extra {actual - expected}')
    result = atlas.scan(project, **scope, preview=preview['revision'])
    print('Matched implementation nodes:', len(planned), 'links:', len(actual), 'unknowns:', len(unknown))
    print('Candidate:', result['revision'])
    data = dict(base=base, revision=result['revision'], unknown=unknown,
                nodes=[('New: ' if k in observed else 'Existing: ') + k for k in sorted(after)],
                edges=[dict(e, added=k not in prior) for k, e in current.items()],
                checks=[t['title'] + ': ' + t['evidence_expected'] for t in p['threats']])
    payload = json.dumps(data).replace('<', '\\u003c')
    template = (SCENE / 'viewer.html').read_text()
    view = project / 'history-viewer.html'
    if view.is_symlink():
        raise ValueError('Unsafe viewer path')
    view.write_text(template.replace('</head><body>', '</head><body><script type="application/json" id="live-data">' + payload + '</script>', 1))
    print(view.as_uri())


def offline():
    project = create()
    proposal = project / '.atlas/proposals/atlas/history-csv-p1.json'
    shutil.copyfile(ROOT / 'fixtures/history_portal/history-csv-p1.json', proposal)
    reconcile(project)
    shutil.copyfile(ROOT / 'fixtures/history_portal/exports.py', project / 'exports.py')
    reconcile(project)


if __name__ == '__main__':
    if len(sys.argv) == 1:
        print(create())
    elif sys.argv[1] == '--offline':
        offline()
    else:
        reconcile(Path(sys.argv[1]).resolve())

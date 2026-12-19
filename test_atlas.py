"""Local, network-free regression check. Run python3 -I test_atlas.py."""
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from atlas import scan


def rejected(reason, **options):
    try:
        scan(project, **options)
    except (ValueError, SyntaxError) as exc:
        assert reason in str(exc), str(exc)
    else:
        raise AssertionError('Expected rejection: ' + reason)
    assert pointer.read_bytes() == original


with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp) / 'portal'
    project.mkdir()
    pointer = project / '.atlas/poc/CURRENT.json'
    empty = scan(project)
    assert empty['nodes'] == 0
    shutil.copytree(ROOT / 'fixtures/employee_portal', project, dirs_exist_ok=True)
    (project / 'secrets.py').write_text('not valid syntax!')
    (project / 'linked.py').symlink_to(project / 'secrets.py')
    files = ['directory.py', 'portal.py']
    start = dict(expect=empty['revision'], allow=files)
    preview = scan(project, **start, check=True)
    base = scan(project, **start, preview=preview['revision'])
    assert scan(project)['unchanged']
    original = pointer.read_bytes()
    source = project / 'directory.py'
    prior = source.read_text()
    source.write_text('def broken(')
    rejected('never closed')
    source.write_text(prior.replace('.strip()', '.strip().upper()'))
    scope = dict(expect=base['revision'], allow=['directory.py'])
    rejected('STALE_REVISION', **start, check=True)
    rejected('SCOPE_VIOLATION', expect=base['revision'], allow=['portal.py'], check=True)
    rejected('Missing intended', **scope, require=['project:fn:missing'], check=True)
    preview = scan(project, **scope, check=True)
    assert 'project:endpoint:portal:GET /summary' in preview['delta']['affected']
    assert pointer.read_bytes() == original
    source.write_text(prior)
    rejected('STALE_REVISION', **scope, preview=preview['revision'])
    source.write_text(prior + '\n\ndef initials(first, last):\n    return first.strip()[:1].upper() + last.strip()[:1].upper()\n')
    app = project / 'portal.py'
    app.write_text(app.read_text().replace('import display_name', 'import display_name, initials') +
                   "\n\n@app.get('/initials')\ndef label(first, last):\n    return initials(first, last)\n")
    scope = dict(expect=base['revision'], allow=files, require=['project:endpoint:portal:GET /initials'])
    preview = scan(project, **scope, check=True)
    result = scan(project, **scope, preview=preview['revision'])
    snapshot = Path(result['map']).parent
    assert json.loads((snapshot / 'manifest.json').read_text())['parent'] == base['revision']
    edges = snapshot / 'graph/edges.jsonl'
    links = {(e['source'], e['relation'], e['target']) for e in map(json.loads, edges.read_text().splitlines())}
    assert ('project:fn:portal.label', 'CALLS', 'project:fn:directory.initials') in links
    assert ('project:endpoint:portal:GET /initials', 'HANDLED_BY', 'project:fn:portal.label') in links
    sys.path.insert(0, str(project))
    from portal import app
    assert app.routes['/summary']('Ada', 'Lovelace') == 'Ada Lovelace'
    assert app.routes['/initials'](' ada ', ' lovelace ') == 'AL'
    assert app.routes['/initials'](' ', '') == ''
    original = pointer.read_bytes()
    edges.write_text('corrupted')
    rejected('digest mismatch')
    print('PASS: empty project, exclusions, refresh, impact, stale/scope guards, routes, corruption')

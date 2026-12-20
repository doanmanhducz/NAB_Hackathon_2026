"""Synthetic Spring / React map. No target execution."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from atlas import scan, read_previous

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp).resolve()
    store = root / '.atlas/poc'
    controller = root / 'Users.java'
    controller.write_text('''package demo;
@RestController @RequestMapping(path="/api") class Users {
    private Directory directory;
    @GetMapping("/users/{id}") String user(String id) { return directory.find(id); }
    @PostMapping(value="/users") void save() {}
    // @GetMapping("/fake") void fake() {}
}
''')
    (root / 'Directory.java').write_text('package demo; class Directory { String find(String id) {return id;} }')
    (root / 'App.jsx').write_text('''import Profile from './Profile';
export default function App(){ return <Profile/>; }''')
    (root / 'Profile.tsx').write_text('''import {get as load} from './api';
export default function Profile() { useEffect(() => { load(1) }, []); return <div/>; };''')
    (root / 'api.ts').write_text('export const get = (id:number) => fetch(`/api/users/${id}`);')
    (root / 'save.js').write_text('export function save(){ axios.post("/api/users", {}); fetch(url); }')
    base = scan(root)
    meta, nodes, edges = read_previous(store)
    assert len(meta['source_hashes']) == 6, meta['source_hashes']
    assert scan(root)['unchanged']
    assert nodes['project:fn:demo.Directory.find(String)']['provenance'] == 'Directory.java:1'
    links = {(e['source'], e['relation'], e['target']) for e in edges.values()}
    route = 'project:endpoint:demo.Users:GET /api/users/{id}'
    assert ('project:fn:App.jsx:App', 'CALLS', 'project:fn:Profile.tsx:Profile') in links
    assert ('project:fn:Profile.tsx:Profile', 'CALLS', 'project:fn:api.ts:get') in links
    assert ('project:fn:api.ts:get', 'INVOKES', route) in links
    assert (route, 'HANDLED_BY', 'project:fn:demo.Users.user(String)') in links
    assert ('project:fn:demo.Users.user(String)', 'CALLS', 'project:fn:demo.Directory.find(String)') in links
    assert ('project:fn:save.js:save', 'INVOKES', 'project:endpoint:demo.Users:POST /api/users') in links
    assert all(e['certainty'] == 'inferred' for e in edges.values() if e['relation'] == 'INVOKES')
    assert not any('fake' in key for key in nodes) and base['unresolved']
    controller.write_text(controller.read_text().replace('/users/{id}', '/people/{id}'))
    scope = dict(expect=base['revision'], allow=['Users.java'])
    preview = scan(root, **scope, check=True)
    assert 'project:fn:App.jsx:App' in preview['delta']['affected']
    assert read_previous(store)[0] == meta
    scan(root, **scope, preview=preview['revision'])
    assert route not in read_previous(store)[1]
    current = read_previous(store)[0]
    for name in ['Users.java', 'App.jsx']:
        source = root / name
        original = source.read_bytes()
        source.write_text('class Broken {')
        try:
            scan(root)
        except ValueError as error:
            assert 'syntax' in str(error), error
        else:
            raise AssertionError('Expected syntax failure: ' + name)
        assert read_previous(store)[0] == current
        source.write_bytes(original)
    print('PASS: React JSX/TSX, JS/TS, Spring routes, service calls, cross-stack impact and scoped refresh')

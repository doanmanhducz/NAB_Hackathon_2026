"""Run only against a reviewed synthetic history_demo.py workspace."""
import csv
import io
import sys
from datetime import date, datetime
from pathlib import Path
from unittest.mock import patch

project = Path(sys.argv[1]).resolve()
if (project / 'bank.py').read_bytes() != (Path(__file__).parent / 'fixtures/history_portal/bank.py').read_bytes():
    raise ValueError('Unexpected bank fixture')
sys.path.insert(0, str(project))
import bank
import exports

request = bank.app.handlers['POST', '/exports']
get = bank.app.handlers['GET', '/exports/{ref}']
start, end = date(2026, 5, 1), date(2026, 5, 30)
args = ('C1', 'A1', 'K1', start, end)


def decision(fn, *values, error=None):
    before = len(bank.AUDIT)
    try:
        result = fn(*values)
    except (ValueError, PermissionError) as exc:
        if error is None or not isinstance(exc, error):
            raise
        result = None
    else:
        assert error is None, f'Expected {error} from {fn.__name__}'
    assert len(bank.AUDIT) == before + 1, fn.__name__
    return result


assert bank.history('C1', 'A1', start, end) == [(date(2026, 5, 12), 250)]
decision(request, 'C2', *args[1:], error=PermissionError)
decision(request, *args[:-1], date(2026, 5, 31), error=ValueError)
decision(request, *args[:2], '', start, end, error=ValueError)
ref, state = decision(request, *args)
assert state == 'requested' and ref
assert decision(request, *args) == (ref, state)
decision(request, *args[:-1], start, error=ValueError)
decision(get, 'C1', ref, error=ValueError)
decision(exports.process, 'C1', ref, error=PermissionError)
assert decision(exports.process, bank.PROCESSOR, ref) == 'ready'
decision(exports.process, bank.PROCESSOR, ref, error=ValueError)
assert decision(request, *args) == (ref, 'ready')
assert list(csv.reader(io.StringIO(decision(get, 'C1', ref)))) == [['date', 'cents'], ['2026-05-12', '250']]
for actor in ('C2', 'auditor'):
    decision(get, actor, ref, error=PermissionError)
decision(get, 'C1', 'unknown-id', error=PermissionError)
bank.OWNERS['A1'] = 'C2'
for actor in ('C1', 'C2'):
    decision(get, actor, ref, error=PermissionError)
decision(request, *args, error=PermissionError)
other, _ = decision(request, 'C2', *args[1:])
assert other != ref
failed, _ = decision(request, 'C2', 'A2', *args[2:])
assert failed not in (ref, other)
with patch.object(exports, 'history', side_effect=RuntimeError('synthetic failure')):
    assert decision(exports.process, bank.PROCESSOR, failed) == 'failed'
assert decision(request, 'C2', 'A2', *args[2:]) == (failed, 'failed')
decision(exports.process, bank.PROCESSOR, failed, error=ValueError)
decision(get, 'C2', failed, error=ValueError)
for operation, outcome, opaque, timestamp in bank.AUDIT:
    assert operation and outcome and opaque and isinstance(timestamp, datetime)
    assert all(raw not in str((operation, outcome, opaque)) for raw in ['A1', 'A2', 'K1', 'unknown-id', '2026-05-12', 'synthetic failure'])
assert {event[2] for event in bank.AUDIT} >= {ref, other, failed}
assert len({event[1] for event in bank.AUDIT}) >= 3
print(f'PASS: H1–H4, CSV contents, existing history, {len(bank.AUDIT)} audited decisions')

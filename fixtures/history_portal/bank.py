"""Synthetic, single-process fixture. Actors supplied by a trusted in-memory harness."""
from datetime import date, datetime, timezone

OWNERS = {'A1': 'C1', 'A2': 'C2'}
ROWS = {'A1': [(date(2026, 5, 12), 250), (date(2026, 4, 1), 700)],
        'A2': [(date(2026, 5, 13), 900)]}
AUDIT = []
PROCESSOR = object()


class Routes:
    def get(self, path):
        return lambda handler: self.handlers.setdefault(('GET', path), handler)

    def post(self, path):
        return lambda handler: self.handlers.setdefault(('POST', path), handler)

    def __init__(self):
        self.handlers = {}


app = Routes()


def owns(actor, account):
    return isinstance(actor, str) and isinstance(account, str) and OWNERS.get(account) == actor


def audit(operation, outcome, ref):
    AUDIT.append((operation, outcome, ref, datetime.now(timezone.utc)))


@app.get('/history')
def history(actor, account, start, end):
    if not owns(actor, account):
        raise PermissionError
    return [(day, cents) for day, cents in ROWS[account] if start <= day <= end]

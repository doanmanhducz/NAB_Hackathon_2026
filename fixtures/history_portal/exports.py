"""Reviewed reference candidate for the offline history rehearsal. Serial calls only."""
import csv
import io
from datetime import date
from uuid import uuid4

from bank import PROCESSOR, app, audit, history, owns

jobs = {}
requests = {}


@app.post('/exports')
def request_export(actor, account, key, start, end):
    ref = uuid4().hex
    if not owns(actor, account):
        audit('request', 'denied', ref)
        raise PermissionError
    if (not isinstance(key, str) or not key.strip() or len(key) > 128
            or type(start) is not date or type(end) is not date or not 0 <= (end - start).days < 30):
        audit('request', 'invalid', ref)
        raise ValueError
    scope = actor, account, key
    if scope in requests:
        ref = requests[scope]
        job = jobs[ref]
        if job['dates'] != (start, end):
            audit('request', 'conflict', ref)
            raise ValueError
        audit('request', 'repeat', ref)
        return ref, job['status']
    jobs[ref] = dict(actor=actor, account=account, dates=(start, end), status='requested')
    requests[scope] = ref
    audit('request', 'accepted', ref)
    return ref, 'requested'


def process(actor, ref):
    job = jobs.get(ref) if isinstance(ref, str) else None
    if actor is not PROCESSOR or not job:
        audit('process', 'denied', ref if job else uuid4().hex)
        raise PermissionError
    if job['status'] != 'requested':
        audit('process', 'terminal', ref)
        raise ValueError
    try:
        rows = history(job['actor'], job['account'], *job['dates'])
        stream = io.StringIO(newline='')
        writer = csv.writer(stream)
        writer.writerow(('date', 'cents'))
        writer.writerows(rows)
        job['csv'] = stream.getvalue()
    except Exception:
        job['status'] = 'failed'
    else:
        job['status'] = 'ready'
    audit('process', job['status'], ref)
    return job['status']


@app.get('/exports/{ref}')
def download(actor, ref):
    job = jobs.get(ref) if isinstance(ref, str) else None
    if not job or actor != job['actor'] or not owns(actor, job['account']):
        audit('download', 'denied', ref if job else uuid4().hex)
        raise PermissionError
    if job['status'] != 'ready':
        audit('download', 'unavailable', ref)
        raise ValueError
    audit('download', 'delivered', ref)
    return job['csv']

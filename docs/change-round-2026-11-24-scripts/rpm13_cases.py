"""Cases (client notes items 22-24): due date and time, case owner, who works on it, who inspects it, who closes it
(status Resolved); Escalate on every case. Applied to RPM-13 (4 list pages) and every Create Case form."""
import re, glob, os
from cr import *

STAFF = ['Neha Mathew (Guest Relations)', 'Anita Menon (Front Office)', 'Sunita Ranjan (Housekeeping)', 'Joseph Kurian (Engineering)',
         'Rahul Varma (Duty Manager)', 'Vikram Nair (GM)']
OWNER = 'Neha Mathew (Guest Relations)'


def due_fields(pre, d, t):
    dd = '-'.join(reversed(d.split('-')))  # 22-10-2026 -> 2026-10-22
    return (inp(f'{pre}-dued', 'Due date', dd, 'date', 'From the time limits of RPS-09; can be shortened', req=True, fw='s')
            + inp(f'{pre}-duet', 'Due time', t, 'time', req=True, fw='s')
            + sel(f'{pre}-owner', 'Case owner', STAFF, OWNER, 'Answers for the case until it is closed', req=True)
            + sel(f'{pre}-worker', 'Working on it', STAFF, STAFF[2], 'Staff of the department who does the work')
            + sel(f'{pre}-insp', 'Inspected by', ['(not yet inspected)'] + STAFF, '(not yet inspected)', 'Supervisor who checks the work before closing')
            + '<div class="field"><span class="field__label">Closed by <span class="rps-auto" title="Filled by the system">auto</span></span>'
              f'<div class="rps-static" id="{pre}-closed">Set when the case is resolved</div><span class="field__hint">Status becomes Resolved</span></div>')


def drawer(s):
    def f(m):
        pre = m.group(1)
        return due_fields(pre, m.group(2), m.group(3))
    return re.subn(r'<div class="field"><span class="field__label">Due time <span class="rps-auto" title="Filled by the system">auto</span></span>'
                   r'<div class="rps-static" id="([^"]+)-due">(\d\d-\d\d-\d{4}) (\d\d:\d\d)</div><span class="field__hint">[^<]*</span></div>', f, s)


def resolve(s):
    def f(m):
        body = m.group(0)
        if 'Inspected by' in body:
            return body
        cid = m.group(1)
        extra = (sel(f'p33i-{cid}', 'Inspected by', STAFF, STAFF[4], 'Who checked that the problem is really fixed', req=True)
                 + '<div class="field"><span class="field__label">Closed by <span class="rps-auto" title="Filled by the system">auto</span></span>'
                   '<div class="rps-static">Neha Mathew (you) · status Resolved</div></div>')
        return body.replace('<div class="field field--toggle"><label class="sw" for="p33b', extra + '<div class="field field--toggle"><label class="sw" for="p33b', 1)
    return re.subn(r'<div class="modal[^"]*" id="rpm-p33-([A-Z0-9-]+)".*?</div></div></div>', f, s, flags=re.S)


def create(s):
    def f(m):
        body = m.group(0)
        if '-owner"' in body:
            return body
        pid = m.group(1)
        extra = (sel(f'p15o-{pid}', 'Case owner', STAFF, OWNER, req=True)
                 + inp(f'p15d-{pid}', 'Due date', '2026-10-22', 'date', fw='s', req=True)
                 + inp(f'p15t-{pid}', 'Due time', '18:00', 'time', fw='s', req=True)
                 + sel(f'p15i-{pid}', 'Inspected by', STAFF, STAFF[4], 'Checks the work before the case is closed'))
        return re.sub(r'(<label class="field__label" for="[^"]*-assign">Assign to </label>.*?</div></div>)', lambda mm: mm.group(1) + extra, body, count=1, flags=re.S)
    return re.subn(r'<div class="modal[^"]*" id="rpm-p15-([a-z0-9-]+)".*?</form></div>', f, s, flags=re.S)


if __name__ == '__main__':
    tot = {'drawer': 0, 'resolve': 0, 'create': 0, 'files': 0}
    for fp in glob.glob(os.path.join(ROOT, 'reputation-manager', '**', '*.html'), recursive=True):
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        s = rd(rel)
        t, a = drawer(s)
        t, b = resolve(t)
        t, c = create(t)
        if t != s:
            wr(rel, t); tot['files'] += 1
        tot['drawer'] += a; tot['resolve'] += b; tot['create'] += c
    print(tot)

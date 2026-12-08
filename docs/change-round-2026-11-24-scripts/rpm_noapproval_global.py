"""Reply approval removed everywhere in the Reputation pages (client notes item 20).
RPM-04 Approval Queue and RPM-M04 Approve Reply are archived; links go to the review inbox."""
import re, glob, os, shutil
from cr import *

ARCH = os.path.join(ROOT, '..', 'live screens_ARCHIVE', 'removed-screens-2026-11-24')
REPL = [
    ('href="/reputation-manager/rpm-04-approval-queue/approved.html"', 'href="/reputation-manager/rpm-02-review-inbox/replied.html"'),
    ('href="/reputation-manager/rpm-04-approval-queue/rejected.html"', 'href="/reputation-manager/rpm-02-review-inbox/needs-reply.html"'),
    ('href="/reputation-manager/rpm-04-approval-queue/" data-leads-to="RPM-04"', 'href="/reputation-manager/rpm-02-review-inbox/needs-reply.html" data-leads-to="RPM-02"'),
    ('href="/reputation-manager/rpm-04-approval-queue/"', 'href="/reputation-manager/rpm-02-review-inbox/needs-reply.html"'),
    ('href="/reputation-manager/rpm-m04-approve-reply/"', 'href="/reputation-manager/rpm-m03-review-and-quick-reply/"'),
    ('Reply waiting approval', 'Draft reply not sent'),
    ('Approvals waiting more than 4 hours', 'Draft replies not sent for more than 4 hours'),
    ('replies waiting', 'draft replies not sent'),
    ('Open the approval queue →', 'Open the review →'),
    ('value="Waiting approval"', 'value="Draft ready"'),
    ('Waiting approval', 'Draft ready'),
    ('waiting approval', 'draft ready'),
]


def run():
    files = glob.glob(os.path.join(ROOT, 'reputation-manager', '**', '*.html'), recursive=True) + \
        glob.glob(os.path.join(ROOT, 'reputation-manager-setup', '**', '*.html'), recursive=True)
    n = 0
    for f in files:
        if 'rpm-04-approval-queue' in f or 'rpm-m04-approve-reply' in f:
            continue
        rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
        s = rd(rel)
        t = s
        for a, b in REPL:
            t = t.replace(a, b)
        t = re.sub(r' · waiting for ([A-Z][a-z]+ [A-Z][a-z]+)', r' · draft by \1', t)
        if t != s:
            wr(rel, t); n += 1
    print('pages changed', n)
    os.makedirs(ARCH, exist_ok=True)
    for d in ('rpm-04-approval-queue', 'rpm-m04-approve-reply'):
        src = os.path.join(ROOT, 'reputation-manager', d)
        if os.path.isdir(src):
            shutil.move(src, os.path.join(ARCH, d))
            print('archived', d)


if __name__ == '__main__':
    run()

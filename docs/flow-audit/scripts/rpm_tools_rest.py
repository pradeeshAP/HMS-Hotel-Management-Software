"""Reputation design round 2026-11-16 F – the tool rows rpm_tabs_tools.py could not place.
RPM-02: Columns / Export join the bulk bar row (one row instead of two).  RPM-04: the bare count row is removed.
RPS-02 / 04 / 16: Columns / Export move to the page-header actions.
Run from the project root: python docs/flow-audit/scripts/rpm_tools_rest.py
"""
import glob, re, sys
sys.path.insert(0, 'docs/flow-audit/scripts')
sys.stdout.reconfigure(encoding='utf8')
from importlib import util
spec = util.spec_from_file_location('rt', 'docs/flow-audit/scripts/rpm_tabs_tools.py')

def read(p):
    with open(p, encoding='utf8', newline='') as f:
        return f.read()

def write(p, t):
    with open(p, 'w', encoding='utf8', newline='') as f:
        f.write(t)

def div_end(t, start):
    depth = 0
    for m in re.compile(r'<(/?)div\b[^>]*>').finditer(t, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError

COUNT = re.compile(r'<span class="fd-muted(?: rpm-cnt)?">\s*[\d,]+ [a-z][a-z ]*</span>')

def take_bar(t):
    s = t.find('<div class="s-toolbar rps-listbar"')
    if s < 0:
        return t, None
    e = div_end(t, s)
    body = t[s:e]
    body = body[body.index('>') + 1:-6]
    body = COUNT.sub('', body).strip()
    # drop the newline that followed the removed row
    if t[e:e + 1] == '\n':
        e += 1
    return t[:s] + t[e:], body

for f in sorted(glob.glob('reputation-manager/rpm-02-review-inbox/*.html')):
    t = read(f)
    t, body = take_bar(t)
    if body is None:
        continue
    m = re.search(r'<div class="rpm-bulk[^"]*"[^>]*>', t)
    e = div_end(t, m.start())
    t = t[:e - 6] + '<span class="rpm-bulk__end">%s</span>' % body + t[e - 6:]
    write(f, t); print('bulk bar', f)

for f in sorted(glob.glob('reputation-manager/rpm-04-approval-queue/*.html')):
    t = read(f)
    t, body = take_bar(t)
    if body is None:
        continue
    assert body == '', (f, body)
    write(f, t); print('count row removed', f)

for code in ('rps-02-review-sources', 'rps-04-reply-templates', 'rps-16-settings-audit'):
    f = 'reputation-manager-setup/%s/index.html' % code
    t = read(f)
    t, body = take_bar(t)
    if body is None:
        continue
    i = t.index('<div class="page-header__actions">') + len('<div class="page-header__actions">')
    t = t[:i] + body + t[i:]
    write(f, t); print('header actions', f)

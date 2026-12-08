"""Client notes 114: remove Room Discrepancies (HK-10) with its report HK-R04 and output HK-O04.
Folders go to ../live screens_ARCHIVE/removed-screens-2026-11-24/; every element that links to them is removed."""
import re, os, glob, shutil
from cr import *

ARCH = os.path.join(ROOT, '..', 'live screens_ARCHIVE', 'removed-screens-2026-11-24')
DIRS = ['housekeeping/hk-10-room-discrepancies', 'housekeeping/hk-o04-discrepancy-report', 'housekeeping/hk-r04-discrepancy-history']
LINK = re.compile(r'/housekeeping/(?:hk-10-room-discrepancies|hk-o04-discrepancy-report|hk-r04-discrepancy-history)/')


def enclosing(s, pos, tags=('tr', 'li', 'article')):
    best = None
    for tg in tags:
        a = s.rfind(f'<{tg}', 0, pos)
        if a < 0:
            continue
        # ensure the tag is open at pos (no close between)
        if s.rfind(f'</{tg}>', a, pos) != -1:
            continue
        b = s.find(f'</{tg}>', pos)
        if b < 0:
            continue
        b += len(f'</{tg}>')
        if best is None or a > best[0]:
            best = (a, b)
    return best


changed = []
for fp in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
    if rel.split('/')[0] in ('docs', 'dev-tools') or any(rel.startswith(d) for d in DIRS):
        continue
    s = rd(rel)
    if not LINK.search(s):
        continue
    t = s
    guard = 0
    while True:
        m = None
        for x in LINK.finditer(t):
            # sidebar items are handled by the menu script
            pre = t[max(0, x.start() - 60):x.start()]
            if 'class="nav__item' in t[t.rfind('<', 0, x.start()):x.start()]:
                continue
            m = x; break
        if not m or guard > 50:
            break
        guard += 1
        e = enclosing(t, m.start())
        if not e:
            print('NO ENCLOSING', rel); break
        t = t[:e[0]] + t[e[1]:]
    if t != s:
        wr(rel, t); changed.append(rel)
print('pages', len(changed)); [print('  ', c) for c in changed]
os.makedirs(ARCH, exist_ok=True)
for d in DIRS:
    if os.path.isdir(p(d)):
        shutil.move(p(d), os.path.join(ARCH, os.path.basename(d)))
        print('archived', d)

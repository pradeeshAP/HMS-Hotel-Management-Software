"""Item 276: Room Allocation (FD-40) – every allocated booking has its own Check-in button (as on Arrivals, FD-02);
not-allocated rows say 'Allocate first'. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
P = 'front-desk/fd-40-room-allocation/index.html'
s = rd(P)
anch = set(re.findall(r'id="(FK\d+)"', rd('front-desk/fd-03-check-in/index.html')))
if 'ra-ci' not in s:
    def fix(m):
        row = m.group(0); bk = m.group(1); yes = m.group(2) == 'al-yes'
        href = '/front-desk/fd-03-check-in/' + ('#' + bk if bk in anch else '')
        add = ('<a class="btn btn--primary btn--xs ra-ci" href="%s" data-leads-to="FD-03">Check-in</a>' % href) if yes else \
              '<small class="ra-ci ra-ci--off">Allocate first</small>'
        return re.sub(r'(data-label="Allocation"[^>]*>.*?</span>)(</td>)', lambda q: q.group(1) + add + q.group(2), row, count=1, flags=re.S)
    s, n = re.subn(r'<tr class="ra-(FK\d+)[^"]*(al-\w+)[^>]*>.*?</tr>', fix, s, flags=re.S)
    wr(P, s); print('rows', n)
    c = 'front-desk/fd-40-room-allocation/fd-40-room-allocation.css'
    wr(c, rd(c) + '\n/* 2026-12-04 (client 276): Check-in per allocated booking, as on Arrivals */\n'
       'td[data-label="Allocation"] { white-space: nowrap; }\n.ra-ci { margin-left: 6px; vertical-align: middle; }\n'
       '.ra-ci--off { color: var(--ink-3, #6b7280); font-size: 11.5px; }\n')

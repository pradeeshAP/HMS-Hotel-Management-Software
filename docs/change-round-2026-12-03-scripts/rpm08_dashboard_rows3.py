"""Item 8, third pass: websites (wide) + topics in one row; alerts + competitor rank in the last row; complaint bars
scaled to their own maximum. Idempotent."""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span

P = 'reputation-manager/rpm-01-reputation-dashboard/index.html'
CSS = 'reputation-manager/rpm-01-reputation-dashboard/rpm-01-reputation-dashboard.css'
s = rd(P)
if 'rd-row--d rd-row--e' not in s:
    def take(t, needle, tag):
        k = t.find(needle); i = t.rfind('<' + tag, 0, k); a, b = span(t, i, tag); return t[a:b]
    rc = take(s, 'class="rd-row rd-row--c"', 'div'); rd_ = take(s, 'class="rd-row rd-row--d"', 'div')
    rank = take(rc, 'data-code="RPM-01-comp"', 'a')
    rc2 = rc.replace(rank, '')
    rd2 = rd_.replace('class="rd-row rd-row--d"', 'class="rd-row rd-row--d rd-row--e"', 1)
    rd2 = rd2[:-len('</div>')] + rank + '</div>'
    s = s.replace(rc, rc2).replace(rd_, rd2)
    # complaint bars: scale to the biggest complaint (4)
    k = s.find('Complained about'); e = s.find('</ul>', k)
    seg = re.sub(r'--v:(\d+)%', lambda m: '--v:%d%%' % min(100, round(int(m.group(1)) * 24 / 4)), s[k:e])
    s = s[:k] + seg + s[e:]
    wr(P, s)
c = rd(CSS)
if '/* rows v3 */' not in c:
    c += r'''
/* rows v3 */
.rd-row--c{grid-template-columns:1.45fr 1fr}
.rd-row--e{grid-template-columns:1.9fr 1fr}
body[data-code="RPM-01"] .rd-row--e .rd-alerts .rpm-als{grid-template-columns:1fr 1fr}
.rd-topics .rd-tl{gap:14px}
@media (max-width:1280px){.rd-row--c,.rd-row--e{grid-template-columns:1fr}}
'''
    wr(CSS, c)
print('rows v3')

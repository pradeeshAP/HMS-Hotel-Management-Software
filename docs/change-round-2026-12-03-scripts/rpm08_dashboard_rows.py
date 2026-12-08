"""Item 8, second pass: row balance – Needs attention full width (4 columns); websites, topics and competitor rank in one
row; alerts full width in two columns. Idempotent."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span

P = 'reputation-manager/rpm-01-reputation-dashboard/index.html'
CSS = 'reputation-manager/rpm-01-reputation-dashboard/rpm-01-reputation-dashboard.css'
s = rd(P)
if 'rd-row--d' not in s:
    def take(t, needle, tag):
        k = t.find(needle); i = t.rfind('<' + tag, 0, k); a, b = span(t, i, tag); return t[a:b]
    rb = take(s, 'class="rd-row rd-row--b"', 'div'); rc = take(s, 'class="rd-row rd-row--c"', 'div')
    att = take(rb, 'aria-labelledby="t-att"', 'section'); sites = take(rb, 'aria-labelledby="t-site"', 'section')
    topics = take(rc, 'aria-labelledby="t-top"', 'section'); rank = take(rc, 'data-code="RPM-01-comp"', 'a'); al = take(rc, 'aria-labelledby="t-al"', 'section')
    new = ('<div class="rd-row rd-row--b">' + att + '</div>\n<div class="rd-row rd-row--c">' + sites + topics + rank + '</div>\n'
           '<div class="rd-row rd-row--d">' + al + '</div>')
    i = s.find(rb); j = s.find(rc) + len(rc)
    s = s[:i] + new + s[j:]
    wr(P, s)
c = rd(CSS)
if '/* rows v2 */' not in c:
    c += r'''
/* rows v2 */
.rd-row--b,.rd-row--d{grid-template-columns:1fr}
.rd-row--c{grid-template-columns:1.25fr 1fr .85fr}
body[data-code="RPM-01"] .rd-att .rpm-att__grid{grid-template-columns:repeat(4,minmax(0,1fr))}
body[data-code="RPM-01"] .rd-alerts .rpm-als{max-height:none;display:grid;grid-template-columns:1fr 1fr;column-gap:24px}
.rd-mix .rd-dist{flex:1;justify-content:space-around}
@media (max-width:1280px){.rd-row--c{grid-template-columns:1fr 1fr}.rd-row--c>.rd-rank{grid-column:1/-1}body[data-code="RPM-01"] .rd-att .rpm-att__grid{grid-template-columns:1fr 1fr}}
@media (max-width:1024px){.rd-row--c{grid-template-columns:1fr}body[data-code="RPM-01"] .rd-alerts .rpm-als{grid-template-columns:1fr}}
@media (max-width:760px){body[data-code="RPM-01"] .rd-att .rpm-att__grid{grid-template-columns:1fr}}
'''
    wr(CSS, c)
print('rows v2')

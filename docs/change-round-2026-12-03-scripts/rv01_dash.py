"""Item 242: RV-01 Revenue Dashboard – yesterday's date written out, 'vs budget' as a % value, Forecast month end
replaced by Year to date (financial year from 1 Apr), occupied green / not occupied red (the occupancy heat scale of
revenue.css, used by RV-01 and the Demand Calendar RV-05, runs from red when empty to green when full). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'revenue-management/rv-01-revenue-dashboard/index.html'
s = rd(P)
YD = 'Yesterday · Wed 21 Oct 2026'


def pct(a, b):
    v = (a - b) / b * 100
    return ('+' if v >= 0 else '−') + '%.1f %%' % abs(v), 'rv-pos' if v >= 0 else 'rv-neg'


def inr(v):
    t = str(int(round(v)))
    if len(t) <= 3:
        return '₹' + t
    h, tl = t[:-3], t[-3:]
    return '₹' + re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', h) + ',' + tl


# (label, yesterday, budget_y, ly_y, mtd, budget_m, ly_m, ytd, budget_ytd, ly_ytd, fmt)
K = [('Occupancy', 71.4, 74.0, 66.0, 76.0, 74.0, 69.8, 72.8, 71.5, 68.9, 'pc'),
     ('ADR', 8412, 8400, 7980, 8606, 8400, 7990, 8215, 8100, 7820, 'inr'),
     ('RevPAR', 6009, 6216, 5267, 6542, 6216, 5577, 5981, 5792, 5388, 'inr'),
     ('Room revenue (net)', 546780, 565656, 479297, 12572781, 11947152, 10717911, 111030684, 107522688, 100022832, 'inr'),
     ('TRevPAR', 18385, 15800, 14200, 15373, 12600, 13350, 14960, 13900, 13480, 'inr')]
fmt = lambda v, f: ('%.1f %%' % v) if f == 'pc' else inr(v)

if 'Year to date' not in s:
    i = s.find('<table class="dt__table gl-tbl hr-kpi"')
    j = s.find('</table>', i) + len('</table>')
    head = ('<table class="dt__table gl-tbl hr-kpi" data-code="RV-01-kpis" data-mc>\n                <caption class="sr-only">KPIs</caption>\n'
            '                <thead><tr><th scope="col"></th><th scope="col" class="dt__th--right">%s</th><th scope="col" class="dt__th--right">vs budget</th>'
            '<th scope="col" class="dt__th--right">Month to date</th><th scope="col" class="dt__th--right">vs budget</th>'
            '<th scope="col" class="dt__th--right">Year to date</th><th scope="col" class="dt__th--right">vs budget</th></tr></thead>\n                <tbody>\n                ') % YD
    body = ''
    for lab, y, by, ly, m, bm, lm, t, bt, lt, f in K:
        def pair(col, v, b, l):
            p, cls = pct(v, b)
            return ('<td class="dt__td dt__td--right nw num" data-label="%s" data-w2>%s</td>'
                    '<td class="dt__td dt__td--right nw num" data-label="vs budget" data-w2><span class="%s">%s</span><span class="fd-sub">budget %s · LY %s</span></td>'
                    % (col, fmt(v, f), cls, p, fmt(b, f), fmt(l, f)))
        body += ('<tr><td class="dt__td" data-w2 data-t><b>%s</b></td>' % lab + pair(YD, y, by, ly) + pair('Month to date', m, bm, lm)
                 + pair('Year to date', t, bt, lt) + '</tr>')
    s = s[:i] + head + body + '\n                </tbody>\n                </table>' + s[j:]
    s = s.replace('Actuals after the night audit (FD-R12); the forecast month end adds the forecast of RV-04 to the actual days.',
                  'Actuals after the night audit (FD-R12). vs budget is the difference to the budget in per cent; year to date runs from 1 Apr 2026 (financial year).')
# tiles: yesterday's date
s = s.replace('<span class="st-tile__l">Yesterday occupancy</span>', '<span class="st-tile__l">Occupancy · Wed 21 Oct</span>', 1)
s = s.replace('<span class="st-tile__l">Yesterday ADR</span>', '<span class="st-tile__l">ADR · Wed 21 Oct</span>', 1)
s = s.replace('<small class="st-tile__u">+2.0 pts vs budget · ADR ₹8,606</small>', '<small class="st-tile__u">+2.7 % vs budget · ADR ₹8,606</small>', 1)
wr(P, s)
print('RV-01 ok', s.count('Year to date'), s.count('Forecast month end'))

# occupied green, not occupied red – one scale for every revenue heat map
c = 'css/aviv/revenue.css'
t = rd(c)
if 'client 242' not in t:
    t += ('\n/* 2026-12-03 (client 242 / 247): occupied green, not occupied red – the same scale everywhere */\n'
          '.rv-oc--h0, .rv-hc--h0 { background: #f6c9c3; color: #8a1f17; }\n'
          '.rv-oc--h1, .rv-hc--h1 { background: #f9ddc4; color: #8a3d12; }\n'
          '.rv-oc--h2, .rv-hc--h2 { background: #f6ecc4; color: #6e5410; }\n'
          '.rv-oc--h3, .rv-hc--h3 { background: #d6ecd9; color: #1f5a33; }\n'
          '.rv-oc--h4, .rv-hc--h4 { background: #a9d8b5; color: #154a28; }\n'
          '.rv-oc--h5, .rv-hc--h5 { background: #6fbf86; color: #0b3318; }\n')
    wr(c, t)

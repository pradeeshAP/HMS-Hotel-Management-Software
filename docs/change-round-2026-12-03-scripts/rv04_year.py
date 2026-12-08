"""Item 246: Forecast – next 12 months: Budget occupancy removed; the same month last year (occupancy and ADR) and the
competitor trend (comp-set median rate from the rate shopper, RV-08, and its change against last year) added. Idempotent."""
import os, re, sys, zlib
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'revenue-management/rv-04-forecast/index.html'
s = rd(P)


def inr(v):
    t = str(int(v))
    if len(t) <= 3:
        return t
    h, tl = t[:-3], t[-3:]
    return re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', h) + ',' + tl


if 'Same month last year' not in s:
    a = s.index('data-code="RV-04-year"'); b = s.index('</table>', a)
    seg = s[a:b]
    seg = seg.replace('<th scope="col" class="dt__th--right">Budget occupancy</th>',
                      '<th scope="col" class="dt__th--right">Same month last year</th><th scope="col" class="dt__th--right">Competitor trend</th>', 1)

    def row(m):
        r = m.group(0)
        mon = re.search(r'<b>([^<]+)</b>', r).group(1)
        h = zlib.crc32(mon.encode())
        occ = int(re.search(r'data-label="Occupancy" data-w2>(\d+) %', r).group(1))
        adr = int(re.sub(r'\D', '', re.search(r'data-label="ADR">([^<]+)<', r).group(1)))
        ly_occ = occ - (h % 7 - 1)
        ly_adr = round(adr * (0.93 + (h % 5) / 100) / 50) * 50
        comp = round(adr * (1.04 + (h % 9) / 100) / 50) * 50
        ch = (h % 11) - 3
        cls = 'rv-up' if ch >= 0 else 'rv-dn'
        ly = ('<td class="dt__td dt__td--right nw num" data-label="Same month last year">%d %%<span class="fd-sub">ADR ₹%s</span></td>' % (ly_occ, inr(ly_adr)))
        ct = ('<td class="dt__td dt__td--right nw num" data-label="Competitor trend" data-w2>₹%s<span class="fd-sub %s">%s%d %% vs last year</span></td>'
              % (inr(comp), cls, '+' if ch >= 0 else '−', abs(ch)))
        return re.sub(r'<td class="dt__td dt__td--right nw num" data-label="Budget occupancy" data-w2>[^<]*</td>', lambda _: ly + ct, r, count=1)
    seg = re.sub(r'<tr><td class="dt__td nw" data-label="Month".*?</tr>', row, seg, flags=re.S)
    s = s[:a] + seg + s[b:]
    s = s.replace('<p class="fd-sec__d">The 365-day view by month: rooms, occupancy, ADR and revenue (seasons of RSS-09).</p>',
                  '<p class="fd-sec__d">The 365-day view by month: rooms, occupancy, ADR and revenue (seasons of RSS-09), against the same month last year. '
                  'Competitor trend: the comp-set median rate for the month from the rate shopper (<a class="fd-link" href="/revenue-management/rv-08-competitor-rates/" data-leads-to="RV-08">RV-08</a>, '
                  'searched up to 365 days ahead) and how it moved against last year.</p>', 1)
    wr(P, s)
    print('RV-04 year table', seg.count('Competitor trend'), seg.count('Budget occupancy'))

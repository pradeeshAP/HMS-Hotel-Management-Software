"""Items 258–259: Competitor Rates (RV-08) and Competitor Set (RVS-02).
258 – rates can be corrected by hand when the shopper / AI fails: 'Edit rates manually' opens the existing form (it had no opener).
259 – the suggestion is the closest competitor minus an amount set in RVS-02 (₹200); a new table shows, per competitor,
      the lowest price across the OTAs from the last online search (07:00 / 15:00), not typed.
Idempotent."""
import os, re, sys, zlib
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

LESS = 200
P = 'revenue-management/rv-08-competitor-rates/index.html'
s = rd(P)
num = lambda t: int(re.sub(r'[^\d]', '', t))


def inr(v):
    t = str(int(v))
    if len(t) <= 3:
        return t
    h, tl = t[:-3], t[-3:]
    return re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', h) + ',' + tl


# competitor grid -> {hotel: [rate or None per date]}
a = s.index('data-code="RV-08-grid" data-nosort')
b = s.index('</table>', a)
comp = []
for r in re.findall(r'<tr>.*?</tr>', s[a:b], re.S):
    h = re.search(r'<b>([^<]+)</b><span class="fd-sub">', r)
    if not h:
        continue
    cells = re.findall(r'<td class="dt__td dt__td--right[^"]*"[^>]*>(.*?)</td>', r, re.S)
    comp.append((h.group(1), [None if 'sold out' in c else num(re.sub(r'<[^>]+>', '', c)) for c in cells]))
short = lambda n: n.replace('&amp;', '&').split(' (')[0].replace(' Resort & Spa', '').replace(' Hotel Marine Drive', '').replace(' Kochi Bolgatty', '').replace(' Kochi', '')

if 'rv08-closest' not in s:
    a = s.index('id="rv08-sugg"')
    b = s.index('</table>', a)
    seg = s[a:b]
    seg = seg.replace('<th scope="col" class="dt__th--right">Comp-set median</th>',
                      '<th scope="col" class="dt__th--right">Comp-set median</th><th scope="col" class="dt__th--right rv08-closest">Closest competitor</th>', 1)
    rows = re.findall(r'<tr><td class="dt__td nw" data-label="Date">.*?</tr>', seg, re.S)
    for i, r in enumerate(rows):
        ours = num(re.search(r'data-label="Our base rate now">([^<]+)<', r).group(1))
        cands = [(abs(v[i] - ours), v[i], n) for n, v in comp if v[i]]
        _, cr, cn = min(cands)
        sug = max(6400, cr - LESS)
        ch = sug - ours
        nr = r.replace('<td class="dt__td dt__td--right num" data-label="Our base rate now">',
                       '<td class="dt__td dt__td--right num" data-label="Closest competitor">₹%s<span class="fd-sub">%s</span></td><td class="dt__td dt__td--right num" data-label="Our base rate now">' % (inr(cr), short(cn)), 1)
        nr = re.sub(r'(data-label="Suggested"><b>)₹[\d,]+', lambda m: m.group(1) + '₹' + inr(sug), nr, count=1)
        nr = re.sub(r'<td class="dt__td dt__td--right num rv-(?:up|down|dn)?" data-label="Change">[^<]*</td>|<td class="dt__td dt__td--right num[^"]*" data-label="Change">[^<]*</td>',
                    '<td class="dt__td dt__td--right num %s" data-label="Change">%s₹%s</td>' % ('rv-up' if ch >= 0 else 'rv-dn', '+' if ch >= 0 else '-', inr(abs(ch))), nr, count=1)
        nr = re.sub(r'(data-label="Why">)[^<]*', lambda m: m.group(1) + '₹%d below %s, the closest competitor (amount set in RVS-02)' % (LESS, short(cn)), nr, count=1)
        seg = seg.replace(r, nr, 1)
    seg = seg.replace('Our Garden Deluxe base rate (single, room only) against the median of the comparable rooms of the comp set.',
                      'Our Garden Deluxe base rate (single, room only) against the comp set. The suggestion is the competitor closest to our rate, '
                      'less ₹%d (set in <a class="fd-link" href="/revenue-management-setup/rvs-02-competitor-set-and-rate-shopper/#rvs02-map" data-leads-to="RVS-02">Competitor Set, RVS-02</a>), never below the floor of RVS-04.' % LESS, 1)
    s = s[:a] + seg + s[b:]

    # lowest across the OTAs (dynamic – last online search)
    otas = ['Booking.com', 'Agoda', 'MakeMyTrip', 'Expedia']
    body = ''
    for n, v in comp:
        base = v[0]
        rates = [base + (zlib.crc32((n + o).encode()) % 9 - 4) * 50 for o in otas]
        lo = min(rates)
        body += ('<tr><td class="dt__td nw" data-label="Hotel"><b>%s</b></td>' % n
                 + ''.join('<td class="dt__td dt__td--right num" data-label="%s">%s₹%s%s</td>' % (o, '<b>' if r == lo else '', inr(r), '</b>' if r == lo else '') for o, r in zip(otas, rates))
                 + '<td class="dt__td nw" data-label="Lowest on"><span class="pill pill--ready">%s</span> ₹%s</td></tr>' % (otas[rates.index(lo)], inr(lo)))
    lowest = min((min(base_ + (zlib.crc32((n + o).encode()) % 9 - 4) * 50 for o in otas), n) for n, v in comp for base_ in [v[0]])
    sec = ('<section class="fd-sec cc-sec" data-code="RV-08-ota" id="rv08-ota"><h2 class="fd-sec__t">Lowest price across the OTAs – Thu 22 Oct</h2>'
           '<p class="fd-sec__d">Searched online by the rate shopper at every shop (07:00 and 15:00) – the figures change with each search and are never typed. '
           'Lowest in the comp set today: <b>%s</b> at ₹%s.</p><div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc>'
           '<caption class="sr-only">Lowest price across the OTAs</caption><thead><tr><th scope="col">Hotel</th>%s<th scope="col">Lowest on</th></tr></thead><tbody>%s</tbody></table></div></div>'
           '<p class="field__hint">Last search 22-10-2026 07:00 · next 15:00. A wrong figure can be corrected with <a class="fd-link" href="#rv08-manual">Edit rates manually</a>.</p></section>'
           % (lowest[1], inr(lowest[0]), ''.join('<th scope="col" class="dt__th--right">%s</th>' % o for o in otas), body))
    i = s.index('<div class="hr-bar-btn rv-bar no-print">')
    s = s[:i] + sec + s[i:]
    # 258 – opener for the manual form
    s = s.replace('Comp set (RVS-02)</a>\n              </div>',
                  'Comp set (RVS-02)</a><a class="btn btn--primary" href="#rv08-manual"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#pencil"/></svg>Edit rates manually</a>\n              </div>', 1)
    assert 'href="#rv08-manual"' in s
    wr(P, s)
    print('RV-08 done')

R = 'revenue-management-setup/rvs-02-competitor-set-and-rate-shopper/index.html'
r = rd(R)
if 'rvs02-less' not in r:
    r = r.replace('<option selected>Booking.com, then Agoda, then MakeMyTrip</option><option>Agoda first</option><option>MakeMyTrip first</option><option>Lowest of all OTAs</option>',
                  '<option>Booking.com, then Agoda, then MakeMyTrip</option><option>Agoda first</option><option>MakeMyTrip first</option><option selected>Lowest of all OTAs</option>', 1)
    add = ('<div class="field" data-fw="s"><label class="field__label" for="rvs02-less">Suggest below the closest competitor by</label>'
           '<div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num" id="rvs02-less" inputmode="decimal" value="%d"></div>'
           '<span class="field__hint">Suggested rate on Competitor Rates (RV-08)</span></div>'
           '<div class="field field--toggle"><label class="sw" for="rvs02-live"><input id="rvs02-live" type="checkbox" role="switch" checked><span class="sw__track"></span>'
           'Search the OTAs online at every shop (07:00 and 15:00) and show who is lowest</label></div>'
           '<div class="field field--toggle"><label class="sw" for="rvs02-man"><input id="rvs02-man" type="checkbox" role="switch" checked><span class="sw__track"></span>'
           'Allow competitor rates to be corrected by hand when the search fails</label></div>') % LESS
    r = r.replace('<option>Breakfast (CP)</option></select><svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div></div></div><p class="field__hint">Comparable room types',
                  '<option>Breakfast (CP)</option></select><svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div></div>' + add + '</div><p class="field__hint">Comparable room types', 1)
    assert 'rvs02-less' in r
    wr(R, r)
    print('RVS-02 done')

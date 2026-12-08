"""RV-08 Competitor Rates (client notes 39-41, 9): comparable room types at the base rate, single occupancy; manual update
of a wrong competitor rate; suggested rate by date from the competitor rates; competitor prices through the connected OTAs."""
import re, statistics
from cr import *

f = 'revenue-management/rv-08-competitor-rates/index.html'
s = rd(f)
COMP = {'Taj Malabar Resort &amp; Spa': ('Superior Room', 'Deluxe Pool View', 'Luxury Suite', 'Presidential Suite'),
        'Casino Hotel (CGH Earth)': ('Standard Room', 'Superior Room', 'Suite', '–'),
        'Crowne Plaza Kochi': ('Deluxe Room', 'Premium Lake View', 'Junior Suite', 'Crowne Suite'),
        'The Gateway Hotel Marine Drive': ('Superior Room', 'Deluxe Sea View', 'Executive Suite', '–'),
        'Grand Hyatt Kochi Bolgatty': ('King Room', 'Lagoon View King', 'Grand Suite', 'Presidential Suite'),
        'Le Meridien Kochi': ('Deluxe Room', 'Premium Pool View', 'Executive Suite', 'Royal Suite')}

if 'RV-08-sugg' not in s:
    a = s.find('data-code="RV-08-grid" data-nosort'); b = s.find('</table>', a)
    grid = s[a:b]
    heads = re.findall(r'<th scope="col" class="dt__th--right">([^<]+)</th>', grid)
    cols = {h: [] for h in heads}
    for r in re.findall(r'<tr>(.*?)</tr>', grid, re.S):
        if 'data-label="Hotel"' not in r or 'weight' not in r:
            continue
        for h in heads:
            m = re.search(r'data-label="%s"[^>]*>₹([\d,]+)<' % re.escape(h), r)
            if m:
                cols[h].append(int(m.group(1).replace(',', '')))
    pct = {}
    pr = re.search(r'<tr>((?:(?!</tr>).)*Median above / below our rate(?:(?!</tr>).)*)</tr>', grid, re.S)
    for h in heads:
        m = re.search(r'data-label="%s"[^>]*>([+−-][\d.]+) %%' % re.escape(h), pr.group(1)) if pr else None
        pct[h] = float(m.group(1).replace('−', '-')) if m else 10.0
    rows = ''
    for h in heads:
        med = statistics.median(cols[h]) if cols[h] else 0
        ours = round(med / (1 + pct[h] / 100) / 50) * 50
        sug = round(med * 0.94 / 50) * 50
        diff = sug - ours
        dcls = 'rv-up' if diff > 0 else 'rv-dn'
        rows += (f'<tr><td class="dt__td nw" data-label="Date"><b>{h}</b></td><td class="dt__td dt__td--right num" data-label="Comp-set median">₹{med:,.0f}</td>'
                 f'<td class="dt__td dt__td--right num" data-label="Our base rate now">₹{ours:,}</td><td class="dt__td dt__td--right num" data-label="Suggested"><b>₹{sug:,}</b></td>'
                 f'<td class="dt__td dt__td--right num {dcls}" data-label="Change">{"+" if diff >= 0 else "−"}₹{abs(diff):,}</td>'
                 f'<td class="dt__td" data-label="Why">6 % below the comp-set median (pricing rule 3, RVS-05)</td>'
                 f'<td class="dt__td nw" data-label="Action"><a class="btn btn--xs btn--primary" href="/revenue-management/rv-06-rate-grid/#rv06-sugg" data-leads-to="RV-06">Apply in rate grid</a></td></tr>')
    sugg = ('<section class="fd-sec cc-sec" data-code="RV-08-sugg" id="rv08-sugg"><h2 class="fd-sec__t">Suggested rate by date</h2>'
            '<p class="fd-sec__d">Our Garden Deluxe base rate (single, room only) against the median of the comparable rooms of the comp set. Apply sends the date to the rate grid (RV-06), where the room-type rules work out the other rates.</p>'
            '<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Suggested rate by date</caption>'
            '<thead><tr><th scope="col">Date</th><th scope="col" class="dt__th--right">Comp-set median</th><th scope="col" class="dt__th--right">Our base rate now</th>'
            '<th scope="col" class="dt__th--right">Suggested</th><th scope="col" class="dt__th--right">Change</th><th scope="col">Why</th><th scope="col">Action</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></div></section>')
    maprows = ''.join(f'<tr><td class="dt__td nw" data-label="Hotel"><b>{h}</b></td>' + ''.join(f'<td class="dt__td" data-label="{rt}">{x}</td>' for rt, x in zip(['GDLX', 'PDLX', 'DLXS', 'PRMS'], v)) +
                      '<td class="dt__td nw" data-label="Action"><a class="btn btn--xs" href="/revenue-management-setup/rvs-02-competitor-set-and-rate-shopper/#rvs02-map">Change</a></td></tr>' for h, v in COMP.items())
    cmap = ('<section class="fd-sec cc-sec" data-code="RV-08-map"><h2 class="fd-sec__t">Comparable room types</h2>'
            '<p class="fd-sec__d">Rates are compared room type to comparable room type, at the base rate for one adult (single occupancy). Set in RVS-02.</p>'
            '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Comparable room types</caption><thead><tr><th scope="col">Competitor</th>'
            '<th scope="col">Our GDLX Garden Deluxe</th><th scope="col">Our PDLX Pool Deluxe</th><th scope="col">Our DLXS Deluxe Suite</th><th scope="col">Our PRMS Premium Suite</th><th scope="col">Action</th></tr></thead>'
            f'<tbody>{maprows}</tbody></table></div></section>')
    e = s.find('</section>', b) + len('</section>')
    s = s[:e] + sugg + cmap + s[e:]
    # wording: base rate, single occupancy, comparable room type
    s = s.replace('Lowest available rate with breakfast (length of stay 1, two adults) of the hotels of the comp set',
                  'Base rate of the comparable room type for one adult (single occupancy, length of stay 1, room only) of the hotels of the comp set')
    s = s.replace('and where our Garden Deluxe Room stands.', 'and where our Garden Deluxe Room stands. A rate marked ✎ was corrected by hand.')
    # one manual correction shown
    s = s.replace('<td class="dt__td dt__td--right nw num" data-label="We 28" data-m>₹7,199</td>',
                  '<td class="dt__td dt__td--right nw num" data-label="We 28" data-m><span class="rv-man" title="Corrected by hand by Arjun Menon – shopper read a member rate">₹7,450 ✎</span></td>', 1)
    # manual update button + pop-up
    s = s.replace('<a class="btn btn--primary" href="#refreshed">Import / refresh</a>',
                  '<a class="btn" href="#rv08-manual">' + ic('pencil') + 'Update a rate manually</a><a class="btn btn--primary" href="#refreshed">Import / refresh</a>', 1)
    hotels = list(COMP.keys())
    body = ('<div class="s-grid2">' + sel('rv08m-h', 'Competitor', [h.replace('&amp;', '&amp;') for h in hotels], hotels[1], req=True)
            + inp('rv08m-d', 'Date', '2026-10-28', 'date', req=True, fw='s') + inp('rv08m-d2', 'To date', '2026-10-28', 'date', 'For a range of dates', fw='s')
            + sel('rv08m-rt', 'Comparable to our', ['GDLX Garden Deluxe', 'PDLX Pool Deluxe', 'DLXS Deluxe Suite', 'PRMS Premium Suite'], 'GDLX Garden Deluxe', fw='m')
            + sel('rv08m-occ', 'Occupancy', ['Single (base rate)', 'Double'], 'Single (base rate)', fw='m')
            + '<div class="field" data-fw="s"><label class="field__label" for="rv08m-r">Correct rate</label><div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span>'
              '<input class="field__input num" id="rv08m-r" inputmode="decimal" value="7,450"></div><span class="field__hint">Shopped: ₹7,199</span></div>'
            + sel('rv08m-why', 'Reason', ['Shopper read a member / mobile-only rate', 'Wrong room type picked up', 'Shown sold out but open', 'Rate looks wrong – checked on the website', 'Other'], 'Shopper read a member / mobile-only rate')
            + sel('rv08m-keep', 'Keep this value', ['Until the next shop', 'Until I change it'], 'Until the next shop', fw='m')
            + '</div>')
    m = modal('rv08-manual', 'Update a competitor rate manually', 'Use when a date\'s rate looks wrong. The corrected value is marked ✎ and logged with your name.', body,
              btn('Cancel', '#main') + btn('Save rate', '#t-man', True, 'check'))
    s = insert_before(s, '<div class="fd-toast" id="t-ref"', m + toast('t-man', 'Competitor rate corrected', 'Marked ✎ in the grid; the suggested rate is worked out again. Logged in the audit.'))
    css = '\n.rv-man { border-bottom: 1px dashed currentColor; cursor: help; }\n.rv-up { color: #2F855A; } .rv-dn { color: #C05621; }\n'
    cf = 'revenue-management/rv-08-competitor-rates/rv-08-competitor-rates.css'
    wr(cf, rd(cf) + css)
    wr(f, s)
print('rv08 ok')

# RVS-02: comparable room types + shop through connected OTAs (item 9)
f2 = 'revenue-management-setup/rvs-02-competitor-set-and-rate-shopper/index.html'
t = rd(f2)
if 'id="rvs02-map"' not in t:
    sec = ('<section class="fd-sec cc-sec" id="rvs02-map" data-code="RVS-02-map"><h2 class="fd-sec__t">Rate source and comparable room types</h2>'
           '<p class="fd-sec__d">Where competitor prices come from and which of their rooms compares with ours. Prices are read at the base rate for one adult.</p><div class="s-grid2">'
           + radios('Read competitor prices from', 'rvs02-src', ['Our connected OTAs through the channel manager (about 30 OTAs)', 'Rate shopper provider (API)', 'Manual entry'],
                    'Our connected OTAs through the channel manager (about 30 OTAs)', 'With ~30 connected OTAs the competitor prices are pulled through them – no separate shopper needed.')
            + sel('rvs02-ota', 'OTA used for each competitor', ['Booking.com, then Agoda, then MakeMyTrip', 'Agoda first', 'MakeMyTrip first', 'Lowest of all OTAs'], 'Booking.com, then Agoda, then MakeMyTrip', fw='l')
            + sel('rvs02-occ', 'Occupancy compared', ['Single (base rate)', 'Double'], 'Single (base rate)', fw='m')
            + sel('rvs02-meal', 'Meal plan compared', ['Room only (EP)', 'Breakfast (CP)'], 'Room only (EP)', fw='m')
            + '</div><p class="field__hint">Comparable room types per competitor are kept on each competitor below and shown on Competitor Rates (RV-08).</p></section>')
    t = insert_before(t, '<details class="helpbox"', sec) if '<details class="helpbox"' in t else insert_before(t, '<details class="hk-sys"', sec)
    wr(f2, t)
print('rvs02 ok')

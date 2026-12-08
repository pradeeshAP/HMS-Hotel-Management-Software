"""RV-06 Rate Grid (client notes 46-56, 62): the Revenue Manager sets the base rate per day (base room, single, basic meal plan);
rules work out double / triple and CP / MAP / AP and the other room types; direct-booking rule; bulk change of the base rate
(the rest follows); contract-rate floor (to confirm); one rate published to the channel manager for every channel."""
import re
from cr import *

f = 'revenue-management/rv-06-rate-grid/index.html'
s = rd(f)

BASE = 6500           # GDLX single EP base rate, Thu 22 Oct (example of the client)
RT = [('GDLX', 'Garden Deluxe Room', 0), ('PDLX', 'Pool Deluxe Room', 600), ('DLXS', 'Deluxe Suite', 4500), ('PRMS', 'Premium Suite', 9000)]
OCC = [('Single', 0, 1), ('Double', 500, 2), ('Triple', 2000, 3)]   # add-on per room, persons
MEAL = [('EP', 0), ('CP', 799), ('MAP', 1400), ('AP', 2200)]       # per person per night


def money(v):
    s_ = f'{v:,}'
    # Indian grouping for 5-6 digit numbers
    if v >= 100000:
        t = str(v); s_ = t[:-5] + ',' + t[-5:-3] + ',' + t[-3:]
    return '₹' + s_


def matrix():
    head = '<th scope="col">Room type</th><th scope="col">Occupancy</th>' + ''.join(f'<th scope="col" class="dt__th--right">{m}</th>' for m, _ in MEAL)
    rows = ''
    for code, name, rd_ in RT:
        for i, (occ, add, n) in enumerate(OCC):
            cells = ''.join(
                f'<td class="dt__td dt__td--right" data-label="{m}"><input class="rv-mx{(" rv-mx--base" if code == "GDLX" and occ == "Single" and m == "EP" else "")}" '
                f'type="number" value="{BASE + rd_ + add + per * n}" aria-label="{code} {occ} {m}"></td>' for m, per in MEAL)
            rows += (f'<tr><th scope="row" class="dt__td nw" data-label="Room type">{"<b>" + code + "</b> " + name if i == 0 else ""}</th>'
                     f'<td class="dt__td nw" data-label="Occupancy">{occ}</td>{cells}</tr>')
    return ('<div class="s-scroll"><table class="dt__table dt--hug rv-mxt" data-nosort data-mc><caption class="sr-only">Rates by occupancy and meal plan</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')


def rules():
    def money_in(id_, label, val, hint='', fw='s'):
        return (f'<div class="field" data-fw="{fw}"><label class="field__label" for="{id_}">{label}</label><div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span>'
                f'<input class="field__input num" id="{id_}" inputmode="decimal" value="{val}"></div>{f"<span class=\"field__hint\">{hint}</span>" if hint else ""}</div>')
    return ('<div class="s-grid2 rv-rules">'
            + sel('rv-base-rt', 'Base room', ['GDLX Garden Deluxe Room'], 'GDLX Garden Deluxe Room', 'The rate you type each day', fw='m')
            + sel('rv-base-mp', 'Base meal plan', ['EP – room only', 'CP – breakfast'], 'EP – room only', 'Single occupancy, basic meal plan', fw='m')
            + money_in('rv-r-dbl', 'Double occupancy adds', '500', 'Per room per night – or type a fixed double rate in the matrix')
            + money_in('rv-r-tpl', 'Triple adds (on top of double)', '1,500', 'Third adult / extra bed')
            + money_in('rv-r-cp', 'CP adds per person', '799', 'Breakfast')
            + money_in('rv-r-map', 'MAP adds per person', '1,400', 'Breakfast + one meal')
            + money_in('rv-r-ap', 'AP adds per person', '2,200', 'All meals')
            + money_in('rv-r-pdlx', 'PDLX above GDLX', '600') + money_in('rv-r-dlxs', 'DLXS above GDLX', '4,500') + money_in('rv-r-prms', 'PRMS above GDLX', '9,000')
            + sel('rv-r-how', 'Room-type rule', ['Amount above the base room', '% above the base room'], 'Amount above the base room', fw='m')
            + '</div>')


SEC = ('<section class="fd-sec cc-sec" id="rv06-rules" data-code="RV-06-rules"><h2 class="fd-sec__t">Rate rules – one base rate, every other rate follows</h2>'
       '<p class="fd-sec__d">Type only the base rate per day (Garden Deluxe, one adult, room only). Double, triple, CP / MAP / AP and the other room types are worked out by these rules, so rates are not edited everywhere. '
       'Any cell of the matrix can still be typed by hand for a day. Starting rates stay in Setup (RSS-08 rate calendar).</p>'
       + rules() +
       f'<h3 class="rv-h3">Thu 22 Oct · base {money(BASE)} → all rates</h3>' + matrix() +
       '<div class="s-grid2">'
       + sw('rv-r-direct', 'Direct bookings (Aviv website, app, phone, walk-in, WhatsApp) get BAR', True)
       + inp('rv-r-dir-off', 'Direct booking discount', '0', 'number', '% off BAR for direct bookings (0 = BAR)', fw='s')
       + inp('rv-r-club', 'Aviv Club member discount', '10', 'number', '% off the direct rate', fw='s')
       + sw('rv-r-floor', 'The daily direct rate never goes below the highest contract rate (SL-02) – to confirm with the client', True)
       + sw('rv-r-onerate', 'One rate to every channel (same rate on Agoda, Booking.com, MakeMyTrip …); discounts are done in the channel extranet', True)
       + sel('rv-r-group', 'Group bookings', ['Manual rate only (RS-14b)', 'Rate grid with group discount'], 'Manual rate only (RS-14b)', 'Client decision 19-11-2026', fw='m')
       + '</div><div class="rv-rules__f">' + btn('Save rules', '#flow-done', True, 'check') + '</div></section>')

SUGG = ('<div class="fd-banner fd-banner--info rv-sugg" id="rv06-sugg" role="status"><div class="fd-banner__t"><strong>Suggested rates from Competitor Rates (RV-08):</strong> '
        'Thu 22 Oct ₹8,400 · Fri 23 Oct ₹9,600 · Sat 24 Oct ₹9,150 – 6 % below the comp-set median. '
        '<a class="fd-link" href="/revenue-management/rv-08-competitor-rates/#rv08-sugg" data-leads-to="RV-08">See why →</a> '
        '<a class="btn btn--sm btn--primary" href="#rv-sugg-apply">Apply suggested rates</a></div></div>')

if 'RV-06-rules' not in s:
    s = once(s, '<form action="/revenue-management/rv-06-rate-grid/#cell-saved" method="get" data-code="RV-06-form">',
             SUGG + '<form action="/revenue-management/rv-06-rate-grid/#cell-saved" method="get" data-code="RV-06-form">', 'form')
    i = s.find('data-code="RV-06-grid-t"'); j = s.find('</section>', i) + len('</section>')
    s = s[:j] + SEC + s[j:]
    s = s.replace('<span class="fd-muted">Edit a cell, Save the grid, then Publish to the rate calendar and the channels.</span>',
                  '<span class="fd-muted">Edit a base rate, Save, then Publish: the final grid goes to the rate calendar, the booking screens and the channel manager, which sends the same rate to every OTA.</span>')
    s = s.replace('<button class="btn btn--primary" type="submit" formaction="/revenue-management/rv-06-rate-grid/#published">Publish</button>',
                  '<button class="btn btn--primary" type="submit" formaction="/revenue-management/rv-06-rate-grid/#published">Publish to channel manager</button>')
    # bulk change: base rate drives the rest
    s = s.replace('<p class="modal__desc">Change BAR for many dates and room types at once. Derived plans follow; cells beyond a floor or ceiling are marked.</p>',
                  '<p class="modal__desc">Change the base rate for a From – To date range; the other room types, occupancies and meal plans follow by the rate rules. Cells beyond a floor or ceiling are marked.</p>')
    bulk_sw = sw('b-base', 'Change only the base rate (GDLX single, room only) – everything else follows the rules', True)
    s = s.replace('<fieldset class="field fd-fieldset field--wide"> <legend class="field__label">Room types (BAR)', bulk_sw + '<fieldset class="field fd-fieldset field--wide"> <legend class="field__label">Room types (BAR)', 1)
    apply = modal('rv-sugg-apply', 'Apply suggested rates', 'The base rate of these dates is changed; the rules work out the rest.',
                  '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort><thead><tr><th scope="col">Date</th><th scope="col">Base now</th><th scope="col">Suggested</th><th scope="col">Apply</th></tr></thead><tbody>'
                  + ''.join(f'<tr><td class="dt__td">{d}</td><td class="dt__td num">{a}</td><td class="dt__td num"><b>{b}</b></td><td class="dt__td"><label class="check"><input class="check__input" type="checkbox" checked><span class="check__box"></span><span class="sr-only">Apply {d}</span></label></td></tr>'
                            for d, a, b in [('Thu 22 Oct', '₹7,999', '₹8,400'), ('Fri 23 Oct', '₹8,799', '₹9,600'), ('Sat 24 Oct', '₹8,799', '₹9,150')])
                  + '</tbody></table></div>', btn('Cancel', '#main') + btn('Apply', '#cell-saved', True, 'check'))
    s = insert_before(s, '<div class="modal modal--lg" id="rv-p01"', apply)
    wr(f, s)
    cf = 'revenue-management/rv-06-rate-grid/rv-06-rate-grid.css'
    wr(cf, rd(cf) + '\n/* 2026-11-24 rate rules and matrix (client notes 47-55) */\n.rv-mx { width: 92px; text-align: right; padding: 4px 8px; border: 1px solid var(--mist, #E7E3DA); border-radius: 8px; font: inherit; font-variant-numeric: tabular-nums; }\n.rv-mx--base { border-color: var(--gold); box-shadow: 0 0 0 2px rgb(var(--gold-rgb, 200 169 106) / .3); font-weight: 600; }\n.rv-h3 { margin: 16px 0 8px; font-size: 15px; }\n.rv-rules__f { display: flex; justify-content: flex-end; margin-top: 12px; }\n.rv-sugg .btn { margin-left: 8px; }\n')
print('rv06 ok')

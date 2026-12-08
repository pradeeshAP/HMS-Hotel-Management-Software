"""Items 249–253: Rate Grid (RV-06).
249 – one base price per room type (1 adult, 1 night): the grid is the base rate of each room type, the 'PDLX / DLXS / PRMS
      above GDLX' rule is gone.
250 – automatic increments per room type for double occupancy and each additional guest.
251 – a base-rate change updates every linked rate plan at once (switch + list of linked plans), example ₹6,400 → ₹6,900.
252 – RS-05 fills the adjusted rate (rs05-calc.js reads data-occ-add, written here into RS-05).
253 – group bookings and contract rates are not adjusted.
Meal-plan amounts are read-only here and come from Rate Plans (RSS-07, single owner). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'revenue-management/rv-06-rate-grid/index.html'
s = rd(P)
CHEV = '<svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
RT = [('GDLX', 'Garden Deluxe Room', 6400, 500), ('PDLX', 'Pool Deluxe Room', 7000, 500),
      ('DLXS', 'Deluxe Suite', 10900, 1000), ('PRMS', 'Premium Suite', 15400, 1500)]
XG = 1500           # each additional guest (extra bed), the hotel's extra-bed price
EPOFF, MAP, AP = 799, 1399, 2598   # per guest, from RSS-07 (BAR-EP / BAR-MAP / BAR-AP follow BAR-CP)


def inr(v):
    t = str(int(v))
    if len(t) <= 3:
        return t
    h, tl = t[:-3], t[-3:]
    return re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', h) + ',' + tl


def money(fid, val, label):
    return ('<div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span>'
            '<input class="field__input num" id="%s" inputmode="decimal" value="%s" aria-label="%s"></div>' % (fid, inr(val), label))


if 'rv06-inc' not in s:
    a = s.index('<section class="fd-sec cc-sec" id="rv06-rules"')
    b = s.index('</section>', a) + len('</section>')
    old = s[a:b]
    # keep the direct / club / floor / one-rate switches of the old section
    keep = re.search(r'<div class="s-grid2"><div class="field field--toggle"><label class="sw" for="rv-r-direct">.*?</div></div><div class="rv-rules__f">', old, re.S).group(0)
    keep = re.sub(r'<div class="field" data-fw="m"><label class="field__label" for="rv-r-group">.*?</div></div>(?=</div><div class="rv-rules__f">)', '', keep, flags=re.S)
    keep = keep[:-len('<div class="rv-rules__f">')]
    inc = ''
    for code, name, base, dbl in RT:
        inc += ('<tr><th scope="row" class="dt__td nw" data-label="Room type"><span class="code-chip">%s</span> %s</th>'
                '<td class="dt__td dt__td--right" data-label="Base rate · 1 adult">%s</td>'
                '<td class="dt__td dt__td--right" data-label="Double occupancy adds">%s</td>'
                '<td class="dt__td dt__td--right" data-label="Each additional guest adds">%s</td>'
                '<td class="dt__td dt__td--right num" data-label="Double">₹%s</td>'
                '<td class="dt__td dt__td--right num" data-label="Double + 1 guest">₹%s</td></tr>'
                % (code, name, money('rv-b-%s' % code.lower(), base, '%s base rate' % code),
                   money('rv-d-%s' % code.lower(), dbl, '%s double occupancy adds' % code),
                   money('rv-x-%s' % code.lower(), XG, '%s additional guest adds' % code),
                   inr(base + dbl), inr(base + dbl + XG)))
    mx = ''
    for code, name, base, dbl in RT:
        for occ, g, cp in (('Single', 1, base), ('Double', 2, base + dbl), ('Double + 1 guest', 3, base + dbl + XG)):
            cell = lambda plan, v, cls='': ('<td class="dt__td dt__td--right" data-label="%s"><input class="rv-mx%s" type="number" value="%d" aria-label="%s %s %s"></td>'
                                            % (plan, cls, v, code, occ, plan))
            mx += ('<tr><th scope="row" class="dt__td nw" data-label="Room type">%s</th><td class="dt__td nw" data-label="Occupancy">%s</td>'
                   % ('<b>%s</b> %s' % (code, name) if g == 1 else '', occ)
                   + cell('EP', cp - EPOFF * g) + cell('CP', cp, ' rv-mx--base' if g == 1 else '') + cell('MAP', cp + MAP * g) + cell('AP', cp + AP * g) + '</tr>')
    new = ('<section class="fd-sec cc-sec" id="rv06-rules" data-code="RV-06-rules"><h2 class="fd-sec__t">Rate rules – one base rate per room type, every other rate follows</h2>'
           '<p class="fd-sec__d">Each room type has one base rate a day: <b>1 adult, 1 night</b>, on the base plan BAR-CP of Rate Plans (RSS-07). Double occupancy and '
           'additional guests are added automatically by the amounts below, and the meal plans follow RSS-07. Change a base rate and every linked rate plan is '
           'updated at once – example: Garden Deluxe base ₹6,400 → double occupancy ₹6,900 (+₹500). A cell of the matrix can still be typed by hand for a day.</p>'
           '<h3 class="rv-h3" id="rv06-inc">Automatic increments by room type</h3>'
           '<div class="s-scroll"><table class="dt__table dt--hug rv-inct" data-nosort data-mc><caption class="sr-only">Base rate and increments by room type</caption>'
           '<thead><tr><th scope="col">Room type</th><th scope="col" class="dt__th--right">Base rate · 1 adult</th><th scope="col" class="dt__th--right">Double occupancy adds</th>'
           '<th scope="col" class="dt__th--right">Each additional guest adds</th><th scope="col" class="dt__th--right">Double</th><th scope="col" class="dt__th--right">Double + 1 guest</th></tr></thead>'
           '<tbody>' + inc + '</tbody></table></div>'
           '<p class="field__hint rv-mealsrc">Meal plans per guest, from <a class="fd-link" href="/setup/rss-07-rate-plans/" data-leads-to="RSS-07">Rate Plans (RSS-07)</a>: '
           'EP −₹799 (no breakfast) · MAP +₹1,399 (dinner) · AP +₹2,598 (lunch and dinner). Children up to 11 stay free with the existing beds.</p>'
           '<div class="s-grid2"><div class="field field--toggle"><label class="sw" for="rv-r-link"><input id="rv-r-link" type="checkbox" role="switch" checked><span class="sw__track"></span>'
           'A base-rate change updates every linked rate plan at once</label></div>'
           '<div class="field field--toggle"><label class="sw" for="rv-r-res"><input id="rv-r-res" type="checkbox" role="switch" checked><span class="sw__track"></span>'
           'New Reservation (RS-05) fills the adjusted rate when a rate plan and the guests are picked</label></div></div>'
           '<h3 class="rv-h3">Rate plans linked to the base rate</h3>'
           '<div class="s-scroll"><table class="dt__table dt--hug rv-linkt" data-nosort data-mc><caption class="sr-only">Rate plans and whether they follow the base rate</caption>'
           '<thead><tr><th scope="col">Rate plan</th><th scope="col">Follows the base rate</th><th scope="col">How</th></tr></thead><tbody>'
           '<tr><td class="dt__td" data-label="Rate plan"><b>BAR-CP</b> best available, breakfast</td><td class="dt__td" data-label="Follows"><span class="pill pill--ready">Yes</span></td><td class="dt__td" data-label="How">Base rate + occupancy increments</td></tr>'
           '<tr><td class="dt__td" data-label="Rate plan"><b>BAR-EP · BAR-MAP · BAR-AP</b></td><td class="dt__td" data-label="Follows"><span class="pill pill--ready">Yes</span></td><td class="dt__td" data-label="How">BAR-CP ± the meal amount per guest (RSS-07)</td></tr>'
           '<tr><td class="dt__td" data-label="Rate plan"><b>CLUB · ADV15 · PKG-AYUR</b> member, advance purchase, packages</td><td class="dt__td" data-label="Follows"><span class="pill pill--ready">Yes</span></td><td class="dt__td" data-label="How">The discount or package rule of RSS-07</td></tr>'
           '<tr><td class="dt__td" data-label="Rate plan"><b>OTA rates</b> (Booking.com, Agoda, MakeMyTrip …)</td><td class="dt__td" data-label="Follows"><span class="pill pill--ready">Yes</span></td><td class="dt__td" data-label="How">Pushed through the <a class="fd-link" href="/revenue-management/rv-13-channel-manager/" data-leads-to="RV-13">Channel Manager (RV-13)</a></td></tr>'
           '<tr><td class="dt__td" data-label="Rate plan"><b>CORP · AGENT</b> contract rates</td><td class="dt__td" data-label="Follows"><span class="pill pill--ooo">No</span></td><td class="dt__td" data-label="How">Fixed in the contract – <a class="fd-link" href="/sales/sl-02-corporate-and-agent-rates/" data-leads-to="SL-02">Corporate &amp; Agent Rates (SL-02)</a></td></tr>'
           '<tr><td class="dt__td" data-label="Rate plan"><b>GROUP</b> group bookings</td><td class="dt__td" data-label="Follows"><span class="pill pill--ooo">No</span></td><td class="dt__td" data-label="How">Rate agreed per group – <a class="fd-link" href="/reservation/rs-14-group-reservation/new-group.html" data-leads-to="RS-14b">Group booking (RS-14b)</a></td></tr>'
           '</tbody></table></div>'
           '<h3 class="rv-h3">Every rate worked out from the base rates (a quiet day)</h3><div class="s-scroll"><table class="dt__table dt--hug rv-mxt" data-nosort data-mc><caption class="sr-only">Rates by occupancy and meal plan</caption>'
           '<thead><tr><th scope="col">Room type</th><th scope="col">Occupancy</th><th scope="col" class="dt__th--right">EP</th><th scope="col" class="dt__th--right">CP</th><th scope="col" class="dt__th--right">MAP</th><th scope="col" class="dt__th--right">AP</th></tr></thead>'
           '<tbody>' + mx + '</tbody></table></div>'
           + keep +
           '<div class="rv-rules__f"><a class="btn btn--primary" href="#flow-done"><svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#check"/></svg>Save rules</a></div></section>')
    s = s[:a] + new + s[b:]
    s = s.replace('<span class="cc-kpi__s">the other plans follow it (RSS-07)</span>', '<span class="cc-kpi__s">base rate · 1 adult, 1 night – every plan follows</span>', 1)
    s = s.replace('<h2 class="fd-sec__t">BAR by date – next 14 days</h2>', '<h2 class="fd-sec__t">Base rate by date – one per room type (1 adult, 1 night) – next 14 days</h2>', 1)
    wr(P, s)
    print('RV-06 rules rebuilt')

c = 'revenue-management/rv-06-rate-grid/rv-06-rate-grid.css'
t = rd(c)
if '.rv-inct' not in t:
    wr(c, t + '\n/* 2026-12-03 (client 249–253): base rate per room type, increments, linked plans */\n'
           '.rv-inct .field__wrap--money { min-width: 120px; }\n'
           '.rv-inct, .rv-linkt { margin-bottom: 4px; }\n'
           '.rv-mealsrc { margin: 4px 0 12px; }\n')

# 252 – RS-05 reads the double-occupancy amounts
R = 'reservation/rs-05-new-reservation/index.html'
r = rd(R)
if 'data-occ-add' not in r:
    tag = '<i hidden data-occ-add="%s"></i>' % ' '.join('%s:%d' % (c_, d) for c_, _, _, d in RT)
    i = r.rindex('</main>')
    r = r[:i] + tag + r[i:]
    wr(R, r)
    print('RS-05 occupancy amounts added')

"""Items 70, 71 – HLP (heat, light & power) cost and meter types.
MTS-09 Utility Meters: Meter type (Electricity / Water / Gas / Diesel / Solar / Other) in the Add form and the list,
three more meters (rooftop solar, STP treated water, hot-water heat pump).
MT-09 Utility Meter Readings: type on every meter, the new meters, an HLP cost card (cost today by utility, per
occupied room, share) with other HLP costs and an "Add HLP cost" pop-up (bill image upload).
MT-R06 Utilities consumption: the new meters, type filter options, HLP cost KPI.
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
TYPES = ['Electricity', 'Water', 'Gas', 'Diesel', 'Solar', 'Other']
TYPE = {1: 'Electricity', 2: 'Electricity', 3: 'Electricity', 4: 'Electricity', 5: 'Electricity', 6: 'Electricity',
        7: 'Diesel', 8: 'Diesel', 9: 'Diesel', 10: 'Diesel', 11: 'Water', 12: 'Water', 13: 'Gas', 14: 'Diesel', 15: 'Diesel',
        16: 'Solar', 17: 'Water', 18: 'Other'}
NEW = [  # code, name, unit, mf, thr, tariff text, prev, cur, cons, vs, per OR
    (16, 'Rooftop solar generation', 'kWh', 1, 25, '–', '14,220', 14506, '286 kWh', '-4 %', '4.54'),
    (17, 'STP treated water (reuse)', 'kL', 1, 20, '–', '4,410', 4448, '38 kL', '+2 %', '0.60'),
    (18, 'Hot water – heat pump', 'kWh', 1, 20, '–', '22,960', 23148, '188 kWh', '+1 %', '2.98'),
]
UNITS = ['kWh', 'kVAh', 'hours', 'kL', 'kg', 'litres', 'm³']
TYPE_OPTS = ''.join('<option>%s</option>' % t for t in TYPES)


def typ_select(code, name, sel):
    return ('<label class="sr-only" for="ty-MTR-%02d">Meter type of %s</label><select class="field__input field__input--select mt-in-n" id="ty-MTR-%02d" name="type_MTR-%02d">'
            % (code, name, code, code) + ''.join('<option%s>%s</option>' % (' selected' if t == sel else '', t) for t in TYPES) + '</select>')


# ---------------------------------------------------------------- MTS-09
P = 'engineering-setup/mts-09-utility-meters/index.html'
s = rd(P)
if 'id="mt-ty"' not in s:
    s = s.replace('<div class="s-grid2 la-cols la-cols--5"><div class="field"><label class="field__label" for="mt-n">Meter',
                  '<div class="s-grid2 la-cols la-cols--6"><div class="field"><label class="field__label" for="mt-n">Meter', 1)
    s = s.replace('<div class="field" data-fw="x"><label class="field__label" for="mt-u">Unit',
                  '<div class="field" data-fw="x"><label class="field__label" for="mt-ty">Meter type <span class="field__req" title="Required">*</span></label><div class="field__wrap"><select class="field__input field__input--select" id="mt-ty" name="type" required><option value="" selected disabled>Choose</option>'
                  + TYPE_OPTS + '</select>' + SVG % 'chevron-down' + '</div><span class="field__hint">Groups the readings and the HLP cost</span></div>\n              '
                  '<div class="field" data-fw="x"><label class="field__label" for="mt-u">Unit', 1)
    # unit lists everywhere get m³ (piped gas)
    s = s.replace('<option>litres</option></select>', '<option>litres</option><option>m³</option></select>')
    s = s.replace('<option selected>litres</option></select>', '<option selected>litres</option><option>m³</option></select>')
    # Type column
    s = s.replace('<thead><tr><th scope="col">Meter</th><th scope="col">Unit</th>',
                  '<thead><tr><th scope="col">Meter</th><th scope="col">Type</th><th scope="col">Unit</th>', 1)
    def addtype(m):
        code = int(m.group(2)); name = re.sub(r'<[^>]+>', '', m.group(1))
        return m.group(0) + '<td class="dt__td" data-label="Type">' + typ_select(code, name, TYPE.get(code, 'Other')) + '</td>'
    s = re.sub(r'<td class="dt__td nw" data-label="Meter" data-w data-t><strong>([^<]+)</strong><span class="fd-sub">MTR-(\d+) · read [^<]*</span></td>', addtype, s)
    # new meters before </tbody> of the list
    rows = ''
    for code, name, unit, mf, thr, tariff, *_ in NEW:
        uo = ''.join('<option%s>%s</option>' % (' selected' if u == unit else '', u) for u in UNITS)
        rows += ('<tr><td class="dt__td nw" data-label="Meter" data-w data-t><strong>%s</strong><span class="fd-sub">MTR-%02d · read 07:00</span></td>'
                 '<td class="dt__td" data-label="Type">%s</td>'
                 '<td class="dt__td" data-label="Unit"><label class="sr-only" for="un-MTR-%02d">Unit of %s</label><select class="field__input field__input--select mt-in-n" id="un-MTR-%02d" name="unit_MTR-%02d">%s</select></td>'
                 '<td class="dt__td" data-label="Multiplying factor" data-w2><label class="sr-only" for="mf-MTR-%02d">Multiplying factor of %s</label><input class="field__input num mt-in-n" id="mf-MTR-%02d" name="mf_MTR-%02d" type="number" min="1" value="%d"></td>'
                 '<td class="dt__td" data-label="Abnormal threshold" data-w2><label class="sr-only" for="th-MTR-%02d">Threshold of %s</label><input class="field__input num mt-in-n" id="th-MTR-%02d" name="thr_MTR-%02d" type="number" min="5" max="100" value="%d" required> <span class="fd-muted">%%</span></td>'
                 '<td class="dt__td nw dt__td--right num" data-e><span class="fd-muted">%s</span></td>'
                 '<td class="dt__td nw" data-label="Status" data-s><span class="pill pill--ready">%sActive</span></td></tr>'
                 ) % (name, code, typ_select(code, name, TYPE[code]), code, name, code, code, uo, code, name, code, code, mf, code, name, code, code, thr, tariff, SVG % 'check')
    k = s.find('</tbody>', s.find('data-code="MTS-09-list"'))
    s = s[:k] + rows + s[k:]
    s = s.replace('MTR-16 Solar generation (kWh) – first reading tomorrow 07:00', 'MTR-19 with its meter type – first reading tomorrow 07:00; it shows on Utility Meter Readings (MT-09) and in the HLP cost')
    s = s.replace('KSEB HT tariff ₹8.90 / kVAh, diesel ₹94.50 / litre.',
                  'KSEB HT tariff ₹8.90 / kVAh, diesel ₹94.50 / litre. The meter type groups the readings and the HLP (heat, light &amp; power) cost on MT-09; the tariff is the cost per unit used there.')
    wr(P, s); print('MTS-09 types + 3 meters')

# ---------------------------------------------------------------- MT-09
P = 'engineering-and-maintenance/mt-09-utility-meter-readings/index.html'
s = rd(P)
if 'id="mt-hlp"' not in s:
    s = s.replace('<option>All</option><option>Electricity</option><option>Water</option><option>Gas</option><option>Diesel</option></select>',
                  '<option>All</option>' + TYPE_OPTS + '</select>')
    def sub(m):
        code = int(m.group(1))
        return m.group(0)[:-len('</span>')] + ' · ' + TYPE.get(code, 'Other') + '</span>'
    s = re.sub(r'<span class="fd-sub">MTR-(\d+) · ×[\d,]+</span>', sub, s)
    rows = ''
    for code, name, unit, mf, thr, tariff, prev, cur, cons, vs, por in NEW:
        rows += ('<tr><td class="dt__td nw" data-label="Meter" data-w data-t><strong>%s</strong><span class="fd-sub">MTR-%02d · ×1 · %s</span></td>'
                 '<td class="dt__td dt__td--right num" data-label="Previous" data-w2>%s</td>'
                 '<td class="dt__td" data-label="Current" data-w2><label class="sr-only" for="rd-MTR-%02d">Current reading %s</label><input class="field__input num mr-in" id="rd-MTR-%02d" name="r_MTR-%02d" type="number" step="0.1" min="0" value="%d" required></td>'
                 '<td class="dt__td dt__td--right num" data-label="Consumption" data-w2>%s</td>'
                 '<td class="dt__td nw" data-label="vs 7-day average" data-w2><span class="fd-muted">%s</span></td>'
                 '<td class="dt__td dt__td--right num" data-label="Per occupied room" data-w2>%s</td></tr>'
                 ) % (name, code, TYPE[code], prev, code, name, code, code, cur, cons, vs, por)
    k = s.find('</tbody>', s.find('data-code="MT-09-grid"'))
    s = s[:k] + rows + s[k:]
    # HLP cost card after the Diesel card
    H = [('Electricity', 'KSEB grid (MTR-01)', '11,200 kVAh', '₹8.90 / kVAh', '₹99,680.00', '1,582.22', '74.3 %'),
         ('Solar', 'Rooftop solar (MTR-16)', '286 kWh', 'own generation', '₹0.00', '0.00', '–'),
         ('Diesel', 'DG sets – diesel used', '60 litres', '₹94.50 / litre', '₹5,670.00', '90.00', '4.2 %'),
         ('Water', 'KWA inlet (MTR-11)', '162 kL', '₹60.00 / kL', '₹9,720.00', '154.29', '7.2 %'),
         ('Gas', 'LPG bank (MTR-13)', '182 kg', '₹105.00 / kg', '₹19,110.00', '303.33', '14.2 %')]
    body = ''.join('<tr><td class="dt__td nw" data-label="Utility" data-w data-t><strong>%s</strong><span class="fd-sub">%s</span></td><td class="dt__td dt__td--right num" data-label="Used today" data-w2>%s</td>'
                   '<td class="dt__td nw" data-label="Cost per unit" data-w2>%s</td><td class="dt__td dt__td--right num" data-label="Cost today" data-w2>%s</td>'
                   '<td class="dt__td dt__td--right num" data-label="Per occupied room" data-w2>%s</td><td class="dt__td dt__td--right num" data-label="Share" data-w2>%s</td></tr>' % r for r in H)
    body += ('<tr class="tot"><td class="dt__td" data-label="Utility" data-t><strong>HLP cost today</strong><span class="fd-sub">heat, light &amp; power</span></td><td class="dt__td" data-e></td><td class="dt__td" data-e></td>'
             '<td class="dt__td dt__td--right num" data-label="Cost today"><strong>₹1,34,180.00</strong></td><td class="dt__td dt__td--right num" data-label="Per occupied room"><strong>2,129.84</strong></td><td class="dt__td dt__td--right num" data-label="Share">100 %</td></tr>')
    other = [('12 Oct 2026', 'Water', 'Water tanker – 2 loads', 'TK-4471', '₹6,500.00'),
             ('05 Oct 2026', 'Solar', 'Solar plant AMC – October', 'INV-SP-1088', '₹4,200.00'),
             ('02 Oct 2026', 'Gas', 'LPG cylinders – 4 × 19 kg (back-up)', 'HP-77125', '₹7,980.00')]
    obody = ''.join('<tr><td class="dt__td nw" data-label="Date" data-w2>%s</td><td class="dt__td" data-label="Type" data-w2>%s</td><td class="dt__td" data-label="Cost head" data-t>%s</td>'
                    '<td class="dt__td nw" data-label="Bill / challan" data-w2>%s</td><td class="dt__td dt__td--right num" data-label="Amount" data-w2>%s</td></tr>' % r for r in other)
    card = ('<section class="lf-card" id="hlp"><h3 class="lf-card__t">' + SVG % 'power' + 'HLP cost – heat, light &amp; power</h3>'
            '<p class="field__hint">Cost today = consumption × cost per unit of Engineering Setup (MTS-09). Per occupied room uses the 63 occupied rooms above. Month to date: <strong>₹31,86,420.00</strong> (₹2,214.18 per occupied room, budget ₹2,250).</p>'
            '<div class="s-scroll"><table class="dt__table" data-code="MT-09-hlp" data-mc><caption class="sr-only">HLP cost today</caption><thead><tr><th scope="col">Utility</th><th scope="col" class="dt__th--right">Used today</th><th scope="col">Cost per unit</th><th scope="col" class="dt__th--right">Cost today</th><th scope="col" class="dt__th--right">Per occupied room</th><th scope="col" class="dt__th--right">Share</th></tr></thead><tbody>'
            + body + '</tbody></table></div>'
            '<h3 class="lf-card__t">' + SVG % 'receipt' + 'Other HLP costs this month <a class="btn btn--xs" href="#mt-hlp" data-leads-to="MT-P09H" style="margin-left:auto">' + SVG % 'plus' + 'Add HLP cost</a></h3>'
            '<div class="s-scroll"><table class="dt__table" data-code="MT-09-hlp-other" data-mc><caption class="sr-only">Other HLP costs</caption><thead><tr><th scope="col">Date</th><th scope="col">Type</th><th scope="col">Cost head</th><th scope="col">Bill / challan</th><th scope="col" class="dt__th--right">Amount</th></tr></thead><tbody>'
            + obody + '</tbody></table></div></section>\n            ')
    k = s.find('<div class="fd-formfoot"><span class="fd-spacer">Consumption = ')
    s = s[:k] + card + s[k:]
    modal = ('<div class="modal" id="mt-hlp" data-code="MT-P09H" role="dialog" aria-modal="true" aria-labelledby="mt-hlp-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
             '<form class="modal__box" action="#hlp-added" method="get"><div class="modal__head"><div><h2 class="modal__title" id="mt-hlp-t">Add HLP cost <span class="code-chip">MT-P09H</span></h2>'
             '<p class="modal__desc">A heat, light &amp; power cost that is not on a meter – water tanker, LPG cylinders, solar AMC, fuel for boilers. It is added to the HLP cost of the month and to the utilities report (MT-R06).</p></div>'
             '<a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div><div class="modal__body"><div class="s-grid2">'
             '<div class="field" data-fw="s"><label class="field__label" for="hl-d">Date <span class="field__req">*</span></label><input class="field__input" id="hl-d" name="date" type="date" value="2026-10-22" required></div>'
             '<div class="field" data-fw="m"><label class="field__label" for="hl-t">Type <span class="field__req">*</span></label><div class="field__wrap"><select class="field__input field__input--select" id="hl-t" name="type" required>' + TYPE_OPTS + '</select>' + SVG % 'chevron-down' + '</div><span class="field__hint">Meter types of Engineering Setup (MTS-09)</span></div>'
             '<div class="field" data-fw="l"><label class="field__label" for="hl-h">Cost head <span class="field__req">*</span></label><input class="field__input" id="hl-h" name="head" type="text" required maxlength="60" placeholder="e.g. Water tanker – 2 loads"></div>'
             '<div class="field" data-fw="m"><label class="field__label" for="hl-b">Bill / challan no.</label><input class="field__input" id="hl-b" name="bill_no" type="text" maxlength="30"></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="hl-q">Quantity</label><input class="field__input num" id="hl-q" name="qty" type="number" min="0" step="0.01"></div>'
             '<div class="field" data-fw="s"><label class="field__label" for="hl-u">Unit</label><div class="field__wrap"><select class="field__input field__input--select" id="hl-u" name="unit">' + ''.join('<option>%s</option>' % u for u in UNITS) + '<option>lump sum</option></select>' + SVG % 'chevron-down' + '</div></div>'
             '<div class="field" data-fw="m"><label class="field__label" for="hl-a">Amount (₹) <span class="field__req">*</span></label><input class="field__input num" id="hl-a" name="amount" type="number" min="0" step="0.01" required></div>'
             '<div class="field" data-fw="l"><label class="field__label" for="hl-f">Bill image</label><input class="field__input" id="hl-f" name="bill_image" type="file" accept="image/*,application/pdf"><span class="field__hint">Photo or PDF of the bill</span></div>'
             '</div></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Add HLP cost</button></div></form></div>'
             '<div class="fd-toast" id="hlp-added" role="status" aria-live="polite">' + SVG % 'check-circle' + '<div class="fd-toast__text">HLP cost added<small>Added to the HLP cost of October and to the utilities report (MT-R06); written to the audit log.</small></div><a class="fd-toast__x" href="#hlp" aria-label="Dismiss">' + SVG % 'x' + '</a></div>')
    k = s.find('</main>')
    s = s[:k] + modal + s[k:]
    wr(P, s); print('MT-09 types, meters, HLP cost')

# ---------------------------------------------------------------- MT-R06
P = 'engineering-and-maintenance/mt-r06-utilities-consumption/index.html'
s = rd(P)
if 'HLP cost' not in s:
    s = s.replace('<option>All</option><option>Electricity</option><option>Water</option><option>Gas</option><option>Diesel</option></select>',
                  '<option>All</option>' + TYPE_OPTS + '</select>')
    s = s.replace('<ul class="o3-sum rp-sum" style="grid-template-columns:repeat(3,minmax(0,1fr))"><li><b>11,200 kVAh</b>electricity</li><li><b>162 kL</b>water</li><li><b>63</b>occupied rooms</li></ul>',
                  '<ul class="o3-sum rp-sum" style="grid-template-columns:repeat(5,minmax(0,1fr))"><li><b>11,200 kVAh</b>electricity</li><li><b>286 kWh</b>solar</li><li><b>162 kL</b>water</li><li><b>₹1,34,180.00</b>HLP cost today</li><li><b>2,129.84</b>HLP per occupied room (63)</li></ul>')
    rows = ''.join('<tr><td data-label="Meter" data-w2 data-t>%s</td><td data-label="Consumption" data-w2>%s</td><td data-label="Per occupied room" data-w2>%s</td><td data-e>–</td></tr>' % (n[1], n[8], n[10]) for n in NEW)
    k = s.find('</tbody>', s.find('<h2>Meters</h2>'))
    s = s[:k] + rows + s[k:]
    s = s.replace('Same readings as MT-09; cost per unit from Engineering Setup (MTS-09).',
                  'Same readings as MT-09; cost per unit from Engineering Setup (MTS-09). HLP cost = electricity ₹99,680.00 + diesel ₹5,670.00 + water ₹9,720.00 + LPG ₹19,110.00; other HLP costs of the month are added on MT-09.')
    wr(P, s); print('MT-R06 meters + HLP')

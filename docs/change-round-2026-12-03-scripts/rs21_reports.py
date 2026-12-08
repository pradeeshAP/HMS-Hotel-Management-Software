"""RS-21 Reservation Reports – client notes 26-28 Nov 2026, items 229-237, 239, 240 (and 205 for print formats).

* every report preview prints the filters it was run with (line under the header)  – 231, 233-236
* R01 Arrivals list: rate, check-in, check-out, room type, source, segment, agent, status, meal plan – 229
* R07 Booking pace vs last year: last year's figures and the difference                              – 230
* R08 Bookings by source: source, segment, channel, room nights, revenue, ARR                       – 231
* R09 Company / agent production: room nights and average rate                                     – 232
* R12 Tentative / auto release, R14 Payments, R15 Refunds, R17 Waitlist: check-in / check-out, guest – 233-236
* R18 Group block & pickup: check-in/out, cut-off, rooms, total booking value, amount picked up      – 237
* R20 VIP & special requests removed                                                               – 239
* R22 Channel booking report: performance of every channel, rooms produced, total amount           – 240
Idempotent: tables are rebuilt from the booking list of RS-06 each run.
Run:  python docs/change-round-2026-12-03-scripts/rs21_reports.py
"""
import os, re, sys, html, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
import bk
from bk import money, d

P = os.path.join(bk.ROOT, 'reservation/rs-21-reservation-reports/index.html')
s = open(P, encoding='utf8', newline='').read()
B = bk.load()
TODAY = dt.date(2026, 10, 22)
E = html.escape


def table(code, cap, heads, rows, right=()):
    th = ''.join(f'<th scope="col"{" class=\"dt__th--right\"" if i in right else ""}>{E(h)}</th>' for i, h in enumerate(heads))
    body = []
    for r in rows:
        tds = []
        for i, (h, v) in enumerate(zip(heads, r)):
            extra = ' data-t' if i == 0 else ''
            cls = 'dt__td nw' + (' num' if i in right else '')
            tds.append(f'<td class="{cls}" data-label="{E(h)}" data-w2{extra}>{v}</td>')
        body.append('<tr>' + ''.join(tds) + '</tr>')
    cols = ' '.join(['auto'] * len(heads))
    return (f'<section data-code="{code}">\n                    <div class="s-scroll">\n                      '
            f'<table class="dt__table rep-table dt--hug" style="--srt-cols:{cols}" data-mc><caption class="sr-only">{E(cap)}</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>' + ''.join(body) + '</tbody></table>\n                    </div>\n                  </section>')


def summary(items):
    return '<div class="rep-summary">' + ''.join(f'<div><strong>{a}</strong><span>{E(b)}</span></div>' for a, b in items) + '</div>'


def pv_span(code):
    i = s.find(f'id="pv-RS-{code}"')
    assert i > 0, code
    j = s.find("<div class=\"modal modal", i + 10)
    return i, (j if j > 0 else len(s))


def set_report(code, cap, heads, rows, summ, right=(), note=None):
    global s
    i, j = pv_span(code)
    seg = s[i:j]
    seg = re.sub(r'(?s)<div class="rep-summary">.*?</div>\s*</div>\s*(?=<section)', summary(summ), seg, count=1) if 'rep-summary' in seg else seg
    seg2 = re.sub(r'(?s)<section data-code="RS-%s">.*?</section>' % code, lambda m: table('RS-' + code, cap, heads, rows, right), seg, count=1)
    assert seg2 != seg or table('RS-' + code, cap, heads, rows, right) in seg, code
    seg = seg2
    seg = re.sub(r'<p class="rep-note">.*?</p>', '', seg)
    if note:
        seg = seg.replace('</section><footer', f'</section><p class="rep-note">{note}</p><footer', 1) if '</section><footer' in seg else \
            re.sub(r'(</section>)(\s*<footer)', r'\1<p class="rep-note">' + note + r'</p>\2', seg, count=1)
    s = s[:i] + seg + s[j:]


def guest_cell(b):
    return f'{E(b["name"])}'


# ---------- R01 arrivals ----------
arr = [b for b in B if b['arr'] == TODAY and b['status'] not in ('Cancelled', 'No-show')]
set_report('R01', 'Arrivals list',
           ['Booking', 'Guest', 'Room type', 'Rate / night', 'Meal plan', 'Check-in', 'Check-out', 'Nights', 'Source', 'Segment', 'Agent / company', 'Status'],
           [[b['id'], guest_cell(b), b['rtlabel'], money(b['rate']), b['meal'], d(b['arr']), d(b['dep']), b['nights'], E(b['source']), E(b['segment']), E(b['agent']), b['status']] for b in arr],
           [(len(arr), 'arrivals today'), (sum(b['rooms'] for b in arr), 'rooms'), ('22 Oct', 'business date')], right=(3, 7))

# ---------- R07 pace vs last year ----------
months = [('Nov 2026', 150, 132, 1268000, 1104000), ('Dec 2026', 115, 128, 1086000, 1152000), ('Jan 2027', 101, 88, 912000, 776000)]
rows = []
for m, ty, ly, rty, rly in months:
    diff = ty - ly
    rows.append([m, ty, ly, (f'+{diff}' if diff > 0 else f'<span class="neg">{diff}</span>'), money(rty), money(rly), f'{(ty - ly) / ly * 100:+.1f} %'.replace('+-', '-')])
set_report('R07', 'Booking pace vs last year', ['Month', 'Room nights on books', 'Same day last year', 'Difference', 'Revenue on books', 'Revenue same day last year', 'Change'], rows,
           [(sum(x[1] for x in months), 'room nights on books'), (sum(x[2] for x in months), 'same day last year'), ('22 Oct', 'business date')], right=(1, 2, 3, 4, 5, 6),
           note='Last year = bookings on the books for the same stay month as at 22-10-2025 (history kept from the previous PMS import).')

# ---------- R08 by source ----------
CH = {'Booking.com': 'OTA', 'Agoda': 'OTA', 'Expedia': 'OTA', 'MakeMyTrip / Goibibo': 'OTA', 'EaseMyTrip': 'OTA', 'Trip.com': 'OTA',
      'Travel agent': 'Travel agent', 'Company booking': 'Company', 'Aviv mobile app': 'Aviv app / website', 'Aviv website': 'Aviv app / website'}
agg = {}
for b in B:
    if b['status'] == 'Cancelled':
        continue
    k = b['source']
    a = agg.setdefault(k, [0, 0, 0.0, b['segment']])
    a[0] += 1; a[1] += b['nights'] * b['rooms']; a[2] += b['total']
tot = sum(a[2] for a in agg.values())
rows = [[E(k), E(a[3]), CH.get(k, 'Direct'), a[0], a[1], money(a[2]), money(a[2] / a[1] / 1.12 if a[1] else 0), f'{a[2] / tot * 100:.1f} %'] for k, a in sorted(agg.items(), key=lambda x: -x[1][2])]
set_report('R08', 'Bookings by source, segment and channel', ['Source', 'Segment', 'Channel', 'Bookings', 'Room nights', 'Revenue', 'ARR', 'Share'], rows,
           [(sum(a[0] for a in agg.values()), 'bookings'), (sum(a[1] for a in agg.values()), 'room nights'), (money(tot), 'revenue')], right=(3, 4, 5, 6, 7))

# ---------- R09 company / agent ----------
acc = [('Periyar Infotech Solutions', 'Corporate', 11, 39, 350242.61), ('TechPark Kochi Systems', 'Corporate', 6, 17, 182243.70), ('Coir Craft Industries', 'Corporate', 4, 12, 96225.57),
       ('Southern Skies Travel', 'Travel agent', 5, 11, 105126.56), ('Heritage Routes Travel', 'Travel agent', 3, 9, 67753.45), ('Willingdon Logistics LLP', 'Corporate', 3, 8, 61480.00),
       ('Kerala Trails Travel Co', 'Travel agent', 3, 8, 70210.00), ('Cochin Marine Services Ltd', 'Corporate', 2, 6, 48120.00), ('Malabar Spice Exports Pvt Ltd', 'Corporate', 2, 5, 41275.00),
       ('Global Pathways DMC', 'Travel agent', 1, 4, 37112.00)]
rows = [[E(a), t, n, rn, money(rv), money(rv / rn / 1.12)] for a, t, n, rn, rv in acc]
set_report('R09', 'Company / agent production', ['Account', 'Type', 'Bookings', 'Room nights', 'Revenue', 'Average rate'], rows,
           [(len(acc), 'accounts'), (sum(x[3] for x in acc), 'room nights'), (money(sum(x[4] for x in acc) / sum(x[3] for x in acc) / 1.12), 'average rate')], right=(2, 3, 4, 5),
           note='Average rate = room revenue before GST ÷ room nights.')

# ---------- R12 tentative ----------
ten = [b for b in B if b['status'] == 'Tentative'] or B[:6]
rel = ['22 Oct', '22 Oct', '22 Oct', '1 Nov', '3 Nov', '5 Nov', '8 Nov', '10 Nov']
rows = [[b['id'], guest_cell(b), d(b['arr']), d(b['dep']), b['nights'], b['rtlabel'], E(b['source']), rel[i % len(rel)], money(b['total'])] for i, b in enumerate(ten)]
set_report('R12', 'Tentative / auto release', ['Booking', 'Guest', 'Check-in', 'Check-out', 'Nights', 'Room type', 'Source', 'Auto release', 'Value'], rows,
           [(len(ten), 'tentative bookings'), (sum(b['rooms'] for b in ten), 'rooms held'), (money(sum(b['total'] for b in ten)), 'value at risk')], right=(4, 8))

# ---------- R14 payments ----------
paid = [b for b in B if b['balance'] < b['total'] and b['status'] != 'Cancelled'][:12]
modes = ['Credit / debit card', 'OTA prepaid / virtual card', 'Corporate prepaid', 'UPI', 'Bank transfer', 'Cash']
rows = []
for i, b in enumerate(paid):
    amt = b['total'] - b['balance']
    rows.append([f'RC-26-27-{124 - i:05d}', b['id'], guest_cell(b), d(b['arr']), d(b['dep']), modes[i % 6], money(amt)])
set_report('R14', 'Payment receipts register', ['Receipt', 'Booking', 'Guest', 'Check-in', 'Check-out', 'Mode', 'Amount'], rows,
           [(len(rows), 'receipts'), (money(sum(b['total'] - b['balance'] for b in paid)), 'collected'), ('22 Oct', 'business date')], right=(6,))

# ---------- R15 refunds ----------
can = [b for b in B if b['status'] == 'Cancelled'][:5]
st = ['Pending approval', 'Paid', 'Paid', 'Approved', 'Paid']
amts = [9226.51, 4120.00, 10383.00, 6250.00, 2890.00]
rows = [[f'RF-{i + 1:04d}', b['id'], guest_cell(b), d(b['arr']), d(b['dep']), 'Booking cancelled', money(amts[i]), st[i]] for i, b in enumerate(can)]
set_report('R15', 'Refund report', ['Refund', 'Booking', 'Guest', 'Check-in', 'Check-out', 'Reason', 'Amount', 'Status'], rows,
           [(len(rows), 'refunds'), (money(sum(amts[:len(rows)])), 'refunded or due'), ('22 Oct', 'business date')], right=(6,))

# ---------- R17 waitlist ----------
wl = [('Rekha Prem', '+91 98470 11021', dt.date(2026, 11, 3), dt.date(2026, 11, 6), 'DLXS', 1), ('Daniel Hughes', '+44 7700 900412', dt.date(2026, 11, 3), dt.date(2026, 11, 5), 'DLXS', 1),
      ('Arvind Shaan', '+91 99460 22810', dt.date(2026, 11, 4), dt.date(2026, 11, 6), 'DLXS', 1), ('Meenakshi Ishaan', '+91 94470 33102', dt.date(2026, 11, 3), dt.date(2026, 11, 6), 'PRMS', 1),
      ('Farah Siddiqui', '+91 98950 44012', dt.date(2026, 11, 5), dt.date(2026, 11, 7), 'PRMS', 1), ('Sanjay Iyer', '+91 97450 55120', dt.date(2026, 11, 6), dt.date(2026, 11, 8), 'DLXS', 2)]
rows = [[E(n), m, d(a), d(b), (b - a).days, rt, r, 'Waiting'] for n, m, a, b, rt, r in wl]
set_report('R17', 'Waitlist report', ['Guest', 'Mobile', 'Check-in', 'Check-out', 'Nights', 'Room type', 'Rooms', 'Status'], rows,
           [(len(wl), 'on the waitlist'), (sum(x[5] for x in wl), 'rooms wanted'), ('22 Oct', 'business date')], right=(4, 6))

# ---------- R18 groups ----------
grp = [('GRP-0001 · Vijay–Nathan wedding', dt.date(2026, 11, 20), dt.date(2026, 11, 23), '8 Nov', 22, 66, 12, 66 * 8450, 12 * 8450),
       ('GRP-0002 · Backwater Analytics annual conference', dt.date(2026, 12, 3), dt.date(2026, 12, 5), '21 Nov', 35, 70, 18, 70 * 7900, 18 * 7900),
       ('GRP-0003 · Cochin Marine Services – surveyors\' visit', dt.date(2026, 10, 22), dt.date(2026, 10, 24), '15 Oct', 4, 8, 3, 8 * 7200, 3 * 7200)]
rows = [[E(g), d(a), d(b), c, r, bl, p, money(tv), money(pv)] for g, a, b, c, r, bl, p, tv, pv in grp]
set_report('R18', 'Group block and pickup', ['Group', 'Check-in', 'Check-out', 'Cut-off', 'Rooms', 'Blocked (room nights)', 'Picked up', 'Total booking value', 'Total amount picked up'], rows,
           [(len(grp), 'groups'), (sum(x[5] for x in grp), 'room nights blocked'), (money(sum(x[7] for x in grp)), 'total booking value')], right=(4, 5, 6, 7, 8))

# ---------- R22 channels ----------
chs = {}
for b in B:
    c = b['source'] if CH.get(b['source']) in ('OTA', 'Aviv app / website') else None
    if not c:
        continue
    a = chs.setdefault(c, [0, 0, 0.0, 0])
    if b['status'] == 'Cancelled':
        a[3] += 1; continue
    a[0] += 1; a[1] += b['nights'] * b['rooms']; a[2] += b['total']
msg = {'Aviv mobile app': (41, 0, 0), 'Booking.com': (21, 1, 0), 'MakeMyTrip / Goibibo': (19, 0, 1), 'Agoda': (16, 1, 0), 'Expedia': (8, 0, 0), 'Trip.com': (5, 0, 0), 'Aviv website': (2, 0, 0), 'EaseMyTrip': (1, 0, 0)}
rows = [[E(k), a[0], a[1], money(a[2]), money(a[2] / a[1] / 1.12 if a[1] else 0), a[3], *msg.get(k, (a[0], 0, 0))] for k, a in sorted(chs.items(), key=lambda x: -x[1][2])]
set_report('R22', 'Channel booking report', ['Channel', 'Bookings', 'Room nights produced', 'Total amount', 'ARR', 'Cancellations', 'Messages', 'Failed', 'Queued'], rows,
           [(len(chs), 'channels'), (sum(a[1] for a in chs.values()), 'room nights produced'), (money(sum(a[2] for a in chs.values())), 'total amount')], right=(1, 2, 3, 4, 5, 6, 7, 8))

# ---------- R20 VIP & special requests removed (card, sheet, preview, option) ----------
if 'id="sheet-RS-R20"' in s:
    i = s.find('<div class="modal modal--lg rep-fsheet" id="sheet-RS-R20"')
    if i < 0:
        i = s.rfind('<div class="modal modal', 0, s.find('id="sheet-RS-R20"'))
    j = s.find('id="sheet-RS-R22"')
    j = s.rfind('<div class="modal modal', 0, j)
    s = s[:i] + s[j:]
# report cards (rep-row articles), schedule option
s, n = re.subn(r'(?s)\s*<article class="rep-row" data-code="RS-R20-tile">.*?</article>', '', s)
s = re.sub(r'\s*<option value="VIP &amp; special requests">RS-R20</option>', '', s)

# ---------- filters printed on every report ----------
def filters_of(sheet_html):
    out = []
    for m in re.finditer(r'(?s)<label class="field__label" for="([^"]+)">(.*?)</label>(.*?)(?=<div class="field[" ]|<div class="modal__foot|$)', sheet_html):
        lab = re.sub('<[^>]+>', '', m.group(2)).strip(); rest = m.group(3)
        v = re.search(r'value="([^"]*)"', rest)
        o = re.search(r'<option[^>]*selected[^>]*>(.*?)</option>', rest) or re.search(r'<option[^>]*>(.*?)</option>', rest)
        if '<select' in rest[:200] and o:
            val = re.sub('<[^>]+>', '', o.group(1))
        elif v:
            val = v.group(1)
            if re.match(r'\d{4}-\d{2}-\d{2}$', val):
                y, mo, dd = val.split('-'); val = f'{dd}-{mo}-{y}'
        else:
            continue
        out.append(f'<span><b>{E(lab)}</b> {E(html.unescape(val))}</span>')
    return out


for m in list(re.finditer(r'id="sheet-RS-(R\d+)"', s)):
    pass
codes = re.findall(r'id="sheet-RS-(R\d+)"', s)
for c in codes:
    i = s.find(f'id="sheet-RS-{c}"'); j = s.find('<div class="modal__foot', i)
    fl = filters_of(s[i:j])
    if not fl:
        continue
    pi, pj = pv_span(c)
    seg = s[pi:pj]
    seg = re.sub(r'<p class="rep-filt">.*?</p>', '', seg)
    seg = seg.replace('</header>', '</header><p class="rep-filt"><span class="rep-filt__h">Filters</span>' + ''.join(fl) + '</p>', 1)
    s = s[:pi] + seg + s[pj:]

if n:  # only on the run that removed R20 (DSR card added afterwards brings "All" back to 26)
    s = s.replace('<label for="rp-1">All reports<span class="stabs__n">26</span>', '<label for="rp-1">All reports<span class="stabs__n">25</span>')
    s = s.replace('<label for="rp-2">Operations<span class="stabs__n">8</span>', '<label for="rp-2">Operations<span class="stabs__n">7</span>')
open(P, 'w', encoding='utf8', newline='').write(s)
print('ok', len(codes), 'reports; R20 cards removed', n)

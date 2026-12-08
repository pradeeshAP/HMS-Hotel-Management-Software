"""RS-26 Expected Arrivals – items 199 / 202 (no room allocation here: no Allocated filter, tile or Room allocation
button – only Front Office allocates), 200 (Print GRCs prints every GRC of the chosen arrival date), 203 / 204 / 205
(Print and Export leave out Balance, Status, Special requests and Room no., landscape, Export only PDF and Excel).
FD-O01 gets a pre-filled GRC for every arrival of RS-26 and one anchor per arrival date (#day-YYYY-MM-DD). Idempotent."""
import sys, os, re, html
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import R, rd, wr
import bk

P = 'reservation/rs-26-expected-arrivals/index.html'
G = 'front-desk/fd-o01-registration-card/index.html'
GC = 'front-desk/fd-o01-registration-card/fd-o01-registration-card.css'
s = rd(P)
g = rd(G)
gc = rd(GC)

# ---------- rows of RS-26 ----------
rows = []
for m in re.finditer(r'<tr class="[^"]*\bea-(\d+)\b[^"]*"[^>]*>(.*?)</tr>', s, re.S):
    cells = {k: v for k, v in re.findall(r'data-label="([^"]+)"[^>]*>(.*?)</td>', m.group(2), re.S)}
    txt = lambda k: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', cells.get(k, '')))).strip()
    fk = re.search(r'FK\d+', cells['Booking no.']).group(0)
    gp = re.search(r'gp-\d+\.html', cells['Guest name'])
    rows.append(dict(day=int(m.group(1)), fk=fk, gp=gp.group(0) if gp else None, guest=txt('Guest name'), rt=txt('Room type'), rooms=txt('Rooms'),
                     roomno=txt('Room no.'), ad=txt('Adults'), yo=txt('Youth'), ch=txt('Child'), arr=txt('Arrival'), eta=txt('ETA'),
                     dep=txt('Departure'), meal=txt('Meal'), tariff=txt('Tariff / night')))
days = sorted({r['day'] for r in rows})

# ---------- FD-O01: a GRC for every arrival ----------
have = set(re.findall(r'<div class="variant v-(FK\d+)', g))
tpl_i = g.find('<div class="variant v-FK10006">')
tpl = g[tpl_i:g.find('<div class="variant', tpl_i + 10)]
grcno = max(int(x) for x in re.findall(r'GRC-2026-(\d{6})', g))
added = []
for r in rows:
    if r['fk'] in have:
        continue
    prof = rd('reservation/rs-18-guest-profile/' + r['gp']) if r['gp'] else ''
    pv = lambda lab: (re.search(r'<dt>%s</dt>\s*<dd>(?:<a[^>]*>)?([^<]*)' % lab, prof) or [None, '–'])[1].strip()
    mob, mail, addr, nat = pv('Mobile'), pv('Email'), pv('Address'), pv('Nationality')
    nat = 'Indian' if nat in ('India', '–') else nat
    grcno += 1
    v = tpl.replace('FK10006', r['fk'])
    rate = bk.num(r['tariff'])
    incl = rate * (1.05 if rate <= 7500 else 1.18)
    mon = bk.MON[r['dep'].split()[1]]
    d1 = r['arr'].split()[1]
    pax = f"{r['ad']} A" + (f" + {int(r['yo']) + int(r['ch'])} C" if (r['yo'], r['ch']) != ('0', '0') else '')
    rn = r['roomno'] if re.match(r'^\d', r['roomno']) else 'Allocated on arrival'
    rep = {'No. GRC-2026-000492': 'No. GRC-2026-%06d' % grcno, 'Mr Ravi Kabir': r['guest'], '<td>Indian</td>': f'<td>{nat}</td>',
           '38, Park Avenue, Kochi 682001, Kerala': addr, '+91 6087734078': mob, 'ravi.kabir289@example.com': mail,
           'Driving licence KL-13-2014-8237522': 'Seen and copied at check-in',
           '22-10-2026 09:15': f"{int(d1):02d}-10-2026 {r['eta'] or '15:00'}", '26 Oct 2026 12:00': f"{r['dep']} {2026 if mon >= 9 else 2027} 12:00",
           '<td>1 × PDLX</td>': f"<td>{r['rooms']} × {r['rt']}</td>", '<td>505</td>': f'<td>{rn}</td>', '<td>1 A</td>': f'<td>{pax}</td>',
           '<td>CP</td>': f"<td>{r['meal']}</td>", '₹9,202.82 per night': bk.money(int(incl)) + '.%02d per night' % round((incl % 1) * 100)}
    for a, b in rep.items():
        assert a in v, a
        v = v.replace(a, b)
    added.append((r['fk'], v))
if added:
    pos = g.find('<div class="variant', g.find('<div class="variants">'))
    pos = g.find('<div class="variant', pos + 10)  # after the default variant
    g = g[:pos] + ''.join(v for _, v in added) + g[pos:]
    anc = ''.join(f'<span class="va" id="{fk}"></span>' for fk, _ in added)
    g = g.replace('<span class="va" id="selected"></span>', '<span class="va" id="selected"></span>' + anc, 1)
    for fk, _ in added:
        gc = gc.replace('/* record variants */\n', '/* record variants */\n#%s:target ~ .v-%s {\n  display: block;\n}\n\n' % (fk, fk), 1)
print('GRCs added', [fk for fk, _ in added])

# one anchor and one bulk view per arrival date
DAY = lambda d: '2026-10-%02d' % d
if 'id="day-' not in g:
    g = g.replace('<span class="va" id="selected"></span>', '<span class="va" id="selected"></span>' +
                  ''.join(f'<span class="va" id="day-{DAY(d)}"></span>' for d in days), 1)
    rules = '\n/* 2026-12-03 (client 200): every GRC of one arrival date – opened from RS-26 Print GRCs */\n'
    for d in days:
        fks = [r['fk'] for r in rows if r['day'] == d]
        sel = ', '.join(f'.variants:has(#day-{DAY(d)}:target) > .v-{fk}' for fk in fks)
        rules += f'{sel} {{ display: block; margin-bottom: 24px; }}\n'
        rules += f'.variants:has(#day-{DAY(d)}:target) > .grc-bulk {{ display: flex; }}\n'
    rules += '.variants:has([id^="day-"]:target) > .variant > .paper-bar { display: none; }\n'
    rules += '@media print { .variants:has([id^="day-"]:target) > .variant + .variant { break-before: page; } }\n'
    gc += rules
wr(G, g)
wr(GC, gc)

# ---------- RS-26 ----------
GRC_A = ('<td class="dt__td" data-label="GRC" data-a><a class="btn btn--xs" href="/front-desk/fd-o01-registration-card/#%s" data-leads-to="FD-O01" title="Print the registration card">'
         '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#printer"/></svg>Print GRC</a></td></tr>')
def grc_cell(m):  # every row opens its own pre-filled card
    row = m.group(0)
    fk = re.search(r'FK\d+', row).group(0)
    if 'registration-card/#%s"' % fk in row:
        return row
    row = re.sub(r'<td class="dt__td"(?: data-label="GRC")? data-[ae]>(?:<a class="btn btn--xs" href="/front-desk/fd-o01-registration-card/".*?</a>)?</td></tr>$', GRC_A % fk, row, flags=re.S)
    return row
s = re.sub(r'<tr class="[^"]*\bea-\d+\b[^"]*"[^>]*>.*?</tr>', grc_cell, s, flags=re.S)
# 200 – Print GRCs: choose the arrival date, every card of that date opens
if 'RS-26-grcday' not in s:
    s = re.sub(r'<button data-doc="print" class="btn ph-ic" type="submit" form="ea-grc" data-leads-to="FD-O01" title="Print the GRCs of the guests ticked in the list">(<svg.*?</svg>)Print GRCs</button>',
               r'<a class="btn ph-ic" href="#RS-26-grcday" data-opens="RS-26-grcday" title="Print every GRC of one arrival date">\1Print GRCs</a>', s, count=1, flags=re.S)
    DOW = {22: 'Thu', 23: 'Fri', 24: 'Sat', 25: 'Sun'}
    opts = ''.join(f'<a class="ea-grcday" href="/front-desk/fd-o01-registration-card/#day-{DAY(d)}" data-leads-to="FD-O01"><b>{DOW.get(d, "")} {d} Oct</b>'
                   f'<span>{sum(1 for r in rows if r["day"] == d)} GRCs</span></a>' for d in days)
    modal = ('<div class="modal modal--sm" id="RS-26-grcday" data-code="RS-26-grc" role="dialog" aria-modal="true" aria-labelledby="RS-26-grcday-t">'
             '<a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a><div class="modal__box"><div class="modal__head"><div>'
             '<h2 class="modal__title" id="RS-26-grcday-t">Print GRCs</h2><p class="modal__desc">Every registration card of the arrival date opens, one A4 page each, ready to print.</p></div>'
             '<a class="modal__close" href="#" aria-label="Close"><svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg></a></div>'
             f'<div class="modal__body"><div class="ea-grcdays">{opts}</div>'
             '<p class="field__hint">To print only some guests, tick them in the list and use Print GRC on each row.</p></div>'
             '<div class="modal__foot"><a class="btn" href="#">Close</a></div></div></div>')
    i = s.find('</main>')
    s = s[:i] + modal + s[i:]
# 199 / 202 – no room allocation from Reservations
s = re.sub(r'<a class="btn btn--primary" href="/front-desk/fd-40-room-allocation/" data-leads-to="FD-40">.*?</a>', '', s, count=1, flags=re.S)
s = re.sub(r'<label class="hf-f">\s*<span>Room allocation</span>.*?</label>', '', s, count=1, flags=re.S)
# 203 / 204 / 205 – the printed and exported list
s = s.replace('<a data-doc="print" class="btn ph-ic" href="#RS-26-print">',
              '<a data-doc="print" class="btn ph-ic" href="#RS-26-print" data-doc-landscape data-doc-skip="Balance|Status|Special requests|Room no.|GRC" data-doc-formats="pdf excel print">', 1)
s = s.replace('<a data-doc="export" class="btn ph-ic" href="#RS-26-export">',
              '<a data-doc="export" class="btn ph-ic" href="#RS-26-export" data-doc-landscape data-doc-skip="Balance|Status|Special requests|Room no.|GRC" data-doc-formats="pdf excel">', 1)
wr(P, s)
c = 'reservation/rs-26-expected-arrivals/rs-26-expected-arrivals.css'
t = rd(c)
if '.ea-grcdays' not in t:
    t += ('\n/* 2026-12-03 (client 200): Print GRCs – one tile per arrival date */\n'
          '.ea-grcdays { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }\n'
          '.ea-grcday { display: flex; flex-direction: column; gap: 2px; padding: 10px 12px; border-radius: 12px; border: 1px solid var(--line); background: var(--surface); color: var(--ink); text-decoration: none; }\n'
          '.ea-grcday:hover { border-color: var(--em-600); box-shadow: 0 0 0 3px rgb(var(--gold-rgb, 200 169 106) / .25); }\n'
          '.ea-grcday span { color: var(--ink-3); font-size: 12px; }\n')
    wr(c, t)

# 199 – the Room no. column only shows what Front Office allocated; no allocation filter or tile here
s = re.sub(r'<label class="hf-f"><span class="hf-f__l">(?:(?!</label>).)*?Room allocation</span><select class="hf-f__c" name="ea-al">.*?</label>', '', s, count=1, flags=re.S)
s = re.sub(r'<label class="field"><span class="field__label">Room allocation</span><select[^>]*><option>All arrivals</option>.*?</label>', '', s, count=1, flags=re.S)
if 'Rooms allocated' in s:
    ng = len(re.findall(r'<tr class="[^"]*\bea-\d+\b[^"]*\bst-guaranteed\b', s))
    s = re.sub(r'(<use href="/assets/icons/sprite.svg#)door-open("/></svg></span><span class="st-tile__l">)Rooms allocated(</span><span class="st-tile__v"><b class="st-tile__n">)7 of 21',
               r'\g<1>shield\g<2>Guaranteed\g<3>%d of %d' % (ng, len(rows)), s, count=1)
s = s.replace('data-label="Room no." data-w2><span class="field__hint">Not allocated</span>', 'data-label="Room no." data-w2><span class="field__hint">On arrival · Front Office</span>')
wr(P, s)
t = rd(c)
t = re.sub(r'main:has\(select\[name="ea-al"\][^\n]*\n', '', t)
wr(c, t)
s = s.replace('<dt>Leads to</dt><dd><a href="/front-desk/fd-40-room-allocation/">FD-40</a>, ', '<dt>Leads to</dt><dd>', 1)
s = s.replace('<div class="modal__foot"><a class="btn" href="#">Close</a></div></div></div>' if 'ea-grc-sel' not in s else '\0',
              '<div class="modal__foot"><a class="btn" href="#">Close</a><button class="btn btn--primary ea-grc-sel" type="submit" form="ea-grc" data-leads-to="FD-O01">Print ticked guests</button></div></div></div>', 1)
s = s.replace('To print only some guests, tick them in the list and use Print GRC on each row.', 'To print only some guests, tick them in the list and choose Print ticked guests.')
wr(P, s)

# the bulk bar of FD-O01 serves both ways in (ticked guests from FD-02 / RS-26, or one arrival date from RS-26)
g = rd(G)
g = g.replace('<a class="btn pb-back" href="/front-desk/fd-02-arrivals/">← Back to Today\'s Arrivals</a><span class="fd-muted">Registration cards of the ticked guests – one A4 page each</span>',
              '<a class="btn pb-back" href="/front-desk/fd-02-arrivals/">← Back to Today\'s Arrivals</a><a class="btn pb-back grc-rs26" href="/reservation/rs-26-expected-arrivals/">← Back to Expected Arrivals</a>'
              '<span class="fd-muted grc-sel">Registration cards of the ticked guests – one A4 page each</span><span class="fd-muted grc-day">Every registration card of the arrival date – one A4 page each</span>', 1)
wr(G, g)
gc = rd(GC)
if '.grc-day' not in gc:
    gc += ('.grc-bulk .grc-day, .grc-bulk .grc-rs26 { display: none; }\n'
           '.variants:has([id^="day-"]:target) .grc-bulk .grc-day, .variants:has([id^="day-"]:target) .grc-bulk .grc-rs26 { display: inline-flex; }\n'
           '.variants:has([id^="day-"]:target) .grc-bulk .grc-sel, .variants:has([id^="day-"]:target) .grc-bulk .pb-back:not(.grc-rs26) { display: none; }\n')
    wr(GC, gc)

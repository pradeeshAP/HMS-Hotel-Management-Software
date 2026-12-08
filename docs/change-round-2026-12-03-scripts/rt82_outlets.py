"""Item 82 – RT-02 becomes "Outlets": outlet cards (the outlet dashboard) with a Tables pop-up per outlet.
Statuses Free -> Occupied -> Dirty (+ Reserved, Blocked); Add table; full outlet names; Corporate guest type.
Re-running rebuilds the content between the page header and the first pop-up from the saved tiles in the pop-ups."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
from ui import svg, field, modal, ensure_flow_done

P = 'restaurant-pos/rt-02-table-layout/index.html'
C = 'restaurant-pos/rt-02-table-layout/rt-02-table-layout.css'
s = rd(P)
NL = '\r\n' if '\r\n' in s else '\n'

# ---- 1. the TRV tiles (kept from the first run in a store comment) -------------------------------------
if '<!--TRV-TILES' in s:
    m = re.search(r'<!--TRV-TILES\n(.*?)\nTRV-TILES-->', s, re.S)
    store = m.group(1)
else:
    secs = {}
    for k in ('indoor', 'outdoor', 'private'):
        m = re.search(r'<section class="lf-panel" id="sec-%s"><div class="tt-g">(.*?)</div></section>' % k, s, re.S)
        secs[k] = m.group(1)
    store = '\n'.join('%s=%s' % (k, v) for k, v in secs.items())
secs = dict(l.split('=', 1) for l in store.split('\n'))


TB = {}
CHECK = {'t4': '4609', 't6': '4611', 't9': '4607', 't11': '4608', 't14': '4610'}


def relabel(h):
    def one(m):
        t = m.group(0)
        st = re.search(r'tst--(\w+)', t).group(1)
        if st in ('seated', 'ordered', 'served', 'billed'):
            word = {'seated': 'seated', 'ordered': 'ordered', 'served': 'food served', 'billed': 'bill printed'}[st]
            t = t.replace('tst--' + st, 'tst--occ', 1)
            t = re.sub(r'<span class="ttile__s">.*?</span>', '<span class="ttile__s">%sOccupied</span>' % svg('users', 12), t, count=1, flags=re.S)
            t = re.sub(r'(<small>\d+ covers · [^<]*)</small>', r'\1 · ' + word + '</small>', t, count=1)
            code = re.search(r'id="tt-(\w+)"', t).group(1)
            det = re.search(r'<small>(\d+ covers · [^<]*?)(?: · [a-z ]+)?</small>', t)
            TB[code] = (re.search(r'href="([^"]*)"', t).group(1), det.group(1) if det else '', word)
            t = re.sub(r'href="[^"]*"', 'href="#tb-%s"' % code, t, count=1)
            t = t.replace('data-leads-to="RT-03"', 'data-leads-to="RT-P03"')
        elif st == 'paid':
            t = t.replace('tst--paid', 'tst--dirty', 1)
            t = re.sub(r'<span class="ttile__s">.*?</span>', '<span class="ttile__s">%sDirty – to clear</span>' % svg('broom', 12), t, count=1, flags=re.S)
        return t
    h = re.sub(r'<a class="ttile [^>]*>.*?</a>', one, h, flags=re.S)
    return h.replace('href="#main"', 'href="#ol-trv"')


def tile(code, st, seats, extra='', href=None, rnd=False):
    lab = {'free': ('check-circle', 'Free'), 'occ': ('users', 'Occupied'), 'dirty': ('broom', 'Dirty – to clear')}[st]
    return ('<a class="ttile tst--%s%s" id="tt-%s" href="%s" data-leads-to="RT-P01"><b>%s</b><span class="ttile__s">%s%s</span><small>%d seat%s</small>%s</a>'
            % (st, ' ttile--round' if rnd else '', code.lower(), href, code, svg(lab[0], 12), lab[1], seats, 's' if seats != 1 else '', extra))


def secblock(title, sub, tiles):
    return '<h3 class="ol-sec">%s <small>%s</small></h3><div class="tt-g">%s</div>' % (title, sub, tiles)


trv = (secblock('Indoor', '16 tables · 60 seats', relabel(secs['indoor'])) +
       secblock('Outdoor – verandah', '6 tables · 24 seats', relabel(secs['outdoor'])) +
       secblock('Private dining', '1 table · 12 seats', relabel(secs['private'])))
sfg = secblock('Outdoor – pool side', '10 tables · 44 seats',
               ''.join(tile('G%d' % i, 'free', 6 if i > 8 else 4, href='#p01-sfg') for i in range(1, 11)))
bar = (secblock('Bar counter', '8 stools', ''.join(tile('B%d' % i, 'free', 1, href='#p01-bar') for i in range(1, 9))) +
       secblock('Lounge', '6 tables · 24 seats', ''.join(tile('L%d' % i, 'free', 4, href='#p01-bar') for i in range(1, 7))))

LEG = ('<div class="ol-flow" aria-label="Table status flow"><span class="ttile tst--free lg"><span class="ttile__s">%s Free</span></span>'
       '<span class="ol-arr">%s</span><span class="ttile tst--occ lg"><span class="ttile__s">%s Occupied</span></span>'
       '<span class="ol-arr">%s</span><span class="ttile tst--dirty lg"><span class="ttile__s">%s Dirty</span></span>'
       '<span class="ol-arr">%s</span><span class="ttile tst--free lg"><span class="ttile__s">%s Free</span></span>'
       '<span class="ol-sep"></span><span class="ttile tst--reserved lg"><span class="ttile__s">%s Reserved</span></span>'
       '<span class="ttile tst--blocked lg"><span class="ttile__s">%s Blocked</span></span></div>'
       % (svg('check-circle', 12), svg('arrow-right', 12), svg('users', 12), svg('arrow-right', 12), svg('broom', 12), svg('arrow-right', 12),
          svg('check-circle', 12), svg('calendar', 12), svg('pause', 12)))

SECTIONS = {'TRV': ['Indoor', 'Outdoor – verandah', 'Private dining'], 'SFG': ['Outdoor – pool side'], 'BAR': ['Bar counter', 'Lounge']}


def addtable(oc, outlet):
    f = ''.join([
        field('Section', 'ol-%s-sec' % oc, 'section', 'select', SECTIONS[oc], req=True, fw='s'),
        field('Table no.', 'ol-%s-no' % oc, 'table_no', 'text', req=True, fw='x', ph='For example T17'),
        field('Seats', 'ol-%s-seats' % oc, 'seats', 'number', req=True, fw='x', value='4'),
        field('Shape', 'ol-%s-shape' % oc, 'shape', 'select', ['Square', 'Round', 'Rectangle', 'Stool'], fw='s')])
    return ('<details class="ol-add"><summary class="btn btn--xs">%sAdd table</summary><div class="ol-add__b"><div class="s-grid2">%s</div>'
            '<div class="ol-add__a"><a class="btn btn--primary btn--xs" href="#flow-done">Save table</a>'
            '<span class="field__hint">Added to %s and listed in Sections &amp; Tables (RTS-06) – the setup owner of the layout.</span></div></div></details>' % (svg('plus', 14), f, outlet))


def tables_modal(oc, name, tiles, summary):
    body = ('<div class="ol-bar">%s%s</div>%s<p class="ln-k">%sTap a free table to open it, an occupied one to continue the order, a dirty one to clear it; reserved and blocked tables open Table Booking (RT-08).</p>'
            % (LEG, addtable(oc, name), tiles, svg('info', 14)))
    return modal('ol-' + oc.lower(), name + ' – tables', summary, body, size='modal--full', code='RT-02',
                 foot='<a class="btn" href="#main">Close</a>')


OUT = [  # code, name, state, free, occ, dirty, extra, sales, open_n, open_v, tables?
    ('TRV', 'Travancore Restaurant', 'Open – breakfast', 14, 5, 1, '2 reserved · 1 blocked', '₹4,930.00', 5, '₹6,137.00', 'Tables 24 · 96 seats'),
    ('SFG', 'Seafood Grill', 'Opens 19:00', 10, 0, 0, 'Dinner only', '₹0.00', 0, '₹0.00', 'Tables 10 · 44 seats'),
    ('BAR', 'Cochin Trade Bar', 'Opens 11:00', 14, 0, 0, 'Counter and lounge', '₹0.00', 0, '₹0.00', 'Seats 8 stools · 24 lounge'),
    ('POOL', 'Pool Café', 'Opens 10:00', 0, 0, 0, 'Counter service – no tables', '₹0.00', 0, '₹0.00', 'Counter and takeaway only'),
    ('IRD', 'In-room Dining', 'Open – 24 hours', 0, 0, 0, 'Orders by room number', '₹0.00', 4, '₹2,972.00', 'Delivered to the room'),
]


def card(o):
    oc, name, st, fr, oc_, di, note, sales, on, ov, cap = o
    tabled = oc in ('TRV', 'SFG', 'BAR')
    cnt = ('<div class="ol-cnt"><span class="ttile tst--free lg"><span class="ttile__s">%s <b>%d</b> Free</span></span>'
           '<span class="ttile tst--occ lg"><span class="ttile__s">%s <b>%d</b> Occupied</span></span>'
           '<span class="ttile tst--dirty lg"><span class="ttile__s">%s <b>%d</b> Dirty</span></span></div>'
           % (svg('check-circle', 12), fr, svg('users', 12), oc_, svg('broom', 12), di)) if tabled else \
          '<div class="ol-cnt"><span class="field__hint">%s</span></div>' % note
    acts = []
    if tabled:
        acts.append('<a class="btn btn--primary btn--xs" href="#ol-%s" data-leads-to="RT-02">%sTables</a>' % (oc.lower(), svg('layout-dashboard', 14)))
    if oc == 'IRD':
        acts.append('<a class="btn btn--primary btn--xs" href="/restaurant-pos/rt-06-room-service-orders/#new" data-leads-to="RT-06">%sNew order</a>' % svg('plus', 14))
        acts.append('<a class="btn btn--xs" href="/restaurant-pos/rt-06-room-service-orders/" data-leads-to="RT-06">%sOrders</a>' % svg('list', 14))
        acts.append('<a class="btn btn--xs" href="/restaurant-pos-setup/rts-03-menu-and-items/" data-leads-to="RTS-03">%sMenu</a>' % svg('book-open', 14))
    else:
        acts.append('<a class="btn btn--xs" href="/restaurant-pos/rt-03-order-entry/" data-leads-to="RT-03">%sNew order</a>' % svg('plus', 14))
        acts.append('<a class="btn btn--xs" href="/restaurant-pos/rt-05-bill-and-settlement/" data-leads-to="RT-05">%sBills</a>' % svg('receipt', 14))
        acts.append('<a class="btn btn--xs" href="/restaurant-pos/rt-07-takeaway-counter-order/" data-leads-to="RT-07">%sTakeaway</a>' % svg('package', 14))
    return ('<article class="lf-card ol" data-code="RT-02-%s"><div class="ol__h"><h3 class="ol__t">%s</h3><span class="ol__st">%s</span></div>%s'
            '<dl class="ol__k"><div><dt>Sales today</dt><dd class="num">%s</dd></div><div><dt>Open checks</dt><dd class="num">%d · %s</dd></div></dl>'
            '<p class="ol__cap">%s</p><div class="ol__a">%s</div></article>' % (oc.lower(), name, st, cnt, sales, on, ov, cap, ''.join(acts)))


top = ('<div class="ol-top"><p class="field__hint">%sOne card per outlet – open its tables, start an order, see its bills, takeaway and room service. '
       'Free → Occupied → Dirty is the life of a table; the layout of each outlet is set up in Sections &amp; Tables (RTS-06).</p></div>' % svg('info', 14))
cards = '<div class="ol-g">%s</div>' % ''.join(card(o) for o in OUT)
content = ('<div class="law tlw">\n            <div class="hb-mks" aria-hidden="true"><i class="pm" id="transferred"></i><i class="pm" id="clear-v2"></i></div>\n            '
           + top + '\n            ' + cards + '\n          </div>')

# ---- 2. rebuild: header + content + modals -------------------------------------------------------------
a = s.find('<div class="law tlw">')
if a < 0:
    raise SystemExit('content block missing')
# the end of the content block = the first modal after it
b = s.find('<div class="modal modal--lg" id="p01-t1"', a)
tail = s[b:]
# keep the store of the TRV tiles
store_c = '<!--TRV-TILES\n' + store + '\nTRV-TILES-->'
if '<!--TRV-TILES' in tail:
    tail = re.sub(r'<!--TRV-TILES\n.*?\nTRV-TILES-->', '', tail, flags=re.S)
s = s[:a] + content + NL + '            ' + store_c + NL + '            ' + tail

# outlet pop-ups (once)
for k in ('ol-trv', 'ol-sfg', 'ol-bar'):
    s = re.sub(r'<div class="modal modal--full" id="%s".*?<!--/%s-->' % (k, k), '', s, flags=re.S)
mods = (tables_modal('TRV', 'Travancore Restaurant', trv, 'Tables of this outlet only · 14 free · 5 occupied · 1 dirty') + '<!--/ol-trv-->' +
        tables_modal('SFG', 'Seafood Grill', sfg, 'Tables of this outlet only · 10 free · opens 19:00') + '<!--/ol-sfg-->' +
        tables_modal('BAR', 'Cochin Trade Bar', bar, 'Tables of this outlet only · 14 free · opens 11:00') + '<!--/ol-bar-->')
def tbmodal(code, v):
    href, det, word = v
    no = CHECK[code]
    bf = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'restaurant-pos', 'rt-05-bill-and-settlement', 'check-%s.html' % no)
    bill = '/restaurant-pos/rt-05-bill-and-settlement/' + ('check-%s.html' % no if os.path.exists(bf) else '')
    chk = href if href.endswith('.html') else '/restaurant-pos/rt-03-order-entry/'
    body = ('<div class="pr field--wide"><span class="pr__no">%s</span><span class="pr__t"><b>Table %s · check %s</b><small>%s · %s</small></span></div>'
            '<div class="ol-opt"><a class="ol-opt__b" href="%s" data-leads-to="RT-03">%s<b>New order</b><small>Add a new round of items and send it to the kitchen</small></a>'
            '<a class="ol-opt__b" href="%s" data-leads-to="RT-03">%s<b>View / add to order</b><small>Open check %s – items, KOTs, modifiers</small></a>'
            '<a class="ol-opt__b" href="%s" data-leads-to="RT-05">%s<b>Settlement</b><small>Print the bill and settle – cash, card, UPI or room</small></a></div>'
            '<p class="field__hint">Orders of every table are listed in Orders (open checks), RT-09.</p>'
            % (svg('layout-dashboard', 18), code.upper(), no, det, word, chk, svg('plus', 18), chk, svg('list', 18), no, bill, svg('receipt', 18)))
    return modal('tb-' + code, 'Table %s' % code.upper(), 'What do you want to do with this table?', body,
                 foot='<a class="btn" href="#ol-trv">Back to tables</a>', code='RT-P03', close='#ol-trv')


s = re.sub(r'<div class="modal" id="tb-\w+".*?</div></div></div>(?=<div class="modal|</main>)', '', s, flags=re.S)
mods += ''.join(tbmodal(c, v) for c, v in TB.items())
k = s.rfind('</main>')
s = s[:k] + mods + s[k:]

# open-table pop-ups for SFG and BAR: clone p01-t1
def clone(oc, name, meal, tables):
    mid = 'p01-' + oc.lower()
    if 'id="%s"' % mid in s2[0]:
        return ''
    m = re.search(r'<div class="modal modal--lg" id="p01-t1".*?</form></div>', s2[0], re.S)
    h = m.group(0)
    h = h.replace('p01-t1', mid).replace('-T1"', '-%s"' % oc)
    h = re.sub(r'Open table T1', 'Open table – ' + name, h)
    h = re.sub(r'<div class="pr field--wide">.*?</div></div>', '', h, count=1, flags=re.S) if False else h
    h = re.sub(r'<b>Table T1 · 4 seats</b><small>[^<]*</small>', '<b>%s</b><small>%s</small>' % (name, meal), h)
    sel = field('Table', mid + '-tbl', 'table', 'select', tables, req=True, fw='x')
    h = h.replace('<div class="field " data-fw="x"><label class="field__label" for="%s-c-%s">' % (mid, oc),
                  sel + '<div class="field " data-fw="x"><label class="field__label" for="%s-c-%s">' % (mid, oc), 1)
    h = h.replace('href="#main"', 'href="#ol-%s"' % oc.lower())
    h = h.replace('max="8"', 'max="12"').replace('1 – 8', '1 – 12')
    return h


s2 = [s]
add = clone('SFG', 'Seafood Grill', 'Dinner', ['G%d' % i for i in range(1, 11)]) + clone('BAR', 'Cochin Trade Bar', 'Bar and lounge', ['B%d' % i for i in range(1, 9)] + ['L%d' % i for i in range(1, 7)])
if add:
    k = s.rfind('</main>'); s = s[:k] + add + s[k:]

# Corporate guest type + company field in every open-table pop-up
if 'value="Corporate"' not in s:
    s = s.replace('<label class="check check--radio"><input class="check__input" type="radio" name="guest_type" value="Complimentary" required>',
                  '<label class="check check--radio"><input class="check__input" type="radio" name="guest_type" value="Corporate" required><span class="check__box"></span>Corporate</label>'
                  '<label class="check check--radio"><input class="check__input" type="radio" name="guest_type" value="Complimentary" required>')
    # place the company field in front of the booking field of each pop-up
    parts = re.split(r'(<div class="modal modal--lg" id="p01-[^"]+")', s)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        mid = re.search(r'id="([^"]+)"', parts[i]).group(1)
        body = parts[i + 1]
        body = body.replace('<div class="field lf-if lf-if--book">', (
            '<div class="field lf-if lf-if--corp" data-fw="s"><label class="field__label" for="%s-co">Company</label><div class="field__wrap">'
            '<select class="field__input field__input--select" id="%s-co" name="company"><option>Periyar Infotech Solutions</option><option>Malabar Spice Exports Pvt Ltd</option>'
            '<option>Cochin Marine Services Ltd</option><option>Willingdon Logistics LLP</option></select>%s</div>'
            '<span class="field__hint">Corporate accounts of Corporate &amp; Agents (SL-01) – billed to the company</span></div>'
            '<div class="field lf-if lf-if--book">' % (mid, mid, svg('chevron-down'))), 1)
        out += [parts[i], body]
    s = ''.join(out)

# item 84: complimentary needs who authorised it and why
if 'lf-if--comp' not in s:
    parts = re.split(r'(<div class="modal modal--lg" id="p01-[^"]+")', s)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        mid = re.search(r'id="([^"]+)"', parts[i]).group(1)
        add = ('<div class="field lf-if lf-if--comp" data-fw="s"><label class="field__label" for="%s-au">Authorised by <span class="field__req" title="Required">*</span></label>'
               '<div class="field__wrap"><select class="field__input field__input--select" id="%s-au" name="authorised_by"><option>General Manager</option><option>Food &amp; Beverage Manager</option>'
               '<option>Duty Manager</option><option>Restaurant Manager</option></select>%s</div><span class="field__hint">People allowed to give complimentary – Discounts &amp; complimentary (RTS-08)</span></div>'
               '<div class="field lf-if lf-if--comp" data-fw="l"><label class="field__label" for="%s-rs">Reason <span class="field__req" title="Required">*</span></label>'
               '<textarea class="field__input" id="%s-rs" name="comp_reason" rows="2" placeholder="Who the guest is and why the check is complimentary"></textarea>'
               '<span class="field__hint">Printed on the KOT: Complimentary / Non-chargeable – authorised by and reason. The check carries no charge.</span></div>'
               % (mid, mid, svg('chevron-down'), mid, mid))
        body = parts[i + 1].replace('<div class="field lf-if lf-if--corp"', add + '<div class="field lf-if lf-if--corp"', 1)
        out += [parts[i], body]
    s = ''.join(out)

# ---- 3. header: title, breadcrumb, actions -------------------------------------------------------------
s = s.replace('<span aria-current="page">Tables</span>', '<span aria-current="page">Outlet</span>')
s = s.replace('<h1 class="page-header__title">Table Layout</h1>', '<h1 class="page-header__title">Outlets</h1>')
s = re.sub(r'(<a class="btn" href="/restaurant-pos/rt-08-table-booking/" data-leads-to="RT-08">.*?)Reserve / block', r'\1Table booking', s, count=1, flags=re.S)
s = s.replace('<title>Table Layout', '<title>Outlets')
s = ensure_flow_done(s)
wr(P, s)

# ---- 4. css --------------------------------------------------------------------------------------------
c = rd(C)
if '.ol-g' not in c:
    c += '''
/* item 82: outlets */
.tst--occ { --hk: #2b6cb0; }
.tst--dirty { --hk: #c05621; }
.ol-top { margin-bottom: 4px; }
.ol-g { display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 14px; }
.ol { display: flex; flex-direction: column; gap: 10px; }
.ol__h { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
.ol__t { margin: 0; font-family: var(--font-display); font-size: 18px; }
.ol__st { font-size: 12px; color: var(--ink-soft, #6b7280); }
.ol-cnt { display: flex; flex-wrap: wrap; gap: 6px; min-height: 28px; align-items: center; }
.ol-cnt .ttile { min-height: 0; padding: 3px 10px; border-radius: 999px; }
.ol__k { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 0; }
.ol__k div { display: flex; flex-direction: column; }
.ol__k dt { font-size: 11px; color: var(--ink-soft, #6b7280); text-transform: uppercase; letter-spacing: .04em; }
.ol__k dd { margin: 0; font-weight: 600; }
.ol__cap { margin: 0; font-size: 12px; color: var(--ink-soft, #6b7280); }
.ol__a { display: flex; flex-wrap: wrap; gap: 6px; margin-top: auto; }
.ol-sec { margin: 14px 0 8px; font-size: 14px; }
.ol-sec small { font-weight: 400; color: var(--ink-soft, #6b7280); margin-left: 6px; }
.ol-bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; }
.ol-flow { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
.ol-arr { display: inline-flex; color: var(--ink-soft, #6b7280); }
.ol-sep { width: 1px; height: 18px; background: var(--line-strong, #ddd); margin: 0 4px; }
.ol-add { flex: 0 0 auto; }
.ol-add > summary { cursor: pointer; list-style: none; }
.ol-add > summary::-webkit-details-marker { display: none; }
.ol-add__b { margin-top: 8px; padding: 12px; border: 1px solid var(--line, #e7e3da); border-radius: 12px; background: var(--surface, #fff); min-width: min(520px, 90vw); }
.ol-add__a { display: flex; align-items: center; gap: 10px; margin-top: 8px; }
.modal:has(input[name="guest_type"][value="Corporate"]:checked) .lf-if--corp { display: flex; }
'''
    wr(C, c)
c = rd(C)
if '.ol-opt' not in c:
    wr(C, c + '''
.ol-opt { display: grid; gap: 8px; margin-top: 10px; }
.ol-opt__b { display: grid; grid-template-columns: 24px 1fr; column-gap: 12px; align-items: center; padding: 10px 14px; border: 1px solid var(--line, #e7e3da); border-radius: 12px; text-decoration: none; color: inherit; }
.ol-opt__b:hover { border-color: var(--br-400, #c8a96a); }
.ol-opt__b small { grid-column: 2; color: var(--ink-soft, #6b7280); }
''')
print('RT-02 rebuilt')
c = rd(C)
if '.lf-if--comp' not in c:
    wr(C, c + '.modal:has(input[name="guest_type"][value="Complimentary"]:checked) .lf-if--comp { display: flex; }\n')

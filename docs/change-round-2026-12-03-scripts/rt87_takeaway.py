"""Item 87 – Takeaway: delivery partners are set up in RTS-02 (Outlets) and chosen from a dropdown in RT-07;
items show the fastest-moving ones first and the full menu below."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
from ui import svg, field, modal, ensure_flow_done
import tbl

PARTNERS = [('Swiggy', 'Aggregator', '20 %', 'Weekly payout, Monday', 'TRV · SFG · IRD', 'Active'),
            ('Zomato', 'Aggregator', '20 %', 'Weekly payout, Monday', 'TRV · SFG', 'Active'),
            ('Hotel rider', 'Own delivery', '–', 'Cash with the rider, settled at day close', 'TRV', 'Active')]

# ---- setup: RTS-02 ------------------------------------------------------------------------------------
P = 'restaurant-pos-setup/rts-02-outlets/index.html'
s = rd(P)
if 'data-code="RTS-02-dp"' not in s:
    body = ''.join('<tr><td class="dt__td" data-label="Partner" data-t><strong>%s</strong></td><td class="dt__td" data-label="Type">%s</td><td class="dt__td dt__td--right num" data-label="Commission">%s</td>'
                   '<td class="dt__td" data-label="Settlement" data-w2>%s</td><td class="dt__td" data-label="Outlets">%s</td>'
                   '<td class="dt__td" data-label="Status" data-s><span class="pill pill--ready">%s</span></td><td class="dt__td" data-a><a class="btn btn--xs" href="#rts02-dp-edit">Edit</a></td></tr>' % p
                   for p in PARTNERS)
    card = ('<section class="lf-card" data-code="RTS-02-dp"><h3 class="lf-card__t">%sDelivery partners <small>offered in Takeaway (RT-07)</small>'
            '<a class="btn btn--xs btn--primary" href="#rts02-dp-add" style="margin-left:auto">%sAdd partner</a></h3>'
            '<div class="s-scroll"><table class="dt__table" data-code="RTS-02-dp-t"><caption class="sr-only">Delivery partners</caption><thead><tr><th scope="col">Partner</th><th scope="col">Type</th>'
            '<th scope="col" class="dt__th--right">Commission</th><th scope="col">Settlement</th><th scope="col">Outlets</th><th scope="col">Status</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead>'
            '<tbody>%s</tbody></table></div><p class="field__hint">Orders taken from a partner are marked with the partner in the takeaway list and in the Outlet Sales Summary; the commission is booked in the cost of sales.</p></section>'
            % (svg('package', 16), svg('plus', 14), body))
    flds = (field('Partner name', 'dp-n', 'partner', req=True, fw='s') + field('Type', 'dp-t', 'type', 'select', ['Aggregator', 'Own delivery', 'Third-party courier']) +
            field('Commission %', 'dp-c', 'commission', 'number', fw='x', value='0') + field('Settlement', 'dp-s', 'settlement', 'select', ['Weekly payout', 'Fortnightly payout', 'Cash with the rider']) +
            field('Outlets', 'dp-o', 'outlets', 'select', ['All outlets', 'Travancore Restaurant', 'Seafood Grill', 'In-room Dining'], fw='s'))
    mods = (modal('rts02-dp-add', 'Add delivery partner', 'The partner appears in the Takeaway order form of the outlets chosen.', '<div class="s-grid2">%s</div>' % flds, close='#main') +
            modal('rts02-dp-edit', 'Edit delivery partner', 'Change commission, settlement or outlets – new orders use the new values.', '<div class="s-grid2">%s</div>' % flds, close='#main'))
    k = s.find('<div class="fd-toast" id="t-added"')
    s = s[:k] + card + '\n          ' + s[k:]
    k = s.rfind('</main>')
    s = s[:k] + mods + s[k:]
    s = ensure_flow_done(s)
    wr(P, s)
    tbl.tool_run(P)

# ---- RT-07 -------------------------------------------------------------------------------------------
P = 'restaurant-pos/rt-07-takeaway-counter-order/index.html'
C = 'restaurant-pos/rt-07-takeaway-counter-order/rt-07-takeaway-counter-order.css'
s = rd(P)
if 'name="partner"' not in s:
    dp = field('Delivery partner', 'tw-dp', 'partner', 'select', [p[0] for p in PARTNERS], fw='s', cls='lf-if lf-if--dp',
               hint='Partners come from Outlets (RTS-02)')
    k = s.find('<fieldset class="field fd-fieldset field--wide "><legend class="field__label">Items')
    s = s[:k] + dp + s[k:]
    m = re.search(r'(<fieldset class="field fd-fieldset field--wide "><legend class="field__label">Items <span class="field__req" title="Required">\*</span></legend>)<div class="row fd-multi">(.*?)</div>(<span class="field__hint">.*?</span></fieldset>)', s, re.S)
    labels = re.findall(r'<label class="check">.*?</label>', m.group(2), re.S)
    FAST = {'Masala chai': 41, 'Idli and vada': 36, 'South Indian filter coffee': 33, 'Masala omelette': 27}
    fast, rest = [], []
    for l in labels:
        nm = re.sub(r'<[^>]+>', '', l).split(' – ')[0].strip()
        (fast if nm in FAST else rest).append((nm, l))
    fast.sort(key=lambda x: -FAST[x[0]])
    fh = ''.join(l.replace('</label>', ' <small class="tw-n">%d sold today</small></label>' % FAST[n]) for n, l in fast)
    new = (m.group(1) + '<span class="tw-h">Fastest-moving today</span><div class="row fd-multi">' + fh + '</div>'
           '<details class="tw-full" open><summary>Full menu <small>every item open for takeaway</small></summary><div class="row fd-multi">' + ''.join(l for n, l in rest) + '</div></details>' + m.group(3))
    s = s[:m.start()] + new + s[m.end():]
    wr(P, s)
    c = rd(C)
    wr(C, c + '''
.modal:has(input[name="type"][value="Delivery partner"]:checked) .lf-if--dp, .lf-card:has(input[name="type"][value="Delivery partner"]:checked) .lf-if--dp { display: flex; }
.tw-h { display: block; margin: 2px 0 6px; font-size: 12px; font-weight: 600; color: var(--ink-soft, #6b7280); text-transform: uppercase; letter-spacing: .04em; }
.tw-n { color: var(--ink-soft, #6b7280); margin-left: 4px; }
.tw-full { margin-top: 10px; }
.tw-full > summary { cursor: pointer; font-weight: 600; margin-bottom: 6px; }
.tw-full > summary small { font-weight: 400; color: var(--ink-soft, #6b7280); margin-left: 6px; }
''')
print('takeaway done')

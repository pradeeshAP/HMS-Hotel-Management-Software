"""F&B (client notes 131, 134, 136, 137, 139).
* FD-21 Night audit: "Open checks in all outlets" gate – the audit waits until every check of every POS (restaurant, bar, room service,
  spa …) is closed or released, or tells the outlets to stop taking orders. RT-10 says so too.
* RT-R02 Item sales: all outlets → one consolidated report with a heading per outlet.
* RTS-07: every KOT prints automatically at the restaurant (copy to keep / pin) and at the kitchen of each item.
* RT-13 KOT List (new): every KOT with its status; edit a KOT; cancel needs manager approval and a valid reason."""
import re, os
from cr import *
from shell import make, header, helpbox, table, kpis, STD_SHEETS

# FD-21
f = 'front-desk/fd-21-night-audit-console/index.html'
s = rd(f)
if 'FD-21-pos' not in s:
    rows = [('Travancore Restaurant', '4607, 4608', '2', 'Settle or transfer'), ('In-room Dining', '4611 (room 305, opened 00:05)', '1', 'Waiting – audit holds'),
            ('Cochin Trade Bar', '4609, 4610', '2', 'Settle or transfer'), ('Seafood Grill', '–', '0', 'Closed 23:40'), ('Spa', '–', '0', 'Closed 21:10')]
    tb = ''.join(f'<tr><td class="dt__td nw"><b>{a}</b></td><td class="dt__td">{b}</td><td class="dt__td num">{c}</td><td class="dt__td">{d}</td></tr>' for a, b, c, d in rows)
    card = ('<section class="card" id="fd21-pos" data-code="FD-21-pos"><div class="fd-cardhead"><h2 class="s-card-title">Open checks in all outlets</h2><span class="pill pill--cancelled">5 open · audit waits</span></div>'
            '<p class="field__hint">The night audit closes the day only when every check of every POS (restaurant, bar, room service, spa …) is closed or released. Example: audit at 01:00 and a room-service order opened at 00:05 – the audit waits for it, or tells the outlets not to take more orders.</p>'
            '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Open checks by outlet</caption><thead><tr><th scope="col">Outlet</th><th scope="col">Open checks</th><th scope="col">Count</th><th scope="col">State</th></tr></thead>'
            f'<tbody>{tb}</tbody></table></div><div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end;margin-top:10px">'
            + btn('Open checks (RT-09)', '/restaurant-pos/rt-09-open-checks/', icon='list', leads='RT-09') + btn('Tell the outlets to stop taking orders', '#fd21-stop', icon='bell')
            + btn('Wait and check again', '#fd21-pos', True, 'refresh') + '</div></section>')
    i = s.find('<section', s.find('</header>', s.find('<header class="page-header"')))
    s = s[:i] + card + s[i:]
    s = insert_before(s, '</main>', modal('fd21-stop', 'Stop taking orders', 'Every outlet with an open check gets a message on its POS and phone.',
                                          '<div class="s-grid2">' + area('fd21-stop-m', 'Message', 'Night audit at 01:00 – please close or release your open checks and take no new orders until the new business date.', 3) + '</div>',
                                          btn('Cancel', '#main') + btn('Send to the outlets', '#fd21-sent', True, 'send'), 'sm')
                      + toast('fd21-sent', 'Outlets told', 'Travancore Restaurant, In-room Dining and Cochin Trade Bar got the message.'))
    wr(f, s)
f = 'restaurant-pos/rt-10-day-close/index.html'
s = rd(f)
s = s.replace('Step 1 · Checks must be zero before closing', 'Step 1 · Checks must be zero before closing (the night audit FD-21 waits for every outlet)', 1)
wr(f, s)

# RT-R02 per outlet
f = 'restaurant-pos/rt-r02-item-sales-menu-engineering/index.html'
s = rd(f)
if 'rt-r02-outlet' not in s:
    extra = {'Seafood Grill': [('Grilled pomfret', 6, '₹7,140.00', 'Star'), ('Tiger prawns', 4, '₹6,360.00', 'Star'), ('Grilled vegetables', 3, '₹1,170.00', 'Puzzle')],
             'Cochin Trade Bar': [('Fresh lime soda', 9, '₹1,620.00', 'Star'), ('Kingfisher (pint)', 7, '₹2,450.00', 'Plowhorse'), ('Masala peanuts', 5, '₹750.00', 'Puzzle')],
             'In-room Dining': [('Club sandwich', 4, '₹1,960.00', 'Star'), ('Kerala fish curry and rice', 3, '₹1,890.00', 'Star'), ('Burger', 2, '₹1,100.00', 'Puzzle')]}
    def tab(items):
        return ('<table data-mc><thead><tr><th>Item</th><th>Qty</th><th>Revenue</th><th>Class</th></tr></thead><tbody>' +
                ''.join(f'<tr><td data-label="Item" data-t>{a}</td><td data-label="Qty">{b}</td><td data-label="Revenue">{c}</td><td data-label="Class">{d}</td></tr>' for a, b, c, d in items) + '</tbody></table>')
    s = s.replace('<h2>Items</h2><table data-mc>', '<h2 class="rt-r02-outlet">Outlet A · Travancore Restaurant</h2><table data-mc>', 1)
    more = ''.join(f'<h2 class="rt-r02-outlet">Outlet {chr(66 + i)} · {o}</h2>' + tab(it) for i, (o, it) in enumerate(extra.items()))
    more += ('<h2 class="rt-r02-outlet">All outlets – consolidated</h2><table data-mc><thead><tr><th>Outlet</th><th>Items sold</th><th>Revenue</th></tr></thead><tbody>'
             '<tr><td data-t>Travancore Restaurant</td><td>25</td><td>₹10,620.00</td></tr><tr><td data-t>Seafood Grill</td><td>13</td><td>₹14,670.00</td></tr>'
             '<tr><td data-t>Cochin Trade Bar</td><td>21</td><td>₹4,820.00</td></tr><tr><td data-t>In-room Dining</td><td>9</td><td>₹4,950.00</td></tr>'
             '<tr><td data-t><b>Total</b></td><td><b>68</b></td><td><b>₹35,060.00</b></td></tr></tbody></table>')
    s = s.replace('<p class="o3-foot">Contribution uses Cost Control recipes when linked.</p></article>',
                  more + '<p class="o3-foot">Outlet: All – one heading per outlet, then the consolidated total. Pick one outlet in the filters for that outlet only. Contribution uses Cost Control recipes when linked.</p></article>', 1)
    s = s.replace('<b>25</b>items sold</li><li><b>7</b>lines', '<b>68</b>items sold</li><li><b>4</b>outlets', 1)
    wr(f, s)

# RTS-07 auto print
f = 'restaurant-pos-setup/rts-07-printers-and-kot-routing/index.html'
s = rd(f)
if 'rts07-autoprint' not in s:
    card = ('<section class="card" id="rts07-autoprint" data-code="RTS-07-auto"><div class="fd-cardhead"><h2 class="s-card-title">KOT printing</h2></div><div class="s-grid2">'
            + sw('rts07-auto-k', 'Print every KOT automatically at the kitchen of each item (routing below)', True)
            + sw('rts07-auto-r', 'Also print a copy at the restaurant / order point – to keep or pin with the check', True)
            + sw('rts07-auto-kds', 'Show the KOT on the kitchen station display (KT-02) as well', True)
            + sel('rts07-auto-cp', 'Copies at the kitchen', ['1', '2'], '1', fw='s')
            + '</div><p class="field__hint">One order with items for different kitchens is split: e.g. a room-service order of a seafood grill and a burger prints at the Seafood Grill and at the main kitchen.</p></section>')
    s = insert_before(s, '<details class="helpbox"', card) if '<details class="helpbox"' in s else insert_before(s, '</main>', card)
    wr(f, s)

# RT-13 KOT list
KOTS = [('HOT-261022-047', '4607', 'T9 · Travancore', 'Main kitchen', 'Masala dosa ×2, filter coffee ×2', '09:12', 'Served'),
        ('HOT-261022-048', '4608', 'T4 · Travancore', 'Main kitchen', 'Appam and stew ×2', '09:20', 'Ready'),
        ('HOT-261022-049', '4611', 'Room 305 · In-room Dining', 'Seafood Grill', 'Grilled pomfret ×1', '09:24', 'Cooking'),
        ('HOT-261022-050', '4611', 'Room 305 · In-room Dining', 'Main kitchen', 'Burger ×1', '09:24', 'Cooking'),
        ('HOT-261022-051', '4609', 'B2 · Cochin Trade Bar', 'Bar', 'Fresh lime soda ×2', '09:30', 'Sent'),
        ('HOT-261022-044', '4604', 'T2 · Travancore', 'Main kitchen', 'Idli and vada ×1', '08:40', 'Cancelled – approved by Joseph K (wrong order)')]
rows = []
for k, c, w, kit, it, t, st in KOTS:
    cls = 'pill--ready' if st in ('Served', 'Ready') else 'pill--cancelled' if st.startswith('Cancelled') else 'pill--tentative'
    act = '' if st.startswith(('Cancelled', 'Served')) else f'<a class="btn btn--xs" href="#rt13-edit">Edit</a> <a class="btn btn--xs" href="#rt13-cancel">Cancel</a>'
    rows.append([f'<b>{k}</b>', c, w, kit, it, t, f'<span class="pill {cls}">{st}</span>', act + ' <a class="btn btn--xs" href="#flow-file" data-doc="print">Reprint</a>'])
pops = (modal('rt13-edit', 'Edit KOT', 'Change quantities or notes; the kitchen gets an updated KOT marked "Changed".',
              '<div class="s-grid2">' + inp('rt13-e-item', 'Item', 'Appam and stew', wide=True) + inp('rt13-e-q', 'Quantity', '3', 'number', fw='s') + inp('rt13-e-n', 'Note for the kitchen', 'Less spicy') + '</div>',
              btn('Cancel', '#main') + btn('Send changed KOT', '#flow-done', True, 'send'), 'sm')
        + modal('rt13-cancel', 'Cancel KOT', 'A cancellation needs a valid reason and the manager’s approval; the kitchen is told and the item is recorded as wastage if prepared.',
                '<div class="s-grid2">' + sel('rt13-c-r', 'Reason', ['Guest changed the order', 'Wrong item entered', 'Item not available (86)', 'Guest left', 'Other'], 'Guest changed the order', req=True)
                + inp('rt13-c-pin', 'Manager approval PIN', '', 'password', 'Restaurant manager or duty manager', req=True, fw='s') + area('rt13-c-n', 'Note', '', 2) + '</div>',
                btn('Back', '#main') + btn('Cancel the KOT', '#flow-done', True), 'sm'))
main = (header('KOT List', 'RT-13', [('Restaurant', '/restaurant-pos/rt-01-pos-home/'), ('KOT List', None)],
               btn('Open checks', '/restaurant-pos/rt-09-open-checks/', icon='list', leads='RT-09') + btn('Kitchen display', '/kitchen-display/kt-02-station-display/', icon='monitor', leads='KT-02'))
        + kpis([('6', 'KOTs today', 'all outlets', ''), ('3', 'Cooking / sent', '', 'warn'), ('2', 'Ready / served', '', 'ok'), ('1', 'Cancelled', 'with approval', '')])
        + table('RT-13-1', 'KOTs and their status', ['KOT', 'Check', 'Table / room · outlet', 'Kitchen', 'Items', 'Sent', 'Status', ''], rows) + pops)
hb = helpbox('RT-13', 'Every KOT of every outlet with its status (sent, cooking, ready, served, cancelled).', 'Edit a KOT; cancelling one needs a reason and the manager’s approval. Reprint sends it to the KOT printer again.',
             'Sidebar › Restaurant › KOT List', 'RT-09, KT-02')
d = 'restaurant-pos/rt-13-kot-list/'
os.makedirs(p(d), exist_ok=True)
wr(d + 'rt-13-kot-list.css', '/* RT-13 KOT List (2026-11-24) */\n')
make('restaurant-pos/rt-09-open-checks/index.html', d + 'index.html', 'RT-13', 'KOT List', 'KOT List', main, 'rt-13-kot-list.css', STD_SHEETS, hb)
print('fnb ok')

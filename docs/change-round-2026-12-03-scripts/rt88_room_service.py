"""Item 88 – RT-06 Room service: Settle only after delivery and the guest's signature; Menu button with the room-service menu;
New order stays its own flow (opened from the outlet card of In-room Dining)."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
from ui import svg, modal

P = 'restaurant-pos/rt-06-room-service-orders/index.html'
C = 'restaurant-pos/rt-06-room-service-orders/rt-06-room-service-orders.css'
s = rd(P)
SIGNED = {'4606': '09:38', '4602': '08:22', '4598': '23:52', '4595': '22:31'}
if 'rs-menu' not in s:
    def act(m):
        no = m.group(1); r = m.group(0)
        if no in SIGNED:
            b = ('<a class="btn btn--sm btn--primary" href="/restaurant-pos/rt-05-bill-and-settlement/" data-leads-to="RT-05" title="Delivered and signed – settle the check">Settle</a>'
                 '<span class="fd-sub">Signed %s</span>' % SIGNED[no])
        else:
            b = ('<span class="btn btn--sm is-off" aria-disabled="true" title="Settlement opens after delivery and the guest’s signature">Settle</span>'
                 '<span class="fd-sub">after delivery + signature</span>')
        if '<div class="mr-acts">' in r:
            r = r.replace('<div class="mr-acts">', '<div class="mr-acts">' + b, 1)
        else:
            r = re.sub(r'(<td class="dt__td" data-a>)', r'\1<div class="mr-acts">' + b.replace('\\', '\\\\') + '</div>', r, count=1)
        return r
    s = re.sub(r'<tr id="ird-(\d+)">.*?</tr>', act, s, flags=re.S)
    s = s.replace('<div class="page-header__actions"><a class="btn btn--primary" href="#new">',
                  '<div class="page-header__actions"><a class="btn" href="#rs-menu">' + svg('book-open') + 'Menu</a><a class="btn btn--primary" href="#new">', 1)
    rows = [('Continental breakfast', 650), ('Masala omelette', 220), ('Idli and vada', 240), ('Puttu and kadala curry', 260), ('Kerala chicken stew', 540), ('Appam (2)', 120),
            ('Paneer butter masala', 480), ('Butter naan', 110), ('Fresh lime soda', 180), ('South Indian filter coffee', 150), ('Masala chai', 130)]
    body = ('<table class="dt__table" data-nosort><caption class="sr-only">Room service menu</caption><thead><tr><th scope="col">Item</th><th scope="col" class="dt__th--right">Price</th></tr></thead><tbody>%s</tbody></table>'
            '<p class="field__hint">In-room Dining menu, price level Room service – maintained in Menu &amp; Items (RTS-03). A tray charge applies as set in the room-service rules.</p>'
            % ''.join('<tr><td class="dt__td">%s</td><td class="dt__td dt__td--right num">₹%d.00</td></tr>' % r for r in rows))
    mm = modal('rs-menu', 'Room service menu', 'What the guest can order to the room.', body, foot='<a class="btn" href="/restaurant-pos-setup/rts-03-menu-and-items/" data-leads-to="RTS-03">Open menu setup</a><a class="btn btn--primary" href="#new">New order</a>', size='modal--sm', close='#main')
    k = s.rfind('</main>')
    s = s[:k] + mm + s[k:]
    s = s.replace('<ul class="hkh__k loc-k">', '<p class="field__hint">%sAn order can be settled only after it is delivered and the guest has signed the room bill; the signed bill is then posted to the folio.</p><ul class="hkh__k loc-k">' % svg('info', 14), 1)
    wr(P, s)
    c = rd(C)
    wr(C, c + '\n.btn.is-off { opacity: .45; cursor: not-allowed; pointer-events: none; }\n')
print('RT-06 done')

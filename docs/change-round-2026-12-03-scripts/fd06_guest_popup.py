"""Item 277: Room Board (FD-06) – clicking an occupied room opens the same 'Guest and booking' pop-up as the Front Desk
room calendar (FD-41): guest, contact, booking, stay, room, guests, meal plan, source, total, balance, with Guest profile,
Open booking, Room details (the room drawer with status actions) and Close. Vacant rooms still open the room drawer.
Pop-ups are copied from FD-41; departing guests not on FD-41 get one built from the room drawer. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'front-desk/fd-06-room-board/index.html'
s = rd(P)
if 'data-code="FD-06-gb"' in s:
    print('FD-06 already done'); sys.exit()
c = rd('front-desk/fd-41-room-calendar/index.html')


def block(t, i):
    d = 0
    for q in re.finditer(r'<div\b|</div>', t[i:]):
        d += 1 if q.group(0) != '</div>' else -1
        if d == 0:
            return t[i:i + q.end()]


pops = {}
for m in re.finditer(r'<div class="modal modal--sm" id="bk-(FK\d+)-\d+"', c):
    b = re.sub(r'\n\s+', '\n', block(c, m.start()))
    pops.setdefault(m.group(1), []).append(b)

X = '<svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg>'
out = []
n_copy = n_built = 0
for m in re.finditer(r'<div class="modal modal--drawer" id="rm-(\d+)" data-code="FD-06-1"', s):
    rm = m.group(1)
    dr = block(s, m.start())
    g = re.search(r'Current guest</dt>\s*<dd>\s*<a class="fd-link" href="/front-desk/fd-07-in-house-guests/#(FK\d+)"[^>]*><strong>([^<]+)</strong></a>\s*<span class="fd-sub">([^<]*)</span>', dr)
    if not g:
        continue
    bk, name, sub = g.groups()
    cand = pops.get(bk, [])
    pick = next((b for b in cand if re.search(r'· [^<]*\b%s\b' % rm, b)), cand[0] if cand else None)
    if pick:
        b = re.sub(r'id="bk-FK\d+-\d+"', 'id="gb-%s"' % rm, pick, 1)
        b = b.replace('data-code="RS-17b"', 'data-code="FD-06-gb"', 1)
        b = re.sub(r'aria-labelledby="bk-FK\d+-\d+-t"', 'aria-labelledby="gb-%s-t"' % rm, b, 1)
        b = re.sub(r'id="bk-FK\d+-\d+-t"', 'id="gb-%s-t"' % rm, b, 1)
        b = b.replace('href="#"', 'href="#main"')
        b = b.replace('<a class="btn" href="#main">Close</a>',
                      '<a class="btn" href="#rm-%s" aria-label="Room details"><span class="ph-x">Room </span><span class="ph-c">details</span></a>\n<a class="btn" href="#main">Close</a>' % rm, 1)
        n_copy += 1
    else:
        ini = ''.join(w[0] for w in name.split()[1:3]).upper()
        status = re.search(r'<p class="modal__desc">([^<]*)</p>', dr).group(1)
        parts = [p.strip() for p in sub.split('·')]
        nights = next((p for p in parts if 'night' in p), '')
        dep = next((p for p in parts if p.startswith('departs')), '')
        bal = next((p.replace('balance ', '') for p in parts if p.startswith('balance')), '–')
        rtype = re.search(r'Room %s – (\w+)' % rm, dr).group(1)
        b = '\n'.join([
            '<div class="modal modal--sm" id="gb-%s" data-code="FD-06-gb" role="dialog" aria-modal="true" aria-labelledby="gb-%s-t">' % (rm, rm),
            '<a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1">', '</a>',
            '<div class="modal__box">', '<div class="modal__head">', '<div>',
            '<h2 class="modal__title" id="gb-%s-t">Guest and booking</h2>' % rm,
            '<p class="modal__desc">%s · %s</p>' % (name.split(' ', 1)[1], bk), '</div>',
            '<a class="modal__close" href="#main" aria-label="Close">', X, '</a>', '</div>',
            '<div class="modal__body">', '<div class="gd">', '<div class="gd__top">',
            '<span class="gd__av" aria-hidden="true">%s</span>' % ini, '<div class="gd__who">', '<b>%s</b>' % name,
            '<span class="gd__tags">', '<span class="pill pill--occupied">',
            '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#key"/></svg>Due out today</span>',
            '</span>', '</div>', '</div>',
            '<dl class="gd__grid">',
            '<div>', '<dt>Booking</dt>', '<dd>%s</dd>' % bk, '</div>',
            '<div>', '<dt>Stay</dt>', '<dd>%s · %s</dd>' % (nights, dep), '</div>',
            '<div>', '<dt>Room</dt>', '<dd>%s · %s</dd>' % (rtype, rm), '</div>',
            '<div>', '<dt>Room status</dt>', '<dd>%s</dd>' % status, '</div>',
            '<div>', '<dt>Balance due</dt>', '<dd>%s</dd>' % bal, '</div>',
            '</dl>', '</div>', '</div>',
            '<div class="modal__foot">',
            '<a class="btn" href="/front-desk/fd-07-in-house-guests/#%s" data-leads-to="FD-07" aria-label="Guest"><span class="ph-x">In-house </span><span class="ph-c">guest</span></a>' % bk,
            '<a class="btn btn--primary" href="/reservation/rs-07-reservation-details/#%s" data-leads-to="RS-07" aria-label="Open booking"><span class="ph-x">Open </span><span class="ph-c">booking</span></a>' % bk,
            '<a class="btn" href="#rm-%s" aria-label="Room details"><span class="ph-x">Room </span><span class="ph-c">details</span></a>' % rm,
            '<a class="btn" href="#main">Close</a>', '</div>', '</div>', '</div>'])
        n_built += 1
    out.append(b)
    s = re.sub(r'(<a class="rb-r[^"]*" id="t-%s" )href="#rm-%s"' % (rm, rm), r'\1href="#gb-%s"' % rm, s, 1)

anchor = s.find('<div class="modal modal--drawer" id="rm-')
s = s[:anchor] + '\n'.join(out) + '\n          ' + s[anchor:]
wr(P, s)
print('copied', n_copy, 'built', n_built)

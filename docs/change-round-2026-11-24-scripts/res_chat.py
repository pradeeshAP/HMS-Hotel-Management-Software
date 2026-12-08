"""Client notes items 25-26: reservation chat.
* RS-11: every booking confirmation carries a "Chat with us about this booking" link (one chat per reservation).
* FD-38 Guest Communication (Front Desk > Guest Relations): new "Reservation chats" inbox with the open conversation and a reply box.
* RS-18 Guest Profile: every profile gets a "Chats" tab; the saved conversations of the guest's reservations are shown there.
* FDS-18: switch "Send a chat link with every reservation confirmation"."""
import re
from cr import *

CHATS = [  # booking, guest, profile, last message, time, unread, status
    ('FK10006', 'Mr Ravi Kabir', 'GP-0289', 'Landing at 23:40 – please keep the room and arrange a pick-up.', '22 Oct 08:12', 2, 'Open'),
    ('FK10216', 'Mrs Swathi Sahil', 'GP-0232', 'Can the anniversary cake be eggless?', '21 Oct 19:05', 1, 'Open'),
    ('FK10108', 'Ms Anna Schneider', 'GP-0337', 'Thank you, vegan breakfast noted.', '21 Oct 11:30', 0, 'Answered'),
    ('FK10027', 'Dr Claire Dubois', 'GP-0256', 'Is there parking for a second car?', '20 Oct 17:48', 0, 'Answered'),
    ('FK10013', 'Mr Arjun Mehta', 'GP-0052', 'Please send the GST invoice to my company email.', '20 Oct 10:02', 0, 'Closed'),
]
CONV = [('guest', '22 Oct 08:05', 'Hi, this is Ravi (FK10006). My flight is delayed – I will land at 23:40.'),
        ('guest', '22 Oct 08:12', 'Landing at 23:40 – please keep the room and arrange a pick-up.'),
        ('staff', '22 Oct 08:20', 'Dear Mr Kabir, your room is held for a late arrival and a car will wait at COK arrivals with your name board. – Sneha Joseph, Front Desk')]


def bubbles(conv):
    return ''.join(f'<li class="rc-msg rc-msg--{w}"><span class="rc-msg__t">{t}</span><p>{x}</p></li>' for w, t, x in conv)


def fd38():
    f = 'front-desk/fd-38-guest-communication/index.html'
    s = rd(f)
    if 'id="gc-chat"' in s:
        return
    rows = ''.join(
        f'<tr><td class="dt__td nw" data-label="Booking" data-t><a class="fd-link" href="/reservation/rs-07-reservation-details/#{b}">{b}</a></td>'
        f'<td class="dt__td nw" data-label="Guest"><a class="fd-link" href="/reservation/rs-18-guest-profile/#{gp}">{g}</a></td>'
        f'<td class="dt__td" data-label="Last message" data-w>{m}</td><td class="dt__td nw num" data-label="When">{t}</td>'
        f'<td class="dt__td nw" data-label="Status" data-s><span class="pill {"pill--tentative" if st == "Open" else "pill--ready" if st == "Answered" else "pill--ooo"}">{st}{f" · {u} new" if u else ""}</span></td></tr>'
        for b, g, gp, m, t, u, st in CHATS)
    sec = ('<section class="card gc-chat" id="gc-chat" data-code="FD-38-chat"><div class="fd-cardhead"><h2 class="s-card-title">Reservation chats</h2>'
           '<span class="fd-muted">Guests chat from the link in their booking confirmation (RS-11); each chat is saved in the guest profile (RS-18)</span></div>'
           '<div class="rc-grid"><div class="s-scroll"><table class="dt__table" data-code="FD-38-chat-list" data-nosort data-mc><caption class="sr-only">Reservation chats</caption>'
           '<thead><tr><th scope="col">Booking</th><th scope="col">Guest</th><th scope="col">Last message</th><th scope="col">When</th><th scope="col">Status</th></tr></thead>'
           f'<tbody>{rows}</tbody></table></div>'
           '<div class="rc-conv"><div class="rc-conv__h"><b>FK10006 · Mr Ravi Kabir</b><span class="fd-muted">PDLX · arrives Thu 22 Oct</span></div>'
           f'<ol class="rc-list">{bubbles(CONV)}</ol>'
           '<form class="rc-reply" action="#gc-chat-sent" method="get"><label class="sr-only" for="rc-text">Reply</label>'
           '<textarea class="field__input" id="rc-text" rows="2" placeholder="Type a reply – it is sent to the guest on WhatsApp / email and saved in the profile"></textarea>'
           '<div class="rc-reply__b">' + btn('Assign to', '#gc-chat-assign') + btn('Close chat', '#gc-chat-closed') + btn('Send', '#gc-chat-sent', True, 'send') + '</div></form></div></div></section>')
    s = once(s, '<section class="card gc-req" id="gc-req"', sec + '\n<section class="card gc-req" id="gc-req"', 'gc-req')
    assign = modal('gc-chat-assign', 'Assign the chat', 'Pass the conversation to a colleague or department.',
                   '<div class="s-grid2">' + sel('rc-as-to', 'Assign to', ['Sneha Joseph (Front Desk)', 'Neha Mathew (Guest Relations)', 'Reservations desk', 'Housekeeping', 'Engineering'], 'Neha Mathew (Guest Relations)')
                   + inp('rc-as-note', 'Note', '', wide=True) + '</div>', btn('Cancel', '#gc-chat') + btn('Assign', '#gc-chat-sent', True), 'sm')
    s = insert_before(s, '</main>', assign + toast('gc-chat-sent', 'Chat updated', 'Saved in the guest profile (RS-18) and the reservation.') + toast('gc-chat-closed', 'Chat closed', 'The guest can open it again from the confirmation link.'))
    wr(f, s)
    css = '\n/* 2026-11-24 reservation chats (client notes 25-26) */\n.rc-grid { display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr); gap: 16px; align-items: start; }\n@media (max-width: 1024px) { .rc-grid { grid-template-columns: 1fr; } }\n.rc-conv { border: 1px solid var(--mist, #E7E3DA); border-radius: 12px; padding: 12px; display: grid; gap: 10px; }\n.rc-conv__h { display: flex; flex-wrap: wrap; gap: 8px; justify-content: space-between; }\n.rc-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 8px; }\n.rc-msg { max-width: 88%; padding: 8px 12px; border-radius: 12px; background: #f3f4f6; }\n.rc-msg p { margin: 2px 0 0; }\n.rc-msg__t { font-size: 12px; color: #6B7280; }\n.rc-msg--staff { justify-self: end; background: rgb(var(--gold-rgb, 200 169 106) / .16); }\n.rc-reply { display: grid; gap: 8px; }\n.rc-reply__b { display: flex; flex-wrap: wrap; gap: 8px; justify-content: flex-end; }\n'
    with open(p('css/aviv/refresh.css'), 'a', encoding='utf8') as fh:
        fh.write(css)
    print('fd38 ok')


def rs11():
    f = 'reservation/rs-11-confirmation-and-voucher/index.html'
    s = rd(f)
    if 'data-flow="rs11-chat"' in s:
        return
    def add(m):
        bk = m.group(1)
        return (m.group(0) + f'<dt>Chat with us</dt><dd data-flow="rs11-chat"><a class="fd-link" href="/front-desk/fd-38-guest-communication/#gc-chat">avivkochi.example/chat/{bk}</a> '
                '<span class="field__hint">– questions about this booking go straight to our Guest Relations team; the chat is saved with the booking</span></dd>')
    s, n = re.subn(r'<dt>Confirmation no\.</dt><dd><b>(FK\d+)</b></dd>', add, s)
    wr(f, s)
    print('rs11 chat links', n)


def rs18():
    f = 'reservation/rs-18-guest-profile/index.html'
    s = rd(f)
    if 'aria-label="Chats"' in s:
        return
    chats = {gp: (b, m, t) for b, g, gp, m, t, u, st in CHATS}
    n = 0
    out = []
    pos = 0
    for m in re.finditer(r'<input type="radio" name="gp(GP\d+)" id="gp\1-6" aria-label="Reviews & Feedback">', s):
        gid = m.group(1)
        gp = gid[:2] + '-' + gid[2:]
        # radio
        seg = s[pos:m.end()] + f'<input type="radio" name="gp{gid}" id="gp{gid}-7" aria-label="Chats">'
        out.append(seg); pos = m.end()
        n += 1
    out.append(s[pos:])
    s = ''.join(out)
    # labels
    s = re.sub(r'(<label for="gp(GP\d+)-6">Reviews & Feedback</label>)', lambda m: m.group(1) + f'<label for="gp{m.group(2)}-7">Chats</label>', s)
    # panels: after the Reviews & Feedback panel of each profile
    def panel(gid):
        gp = gid[:2] + '-' + gid[2:]
        if gp in chats:
            b, msg, t = chats[gp]
            conv = bubbles(CONV) if gp == 'GP-0289' else bubbles([('guest', t, msg)])
            body = f'<p class="field__hint">Booking {b} · chat from the confirmation link</p><ol class="rc-list">{conv}</ol>'
        else:
            body = '<div class="s-empty">No reservation chats yet. A chat starts when the guest opens the link in the booking confirmation.</div>'
        return (f'<section class="stabs__panel" data-code="RS-18-chat" aria-label="Chats">{body}'
                '<p><a class="fd-link" href="/front-desk/fd-38-guest-communication/#gc-chat" data-leads-to="FD-38">Open in Guest Relations (FD-38) →</a></p></section>')
    res = []
    pos = 0
    cnt = 0
    for m in re.finditer(r'<section class="stabs__panel"[^>]*aria-label="Reviews & Feedback">', s):
        # find matching </section>
        depth, i = 1, m.end()
        while depth:
            a = s.find('<section', i); b = s.find('</section>', i)
            if a != -1 and a < b:
                depth += 1; i = a + 8
            else:
                depth -= 1; i = b + 10
        # which profile? nearest preceding radio name
        gid = re.findall(r'name="gp(GP\d+)"', s[max(0, m.start() - 200000):m.start()])[-1]
        res.append(s[pos:i] + panel(gid)); pos = i; cnt += 1
    res.append(s[pos:])
    s = ''.join(res)
    wr(f, s)
    print('rs18 tabs', n, 'panels', cnt)


def fds18():
    f = 'front-desk-setup/fds-18-guest-communication-settings/index.html'
    try:
        s = rd(f)
    except FileNotFoundError:
        import glob, os
        c = glob.glob(os.path.join(ROOT, 'front-desk-setup', 'fds-18-*', 'index.html'))
        f = os.path.relpath(c[0], ROOT).replace(os.sep, '/'); s = rd(f)
    if 'fds18-chat' in s:
        return
    block = ('<section class="card" id="fds18-chat" data-code="FDS-18-chat"><div class="fd-cardhead"><h2 class="s-card-title">Reservation chat</h2></div><div class="s-grid2">'
             + sw('fds18-chat-on', 'Send a chat link with every reservation confirmation (RS-11)', True)
             + sel('fds18-chat-to', 'Chats arrive at', ['Front Desk – Guest Relations (FD-38)', 'Reservations desk'], 'Front Desk – Guest Relations (FD-38)')
             + inp('fds18-chat-sla', 'Answer within (minutes)', '15', 'number', fw='s')
             + sw('fds18-chat-save', 'Save every conversation in the guest profile (RS-18)', True)
             + '</div></section>')
    s = insert_before(s, '<details class="helpbox"', block) if '<details class="helpbox"' in s else insert_before(s, '</main>', block)
    wr(f, s)
    print('fds18', f)


if __name__ == '__main__':
    fd38(); rs11(); rs18(); fds18()

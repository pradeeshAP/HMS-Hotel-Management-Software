"""RPM-12 Review Invitations: Send instead of Save, guest-specific mail, checked-out guest selection,
booking-platform review links (Agoda, MakeMyTrip ...). Client notes items 14-17."""
import re
from cr import *

GUESTS = [  # checked-out guests (booking, name, room, source, email, check-out)
    ("FK10031", "Priya Raman", "214", "Agoda", "priya.raman@mail.example", "21-10-2026"),
    ("FK10027", "Arjun Mehta", "118", "MakeMyTrip", "arjun.mehta@mail.example", "21-10-2026"),
    ("FK10024", "Sara Thomas", "305", "Booking.com", "sara.thomas@mail.example", "21-10-2026"),
    ("FK10022", "Rahul Verma", "209", "Aviv website", "rahul.verma@mail.example", "20-10-2026"),
    ("FK10019", "Meera Pillai", "402", "Agoda", "meera.pillai@mail.example", "20-10-2026"),
    ("FK10015", "Kevin Joseph", "121", "MakeMyTrip", "kevin.joseph@mail.example", "19-10-2026"),
]
LINKS = [("Agoda", "https://www.agoda.com/review/aviv-kochi"), ("MakeMyTrip", "https://www.makemytrip.com/hotels/review/aviv-kochi"),
         ("Booking.com", "https://www.booking.com/reviews/aviv-kochi"), ("Goibibo", "https://www.goibibo.com/hotels/review/aviv-kochi"),
         ("Expedia / Hotels.com", "https://www.expedia.co.in/review/aviv-kochi"),
         ("Direct, walk-in, phone, website", "Google and Tripadvisor (the websites ticked in the campaign)")]
WEBS = ["Google", "Tripadvisor", "Agoda", "MakeMyTrip", "Booking.com", "Goibibo", "Expedia / Hotels.com"]


def guest_table(prefix):
    rows = ''.join(
        f'<tr><td class="dt__td"><label class="check"><input class="check__input" type="checkbox" name="{prefix}-g" value="{b}" checked>'
        f'<span class="check__box"></span><span class="sr-only">Select {n}</span></label></td><td class="dt__td nw"><b>{b}</b></td><td class="dt__td">{n}</td>'
        f'<td class="dt__td num">{r}</td><td class="dt__td nw"><span class="pill">{src}</span></td><td class="dt__td nw num">{co}</td></tr>'
        for b, n, r, src, e, co in GUESTS)
    return ('<div class="field field--wide"><span class="field__label">Checked-out guests</span><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc>'
            '<caption class="sr-only">Checked-out guests</caption><thead><tr><th scope="col"><span class="sr-only">Select</span></th><th scope="col">Booking</th>'
            '<th scope="col">Guest</th><th scope="col">Room</th><th scope="col">Booked through</th><th scope="col">Checked out</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><span class="field__hint">From Front Desk departures (FD-14). Untick a guest to leave them out.</span></div>')


def link_table():
    rows = ''.join(f'<tr><td class="dt__td nw">{a}</td><td class="dt__td">{b}</td></tr>' for a, b in LINKS)
    return ('<div class="field field--wide"><span class="field__label">Review link sent for each booking platform</span><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc>'
            '<caption class="sr-only">Review link by booking platform</caption><thead><tr><th scope="col">Booked through</th><th scope="col">Review link in the message</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><span class="field__hint">Links come from Reputation Setup, Review sources (RPS-02). '
            '<a class="fd-link" href="/reputation-manager-setup/rps-02-review-sources/">Change the links →</a></span></div>')


def guest_block(prefix):
    return (radios('Send to <span class="field__req" title="Required">*</span>', f'{prefix}-who',
                   ['All checked-out guests', 'Selected checked-out guests', 'Guests who booked through an OTA only'], 'All checked-out guests',
                   'Only guests who have checked out are invited.')
            + guest_table(prefix)
            + sw(f'{prefix}-plat', "Send the booking platform's own review link (Agoda guests get the Agoda link, MakeMyTrip guests the MakeMyTrip link …)", True)
            + link_table())


def patch_campaign_dialogs(s):
    def fix(m):
        d = m.group(0)
        pre = re.search(r'id="rpm-d14-([a-z]+)"', d).group(1)
        if 'name="d14' + pre + '-who"' in d:
            return d

        def webs(mm):
            old = mm.group(2)
            had = set(re.findall(r'value="([^"]+)" checked', old))
            had |= {"Agoda", "MakeMyTrip"}
            return mm.group(1) + ''.join(
                f'<label class="check"><input class="check__input" type="checkbox" name="web" value="{w}"{" checked" if w in had else ""}>'
                f'<span class="check__box"></span>{w}</label>' for w in WEBS) + mm.group(3)
        d = re.sub(r'(<legend class="field__label">Websites.*?<div class="row fd-multi">)(.*?)(</div>)', webs, d, count=1, flags=re.S)
        d = d.replace('Connected listings with a public review link: Google, Tripadvisor.',
                      'Connected listings with a public review link. Guests who booked on an OTA get that platform\'s link (below).')
        d = d.replace('<div class="field field--wide"><label class="field__label" for="d14' + pre + '-subject">',
                      guest_block('d14' + pre) + '<div class="field field--wide"><label class="field__label" for="d14' + pre + '-subject">', 1)
        d = d.replace('<a class="btn btn--primary" href="#saved">Save</a>', '<a class="btn btn--primary" href="#sent">' + ic('send') + 'Send</a>')
        d = d.replace('<p class="modal__desc">Websites, delay, channel, message, A/B subject.</p>',
                      '<p class="modal__desc">Checked-out guests, websites, booking-platform links, delay, channel and message.</p>')
        return d
    return re.subn(r'<div class="modal[^"]*" id="rpm-d14-[a-z]+".*?<div class="modal__foot">.*?</div></div></div>', fix, s, flags=re.S)


def guest_dialog():
    opts = [f'{b} · {n} · room {r} · {src}' for b, n, r, src, e, co in GUESTS]
    body = ('<div class="s-grid2">'
            + sel('d14g-guest', 'Guest', opts, opts[0], 'Checked-out and in-house guests (FD-14, FD-07)', req=True)
            + inp('d14g-email', 'Email', GUESTS[0][4], 'email', 'From the guest profile (RS-18); change it if needed', req=True)
            + sel('d14g-src', 'Review link', ['Booking platform of the stay (Agoda)', 'Google', 'Tripadvisor', 'MakeMyTrip', 'Booking.com'],
                  'Booking platform of the stay (Agoda)', 'A guest who booked on Agoda gets the Agoda review link')
            + sel('d14g-ch', 'Channel', ['Email', 'WhatsApp', 'Email and WhatsApp'], 'Email')
            + radios('When to send <span class="field__req" title="Required">*</span>', 'd14g-when',
                     ['At check-out', 'On a specific date and time', 'Now'], 'At check-out')
            + inp('d14g-date', 'Send on', '2026-10-23', 'date', 'For "On a specific date and time"', fw='s')
            + inp('d14g-time', 'At', '10:00', 'time', fw='s')
            + inp('d14g-sub', 'Subject', 'Thank you for staying with us, Priya', wide=True)
            + area('d14g-msg', 'Message', 'Dear Priya,\n\nThank you for staying with us at The Aviv Kochi. We would be grateful if you shared your experience on Agoda, where you booked:\n\nhttps://www.agoda.com/review/aviv-kochi\n\nWarm regards,\nNeha Mathew, Guest Relations', 7,
                   'Your name and staff ID are added as the signature.')
            + '</div>')
    foot = btn('Cancel', '#main') + btn('Send', '#sent', True, 'send')
    return modal('rpm-d14-guest', 'Send a review invitation to a guest', 'One guest, sent at check-out or on the date you choose.', body, foot, code='RPM-D14g')


def run(rel):
    s = rd(rel)
    s, n = patch_campaign_dialogs(s)
    s = s.replace('<a class="btn btn--primary" href="#saved">Save</a>', '<a class="btn btn--primary" href="#sent">' + ic('send') + 'Send</a>')
    if 'id="rpm-d14-guest"' not in s:
        s = once(s, '<a class="btn btn--primary" href="#rpm-d14-new" data-leads-to="RPM-D14">',
                 '<a class="btn" href="#rpm-d14-guest" data-leads-to="RPM-D14g">' + ic('mail') + 'Send to a guest</a><a class="btn btn--primary" href="#rpm-d14-new" data-leads-to="RPM-D14">', 'header new campaign')
        s = insert_before(s, '<div class="fd-toast" id="saved"', guest_dialog() + toast('sent', 'Invitation sent', 'Each guest gets the review link of the platform they booked on. The Activity tab lists every message.'))
    s = s.replace('Campaign saved<small>', 'Campaign updated<small>')
    wr(rel, s)
    print(rel, 'dialogs', n, 'Save left:', s.count('>Save</a>'), 'Send:', s.count('Send</a>'))


if __name__ == '__main__':
    for f in ['reputation-manager/rpm-12-review-invitations/index.html', 'reputation-manager/rpm-12-review-invitations/activity.html']:
        run(f)

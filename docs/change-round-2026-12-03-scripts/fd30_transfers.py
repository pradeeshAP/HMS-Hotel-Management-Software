"""Item 280: Travel Desk (FD-30) – only airport transfers and other guest transport.
The Services schedule, Tours & activities and Travel desk log tabs are removed; the Transport list stays.
New booking (FD-P51) = transfer booking: airport pickup / airport drop / railway / local transfer only; booking for an
in-house guest (or today's arrival) or a future reservation – future bookings are added to the reservation and show in
Reservations (RS-07, RS-26 Expected Arrivals). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'front-desk/fd-30-concierge-services/index.html'
s = rd(P)
if 'name="bfor"' in s:
    print('FD-30 already done'); sys.exit()


def cut_section(t, start_pat):
    i = t.find(start_pat)
    assert i >= 0, start_pat
    d = 0
    for q in re.finditer(r'<section\b|</section>', t[i:]):
        d += 1 if q.group(0) != '</section>' else -1
        if d == 0:
            return t[:i] + t[i + q.end():]


# 1. tabs: keep Transport only
s = s.replace('<input type="radio" name="fd30" id="fd30-1" checked aria-label="Services schedule">', '', 1)
s = s.replace('<input type="radio" name="fd30" id="fd30-2" aria-label="Transport">', '<input type="radio" name="fd30" id="fd30-2" checked aria-label="Transport">', 1)
s = s.replace('<input type="radio" name="fd30" id="fd30-3" aria-label="Tours & activities">', '', 1)
s = s.replace('<input type="radio" name="fd30" id="fd30-4" aria-label="Concierge log">', '', 1)
s = re.sub(r'\s*<label for="fd30-1">Services schedule<span class="stabs__n">\d+</span></label>', '', s, 1)
s = re.sub(r'\s*<label for="fd30-3">Tours & activities<span class="stabs__n">\d+</span></label>', '', s, 1)
s = re.sub(r'\s*<label for="fd30-4">Travel desk log<span class="stabs__n">\d+</span></label>', '', s, 1)
s = re.sub(r'<label for="fd30-2">Transport(<span class="stabs__n">)', r'<label for="fd30-2">Airport &amp; transfers\1', s, 1)
for sec in ('<section class="stabs__panel" id="FD-30-1"', '<section class="stabs__panel" id="FD-30-3"', '<section class="stabs__panel" id="FD-30-4"'):
    s = cut_section(s, sec)

# 2. booking pop-up
s = s.replace('<h2 class="modal__title" id="FD-P51-t">Transport / tour booking</h2>', '<h2 class="modal__title" id="FD-P51-t">New transfer booking</h2>', 1)
s = s.replace('A transport booking posts the charge to the folio when it is marked done. The vendor is told (simulated).',
              'Airport pick-up or drop and other guest transfers. For an in-house guest the charge goes to the folio when the trip is marked done; for a future booking the transfer is added to the reservation (Reservations).', 1)
for v in ('Outstation', 'Tour', 'Restaurant / ticket'):
    s = re.sub(r'\s*<label class="check check--radio">\s*<input class="check__input" type="radio" name="btype" value="%s" required>\s*<span class="check__box">\s*</span>%s</label>' % (re.escape(v), re.escape(v)), '', s, 1)
s = re.sub(r'(<input class="check__input" type="radio" name="btype" value="Local" required>\s*<span class="check__box">\s*</span>)Local', r'\1Local transfer', s, 1)
s = s.replace('<legend class="field__label">Booking type <span class="field__req" title="Required">*</span></legend>',
              '<legend class="field__label">Transfer <span class="field__req" title="Required">*</span></legend>', 1)
FUT = [('FK10194', 'Mr Sandeep Shaan', 'Sat 24 Oct'), ('FK10228', 'Ms Irina Petrova', 'Tue 3 Nov'), ('FK10227', 'Mr Marco Rossi', 'Wed 4 Nov'),
       ('FK10133', 'Dr Yuki Tanaka', 'Thu 5 Nov'), ('FK10240', 'Mr Karthik Jatin', 'Wed 11 Nov'), ('FK10139', 'Mr Biju Joseph', 'Sat 14 Nov'),
       ('FK10098', 'Mrs Aswathy Nirav', 'Fri 20 Nov'), ('FK10030', 'Mr Sanjay Nirav', 'Sun 22 Nov')]
bfor = ('<fieldset class="field fd-fieldset">\n<legend class="field__label">Booking for <span class="field__req" title="Required">*</span></legend>\n<div class="row fd-multi">\n'
        '<label class="check check--radio"><input class="check__input" type="radio" name="bfor" value="In-house guest" checked required><span class="check__box"></span>In-house guest / arriving today</label>\n'
        '<label class="check check--radio"><input class="check__input" type="radio" name="bfor" value="Future booking" required><span class="check__box"></span>Future booking (goes to Reservations)</label>\n'
        '</div>\n</fieldset>\n')
anchor = '<div class="field">\n'
i = s.find('id="FD-P51"'); j = s.find('<label class="field__label" for="f2">Guest / room', i)
k = s.rfind('<div class="field">', i, j)
s = s[:k] + bfor + s[k:]
s = s.replace('<label class="field__label" for="f2">Guest / room <span class="field__req" title="Required">*</span></label>',
              '<label class="field__label" for="f2">Guest · room or booking <span class="field__req" title="Required">*</span></label>', 1)
opts = ''.join('<option value="Future – %s – %s (arrives %s)">Future booking – %s – %s (arrives %s)</option>\n' % (b, g, d, b, g, d) for b, g, d in FUT)
e = s.find('</select>', s.find('id="f2"'))
s = s[:e] + opts + s[e:]
gname = ('<div class="field">\n<label class="field__label" for="f2n">Guest name on the name board <span class="field__req" title="Required">*</span></label>\n'
         '<input class="field__input" id="f2n" type="text" name="gname" value="Mr Rohit Neil" required maxlength="60">\n'
         '<span class="field__hint">Filled from the guest; change it if someone else is travelling</span>\n</div>\n')
e2 = s.find('</div>', s.find('</select>', s.find('id="f2"')))  # end of field__wrap
e2 = s.find('</div>', e2 + 6) + 6  # end of the field
s = s[:e2] + '\n' + gname + s[e2:]
s = s.replace('<legend class="field__label">Charge to <span class="field__req" title="Required">*</span></legend>',
              '<legend class="field__label">Charge to <span class="field__req" title="Required">*</span></legend>', 1)
s = re.sub(r'(<input class="check__input" type="radio" name="charge" value="Folio" checked required>\s*<span class="check__box">\s*</span>)Folio',
           r'\1Folio (in-house) / reservation (future)', s, 1)
s = s.replace('Booked<small>The vendor is told and the slip can be printed.</small>',
              'Transfer booked<small>The vendor is told and the slip can be printed. A future booking\'s transfer is added to the reservation and shows in Reservations.</small>', 1)
# 3. page text + help
s = s.replace('<dd>Services schedule (all add-ons by time), transport, tours, concierge log; charge to folio</dd>',
              '<dd>Airport pick-ups and drops and other guest transfers – for in-house guests and for future bookings (added to the reservation); charge to folio</dd>', 1)
s = s.replace('<dd><a href="/front-desk/fd-30-concierge-services/#FD-P51">FD-P51</a>, <a href="/front-desk/fd-08-guest-folio/">FD-08</a></dd>',
              '<dd><a href="/front-desk/fd-30-concierge-services/#FD-P51">FD-P51</a>, <a href="/front-desk/fd-08-guest-folio/">FD-08</a>, <a href="/reservation/rs-07-reservation-details/">RS-07</a></dd>', 1)
wr(P, s)
print('FD-30 transfers only')

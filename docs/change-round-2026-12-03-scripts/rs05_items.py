"""RS-05 New Reservation – items 186/187 (no package), 189/198 (room number, Front Office only), 194 (payment upon
arrival + setup RSS-23), 195/196 (contract rate picked from the account, custom rate), 197 (two or more guest
requests). All 17 copies of the form. Idempotent."""
import sys, os, re, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import R, rd, wr
ROOMS = json.load(open(os.path.join(os.path.dirname(__file__), 'lib/rooms.json')))
RTN = {'GDLX': 'Garden Deluxe Room', 'PDLX': 'Pool Deluxe Room', 'DLXS': 'Deluxe Suite', 'PRMS': 'Premium Suite'}
P = 'reservation/rs-05-new-reservation/index.html'
CSS = 'reservation/rs-05-new-reservation/rs-05-new-reservation.css'
s = rd(P)

# 186 / 187 – no package on New Reservation
s = re.sub(r'\s*<option value="PKG-AYUR">PKG-AYUR · Ayurveda retreat package</option>', '', s)
s = s.replace('; ADV15 14+ days ahead; PKG-AYUR 3 nights.', '; ADV15 14+ days ahead.')

# 194 – payment upon arrival
if 'Payment upon arrival' not in s:
    s, n = re.subn(r'(<option[^>]*>Gift voucher</option>)', r'\1<option value="ARRIVAL">Payment upon arrival</option>', s)
    print('payment upon arrival added', n)

# 195 / 196 – custom rate wording + advance mode from the contract
s = re.sub(r'(<label class="field__label" for="room1-rate-n[^"]*">)Rate per night \(₹\)', r'\1Rate per night · custom rate (₹)', s)
s = s.replace('Before GST · change to override', 'Before GST · from the rate plan or the account contract; type a custom rate to override')
HINT = '<span class="field__hint rs05-advhint">For a corporate / agent account the contract rate and its advance mode (credit / prepaid) are picked up automatically (SL-01, SL-02).</span>'
if 'rs05-advhint' not in s:
    def adv(m):
        return m.group(0) + HINT
    s, n = re.subn(r'(<label class="field__label"[^>]*>Advance payment mode</label>\s*<div class="field__wrap">.*?</div>)', adv, s, flags=re.S)
    print('advance hint', n)

# 189 / 198 – room number at booking time (Front Office rights) or later on arrival
if s.count('rb__roomno"') < 17:
    opts = '<option value="" selected>Not chosen – Front Desk allocates on arrival</option>' + ''.join(
        '<optgroup label="%s">%s</optgroup>' % (RTN[k], ''.join('<option>%s</option>' % r for r in v)) for k, v in ROOMS.items())
    cnt = [s.count('rb__roomno"')]

    def room(m):
        cnt[0] += 1
        fid = 'rs05-roomno-%d' % cnt[0]
        return m.group(0) + ('\n                                  <div class="field rb__roomno"><label class="field__label" for="%s">Room number</label>'
                             '<div class="field__wrap"><select class="field__input field__input--select" id="%s" name="room1_roomNo">%s</select>'
                             '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div>'
                             '<span class="field__hint">Only Front Office users can choose or change a room (role rights). Others leave it – the room is allocated on arrival in Room Allocation (FD-40).</span></div>') % (fid, fid, opts)
    s = re.sub(r'(?<!rb__roomno-done)<div class="field"(?: data-fw="s")?>\s*<label class="field__label" for="f\d+">Room category</label>\s*<div class="field__wrap">\s*<select[^>]*rb__rt[^>]*>[^<]*(?:<(?!/select)[^<]*)*</select>\s*<svg[^>]*>\s*<use[^>]*/>\s*</svg>\s*</div>\s*</div>(?!\s*<div class="field rb__roomno")', room, s)
    print('room number fields', cnt[0])
s = s.replace('with only a category, choose a room under Room number or leave it to be assigned later.',
              'with only a category, a Front Office user can choose a room under Room number, or leave it to be allocated on arrival.')

# 197 – two or more guest requests
if 'rs05-req2' not in s:
    REQ = ['Flowers in room', 'Birthday / anniversary cake', 'Baby cot', 'Airport pickup', 'Early check-in', 'Late check-out', 'High floor',
           'Quiet room', 'Special diet', 'Honeymoon set-up', 'Book Ayurveda session', 'Adjoining rooms']
    DEP = ['Housekeeping', 'F&amp;B', 'Transport', 'Front office', 'Spa', 'Engineering']
    k = [0]

    def block(n, inner=''):
        k[0] += 1
        u = 'rq%d-%d' % (n, k[0])
        sel = lambda lab, idx, items: ('<div class="field"><label class="field__label" for="%s-%d">%s</label><div class="field__wrap"><select class="field__input field__input--select" id="%s-%d">'
                                      '<option value="">Choose</option>%s</select><svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div></div>') % (
            u, idx, lab, u, idx, ''.join('<option>%s</option>' % x for x in items))
        return ('<details class="rs05-req2"><summary class="btn btn--sm"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#plus"/></svg>Add another request</summary>'
                '<div class="rs05-req2__row"><span class="rs05-req2__n">Request %d</span>' % n + sel('Special request', 1, REQ) + sel('Goes to', 2, DEP) +
                '<div class="field"><label class="field__label" for="%s-3">Needed by</label><input class="field__input" id="%s-3" type="time"></div>' % (u, u) +
                '<div class="field"><label class="field__label" for="%s-4">Note</label><input class="field__input" id="%s-4" type="text" placeholder="Details for the department"></div></div>' % (u, u) +
                inner + '</details>')

    def add(m):
        return m.group(0) + block(2, block(3, block(4)))
    s, n = re.subn(r'Every change is kept in the booking history</span>\s*</div>', add, s)
    print('extra request blocks', n)
wr(P, s)

c = rd(CSS)
if '/* 2026-12-03 client notes */' not in c:
    c += '''
/* 2026-12-03 client notes */
.rs05-req2 { grid-column: 1 / -1; margin-top: 6px; }
.rs05-req2 > summary { list-style: none; display: inline-flex; align-items: center; gap: 6px; cursor: pointer; width: max-content; }
.rs05-req2 > summary::-webkit-details-marker { display: none; }
.rs05-req2[open] > summary { display: none; }
.rs05-req2__row { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 12px; align-items: end; padding: 10px 12px; margin-top: 8px;
  border: 1px solid var(--line); border-radius: 12px; background: var(--surface); }
.rs05-req2__n { grid-column: 1 / -1; align-self: center; font-weight: 600; font-size: 12px; color: var(--ink-2); white-space: nowrap; }
.rs05-req2 .rs05-req2 { margin-top: 8px; }
@media (max-width: 760px) { .rs05-req2__row { grid-template-columns: 1fr; } }
'''
    wr(CSS, c)

# RSS-23: Payment upon arrival in the master list of payment modes
p = 'setup/rss-23-payment-modes-and-currencies/index.html'
t = rd(p)
if 'RSS-P20-ARRIVAL' not in t:
    row = re.search(r'\n(\s*)<tr[^>]*>\s*<td[^>]*><strong>VOUCHER</strong></td>.*?</tr>', t, re.S).group(0)
    nr = row.replace('VOUCHER', 'ARRIVAL').replace('Gift voucher', 'Payment upon arrival').replace('>Voucher<', '>Pay at hotel<')
    nr = re.sub(r'(data-label="Needs reference"[^>]*>)Yes', r'\1No', nr)
    nr = re.sub(r'(data-label="Refund allowed"[^>]*>)No', r'\1Yes', nr)
    t = t.replace(row, row + nr, 1)
    i = t.find('id="RSS-P20-VOUCHER"'); i = t.rfind('<div class="modal', 0, i)
    j = t.find('id="RSS-P20-', i + 40); j = t.rfind('<div class="modal', 0, j) if j > 0 else -1
    if j < 0:
        j = t.find('<div class="modal', i + 40)
    md = t[i:j]
    md2 = md.replace('VOUCHER', 'ARRIVAL').replace('Gift voucher', 'Payment upon arrival')
    t = t[:j] + md2 + t[j:]
    t = re.sub(r'(<label for="[^"]*">Payment modes<span class="stabs__n">)10(</span>)', r'\g<1>11\2', t)
    wr(p, t)
    print('RSS-23 row + edit form added')

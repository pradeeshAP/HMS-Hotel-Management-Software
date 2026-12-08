#!/usr/bin/env python3
"""Reservation <-> Reservation Setup audit of 2026-11-19, step 2: setup values that had no place on the
Reservation screens now have one (hold warning and extension, extension limits, allocation rules, tax rounding,
partner-reference rule, payment modes and reference rule), and two option lists were brought in line with their master.

Idempotent (each change checks for its own marker). Run from the project root.
"""
import pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[3]
RS = ROOT / "reservation"
CHEV = '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
CLOSE = '<svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg>'
log = []


def edit(rel, fn):
    p = RS / rel
    s = p.read_text(encoding="utf-8")
    t, n = fn(s)
    if t != s:
        p.write_text(t, encoding="utf-8", newline="")
    log.append(f"{rel}: {n}")


def rep(s, old, new, marker=None):
    """replace every `old` by `new` unless the marker is already present next to it; returns (text, count)"""
    if marker and marker in s:
        return s, 0
    n = s.count(old)
    return s.replace(old, new), n


# ---------------------------------------------------------------- RS-05
def rs05(s):
    total = 0
    s, n = rep(s, "<option>7 days</option>", '<option value="168">7 days</option>')
    total += n
    old = '<span class="field__hint">Counted from the moment you save the booking</span>'
    new = ('<span class="field__hint">Counted from the moment you save the booking. The owner is warned 12 hours before the release; '
           'the hold can be extended once, with a reason (Reservation Parameters, RSS-14).</span>')
    s, n = rep(s, old, new)
    total += n
    old = "The same number cannot be saved twice for one channel.</span></div>"
    new = ("The same number cannot be saved twice for one channel. A booking typed by hand for an OTA cannot be saved without it "
           "(Reservation Parameters, RSS-14).</span></div>")
    s, n = rep(s, old, new, marker="cannot be saved without it")
    total += n
    # Room Types (RSS-03): minimum guests; Rate Plans (RSS-07): extra adult, booking window, minimum stay; RSS-14: extra beds
    old = "Saving is blocked when the guests do not fit.</span>"
    new = "Saving is blocked when the guests do not fit; every room needs at least 1 guest (Room Types, RSS-03).</span>"
    s, n = rep(s, old, new, marker="every room needs at least 1 guest")
    total += n
    old = "a third adult adds the extra-person charge (children 11 and under stay free with existing beds)"
    new = ("a third adult adds the extra adult charge of the rate plan – ₹1,800 a night, a child above 11 ₹0 (Rate Plans, RSS-07); "
           "children 11 and under stay free with existing beds")
    s, n = rep(s, old, new, marker="the extra adult charge of the rate plan")
    total += n
    if "At most 1 extra bed in a room" not in s:
        s, n = re.subn(r'(name="room\d+_extraBedPrice"[^>]*>\s*</div>)',
                       r'\1<span class="field__hint">At most 1 extra bed in a room (Reservation Parameters, RSS-14)</span>', s)
        total += n
    HINT_OLD = ('<span class="field__hint">Each rate plan has its own booking window and minimum stay (Rate Plans, RSS-07): ADV15 must be booked at least 14 days ahead, '
                'PKG-AYUR needs 3 nights; every plan can be booked up to 365 days ahead.</span>')
    HINT_LONG = '<span class="field__hint">Each rate plan has its own audience, booking window and minimum stay (Rate Plans, RSS-07): CLUB is for Aviv Club members, CORP for corporate accounts, AGENT for travel agents, GROUP and COMP for staff only; ADV15 must be booked at least 14 days ahead, PKG-AYUR needs 3 nights; every plan can be booked up to 365 days ahead.</span>'
    HINT = '<span class="field__hint">Audience, booking window and minimum stay come from Rate Plans (RSS-07): CLUB members, CORP companies, AGENT travel agents, GROUP and COMP staff only; ADV15 14+ days ahead; PKG-AYUR 3 nights.</span>'
    for old_h in (HINT_OLD, HINT_LONG):
        if old_h in s:
            s = s.replace(old_h, HINT)
            total += 1
    if "Audience, booking window and minimum stay come from" not in s:
        s, n = re.subn(r'(<select class="field__input field__input--select rb__rp"[^>]*>.*?</select>\s*<svg[^>]*>.*?</svg>\s*</div>)', lambda m: m.group(1) + HINT, s, flags=re.S)
        total += n
    # Room Types (RSS-03): description, size, beds, amenities and base occupancy of the chosen room type
    FACTS = {
        "GDLX": "Calm garden-facing room with a king or twin bed and a work desk. 30 m² · King / Twin · Wi-Fi, air conditioning, tea / coffee maker, work desk, garden view. The room price covers 2 adults (base occupancy).",
        "PDLX": "Spacious room overlooking the pool, with a king or twin bed and a seating nook. 32 m² · King / Twin · Wi-Fi, air conditioning, tea / coffee maker, pool view. The room price covers 2 adults (base occupancy).",
        "DLXS": "Suite with a separate lounge, bathtub and pool view. 55 m² · King · Wi-Fi, air conditioning, bathtub, pool view. The room price covers 2 adults (base occupancy).",
        "PRMS": "Our largest suite: lounge, dining nook, bathtub and the best view of the pool. 75 m² · King · Wi-Fi, air conditioning, bathtub, pool view. The room price covers 2 adults (base occupancy).",
    }
    for code, facts in FACTS.items():
        a = f'<span class="rb__capx rb__cap--{code}">This room type takes up to'
        b = f'<span class="rb__capx rb__cap--{code}">{facts} This room type takes up to'
        s, n = rep(s, a, b)
        total += n
    return s, total


# ---------------------------------------------------------------- RS-07
EXTEND_MODAL = (
    '<div class="modal modal--sm" id="rs07-extend-hold" data-flow="extend-hold" role="dialog" aria-modal="true" aria-labelledby="rs07-extend-hold-t">'
    '<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a><div class="modal__box"><div class="modal__head"><div>'
    '<h2 class="modal__title" id="rs07-extend-hold-t">Extend the hold</h2>'
    '<p class="modal__desc">One extension is allowed on a tentative booking, with a reason (Reservation Parameters, RSS-14). '
    'Reservation Agent, Reservation Manager and Front Office Manager may extend.</p></div>'
    f'<a class="modal__close" href="#" aria-label="Close">{CLOSE}</a></div>'
    '<div class="modal__body"><div class="s-grid2">'
    '<div class="field"><label class="field__label" for="rs07-extend-hold-f1">Release on (date and time) <span class="field__req">*</span></label>'
    '<input class="field__input" id="rs07-extend-hold-f1" type="datetime-local"></div>'
    '<div class="field"><label class="field__label" for="rs07-extend-hold-f2">Extensions used</label>'
    '<input class="field__input" id="rs07-extend-hold-f2" type="text" value="0 of 1 allowed" readonly></div>'
    '<div class="field"><label class="field__label" for="rs07-extend-hold-f3">Reason <span class="field__req">*</span></label>'
    '<input class="field__input" id="rs07-extend-hold-f3" type="text" placeholder="For example guest is waiting for company approval"></div>'
    '</div></div><div class="modal__foot"><a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#flow-done">Extend the hold</a></div></div></div>'
)


def rs07(s):
    total = 0
    pat = re.compile(r"(<dt>Auto release</dt>\s*<dd>)((?!Not applicable)[^<]*?)(</dd>)")

    def add(m):
        if "owner is warned" in m.group(2):
            return m.group(0)
        return (m.group(1) + m.group(2) + " · the owner is warned 12 hours before · "
                '<a href="#rs07-extend-hold">Extend the hold</a> (1 extension, reason needed)' + m.group(3))

    s2 = pat.sub(add, s)
    total += len(pat.findall(s)) if s2 != s else 0
    s = s2
    old = "<dt>Price components</dt>\n                          <dd>Room rate + extras − discount + GST per night</dd>"
    if old not in s:
        m = re.search(r"<dt>Price components</dt>\s*<dd>Room rate \+ extras − discount \+ GST per night</dd>", s)
        old = m.group(0) if m else None
    if old and "Tax rounding · rate date" not in s:
        n = s.count(old)
        s = s.replace(old, old + "\n                          <dt>Tax rounding · rate date</dt>\n                          <dd>Per night, to the nearest paisa · the tax rate of the stay night (Taxes, RSS-06)</dd>")
        total += n
    if "rs07-extend-hold" in s and 'id="rs07-extend-hold"' not in s:
        i = s.rfind('<div class="modal modal--sm" id="flow-done"')
        if i > 0:
            s = s[:i] + EXTEND_MODAL + s[i:]
            total += 1
    return s, total


# ---------------------------------------------------------------- RS-08
def rs08(s):
    total = 0
    old = "A later date adds one line per night, each at the rate loaded for that date.</p>"
    new = (old + '<p class="field__hint" data-flow="rs-ext-rules">Discount you may give on the extra nights: up to 5 % – more goes for approval (RS-20). '
           "When no room of the type is free the extension is not blocked; the over-booking rules apply (Reservation Parameters, RSS-14).</p>")
    s, n = rep(s, old, new, marker='data-flow="rs-ext-rules"')
    total += n
    # one list of who may be billed: the accounts of RSS-15 (guest, company, travel agent)
    s, n = re.subn(r"<option selected>Agent</option>(\s*)<option>Guest</option>(\s*)<option>Company</option>(\s*)<option>Travel agent</option>",
                   r"<option>Guest</option>\1<option>Company</option>\2<option selected>Travel agent</option>", s)
    total += n
    return s, total


# ---------------------------------------------------------------- RS-09
def rs09(s):
    old = 'A dirty room may be given to an arrival today, with a "Not ready" flag until housekeeping clears it.</p>'
    new = (old + '<p class="field__hint" data-flow="rs-alloc-rules">Allocation rules (Reservation Parameters, RSS-14): rooms can be allocated up to 7 days before arrival; '
           "a room that is still dirty may be given; the rooms of one booking stay on the same floor when possible; a repeat guest gets their last room when it is free; "
           "an allocated room stays changeable until check-in.</p>")
    return rep(s, old, new, marker='data-flow="rs-alloc-rules"')


# ---------------------------------------------------------------- RS-10
def rs10(s):
    total = 0
    old = ('<option>Payment link</option><option>Bank transfer (NEFT / RTGS)</option><option>Cheque</option></select>' + "</div><span class=\"field__hint\">Payment modes of RSS-23.</span>")
    m = re.search(r'(id="rs10-record-f3"><option value="" selected>Select…</option>)(.*?)(</select>)', s, re.S)
    if m and "Gift voucher" not in m.group(2):
        modes = ["Cash", "Credit / debit card", "UPI", "Payment link", "Bank transfer (NEFT / RTGS)", "Cheque", "Company credit (bill to company)",
                 "OTA prepaid / virtual card", "Corporate prepaid", "Gift voucher"]
        s = s[:m.start(2)] + "".join(f"<option>{x}</option>" for x in modes) + s[m.end(2):]
        total += 1
    old = '<input class="field__input" id="rs10-record-f5" type="text" placeholder="UPI, bank or terminal reference"></div>'
    new = ('<input class="field__input" id="rs10-record-f5" type="text" placeholder="UPI, bank or terminal reference">'
           '<span class="field__hint">Needed for every mode except Cash and Company credit (Payment Modes, RSS-23). The same reference cannot be saved twice.</span></div>')
    s, n = rep(s, old, new, marker="Needed for every mode except Cash")
    total += n
    return s, total


# ---------------------------------------------------------------- RS-14 (new group): guest alert as RS-05
def rs14(s):
    total = 0
    pat = re.compile(r"(<select[^>]*>)((?:<option[^>]*>[^<]*</option>\s*)+?)(</select>)")
    for m in list(pat.finditer(s)):
        o = re.findall(r"<option[^>]*>([^<]*)</option>", m.group(2))
        if o == ["None", "Blacklisted – needs manager", "Credit risk", "Allergy noted", "Prefers quiet rooms"]:
            new = "<option selected>None</option><option>Blacklisted – needs manager</option><option>Credit risk</option><option>Prefers quiet room</option><option>Allergy noted</option>"
            s = s[:m.start(2)] + new + s[m.end(2):]
            total += 1
            break
    return s, total


# ---------------------------------------------------------------- RS-18 : document types of FDS-06
DOCS = ["Passport", "Aadhaar (masked)", "Driving licence", "Voter ID", "PAN card", "OCI card", "Government employee ID", "Other photo ID"]


def rs18(s):
    total = 0
    pat = re.compile(r'(<select[^>]*id="[^"]+">)(\s*<option selected>Passport</option>.*?)(</select>)', re.S)

    def fix(m):
        nonlocal total
        o = re.findall(r"<option[^>]*>([^<]*)</option>", m.group(2))
        if o == DOCS:
            return m.group(0)
        total += 1
        return m.group(1) + "<option selected>Passport</option>" + "".join(f"<option>{x}</option>" for x in DOCS[1:]) + m.group(3)

    s = pat.sub(fix, s)
    return s, total


def main():
    edit("rs-05-new-reservation/index.html", rs05)
    edit("rs-07-reservation-details/index.html", rs07)
    edit("rs-08-modify-reservation/index.html", rs08)
    edit("rs-09-room-assignment/index.html", rs09)
    edit("rs-10-payments-and-deposits/index.html", rs10)
    edit("rs-14-group-reservation/new-group.html", rs14)
    edit("rs-18-guest-profile/index.html", rs18)
    print("\n".join(log))


if __name__ == "__main__":
    main()

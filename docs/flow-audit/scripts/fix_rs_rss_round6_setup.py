#!/usr/bin/env python3
"""Reservation <-> Reservation Setup audit of 2026-11-19, step 3: every option that a Reservation screen offers now
has a place in Reservation Setup where it is entered.

* "Lists used on other screens" cards of RSS-14, RSS-15, RSS-20 are rebuilt: every list has an Edit pop-up (one value
  per line) and the card has an "Add a list" pop-up. New lists: the ones found in the audit that had no setup entry.
* RSS-18 gets a Guest alerts tab (the alert dropdown of RS-05 / RS-14).
* RSS-02 additional languages (guest languages), RSS-11 hold of an offered waitlist room, RSS-23 payment-link validity.
Idempotent. Run from the project root.
"""
import html as H
import pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[3]
SETUP = ROOT / "setup"
CLOSE = '<svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg>'
PLUS = '<svg class="icon" width="15" height="15" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#plus"/></svg>'
CHEV = '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
log = []


def esc(t):
    return H.escape(t, quote=False)


# ================================================================ lists cards
CARDS = {
    "rss-14-reservation-parameters": ("14", [
        ("Guarantee types", ["Advance payment", "Card", "Company guarantee", "Travel agent guarantee", "OTA prepaid", "None (tentative)"], "RS-05, RS-10, RS-14"),
        ("Guarantee method", ["Deposit", "Approved credit", "Waived"], "RS-05"),
        ("Guarantee evidence", ["Advance payment", "Card guarantee (gateway-verified)", "Company undertaking letter", "Approved waiver"], "RS-10"),
        ("Request progress", ["Requested", "Acknowledged by the department", "Done", "Could not be done"], "RS-05"),
        ("Policy accepted by the guest", ["Not yet", "Told on the phone", "Confirmed in writing (WhatsApp / email)", "Accepted online (date and time kept)"], "RS-05"),
        ("Policy accepted by a group", ["Not yet", "Told on the phone", "Confirmed in writing (WhatsApp / email)", "Signed group contract (date kept)"], "RS-14"),
        ("How the guest or organiser agreed", ["Not recorded", "On the phone", "Signed form", "Online / app", "In person"], "RS-05, RS-14"),
        ("Consent source (guest profile)", ["Booking form", "Website", "At check-in", "Phone call", "Other"], "RS-18"),
        ("Keep a guest profile", ["Until the guest asks us to remove it", "3 years after the last stay", "Until a date I choose"], "RS-18"),
        ("Who can open ID documents", ["Reservation Manager and Front Office Manager only", "Front Office Manager only", "General Manager only"], "RS-18"),
        ("Group types", ["Conference or seminar", "Wedding party", "Corporate training or retreat", "Sports team", "Tour group", "Airline crew", "Government delegation", "Other"], "RS-02, RS-05, RS-14"),
        ("Group block types", ["Deducting – the rooms are held back from sale", "Non-deducting – a wish list, rooms stay on sale"], "RS-14"),
        ("When a group member cancels", ["Room goes back to the group block", "Room goes to general sale"], "RS-14"),
        ("Group block status", ["Definite (guaranteed block)", "Tentative (released automatically)", "Courtesy hold"], "RS-14"),
        ("Group payment responsibility", ["Master bill: rooms and tax · guests: incidentals", "Master bill: everything", "Each guest pays their own"], "RS-14"),
        ("Rooming list comes as", ["Excel file by email", "Entered by the organiser on the guest link", "Entered by the hotel from the guest forms", "Names later (at check-in)"], "RS-14"),
        ("Group rate source (6th room)", ["Enter the rate for each room type (single, double, triple, every meal plan)", "Use the company rate grid", "Use BAR"], "RS-05"),
        ("Group rate fill-from", ["Group discount on BAR", "Company rate grid", "Another group", "Nothing – I type every rate"], "RS-14"),
        ("Group tax treatment", ["None – tax not set yet", "GST – by room rate", "Exempt – certificate on file"], "RS-14"),
        ("Group arrival pattern", ["All guests arrive on the first day", "Arrivals spread over several days", "Two batches (day 1 and day 2)"], "RS-14"),
        ("Group welcome on arrival", ["Welcome drink at the lobby", "Welcome drink and garland", "None"], "RS-14"),
        ("Enquiry type", ["Individual booking (1 – 5 rooms)", "Group booking (6+ rooms, delegates, events)"], "RS-02, RS-03"),
        ("Enquiry hold", ["No hold", "Hold 24 hours (auto release)", "Hold 48 hours (auto release)", "Hold 72 hours (auto release)"], "RS-02"),
        ("No-show: remaining nights", ["Apply the policy (charge, release the rest)", "Keep all remaining nights", "Release all remaining nights"], "RS-13"),
        ("Price when a no-show is reinstated", ["Original rate", "Today's rate"], "RS-13"),
        ("Rooming list import", ["Add new members only", "Update matching members", "Replace unpicked rows"], "RS-15"),
        ("Waitlist priority", ["High", "Normal", "Low"], "RS-16"),
        ("When a room frees up (waitlist)", ["Tell staff only", "Offer the guest and hold the room"], "RS-16"),
        ("Contact method (enquiry, waitlist)", ["WhatsApp", "Phone call", "Email", "SMS"], "RS-02, RS-16"),
        ("Refund goes to", ["Original payment", "Bank transfer", "Cash"], "RS-10"),
        ("Guest data request", ["Delete this guest's data", "Anonymise this guest's data"], "RS-18"),
        ("Data request asked for by", ["The guest", "Someone acting for the guest", "The hotel"], "RS-18"),
    ]),
    "rss-15-sources-segments-and-channels": ("15", [
        ("Booking channel group", ["Direct (phone, walk-in)", "Aviv mobile app", "Aviv website", "OTA / channel manager", "Travel agent", "Company"], "RS-05, RS-06, RS-14"),
        ("Bill to", ["Direct guest (B2C)", "Company (B2B)", "Travel agent (B2B)", "Complimentary", "Split – see billing instructions"], "RS-05"),
        ("Payment collected by", ["Hotel (guest pays at the hotel)", "OTA – prepaid", "OTA – virtual card to charge", "Company (credit)", "Travel agent"], "RS-05, RS-14"),
        ("Rate groups", ["Corporate", "Travel agents", "RSO Delhi NCR", "ONLINE PORTALS – OTA", "Government"], "SL-01, RS-21"),
        ("Sales persons", ["Suraj Narayan and the sales team (from Users, LG-02)"], "SL-01, RS-21"),
        ("Account detail lists", ["Travel association: TAAI, IATO, ADTOI, TAFI, Kerala Travel Mart Society", "Government level: Central government, State government, Local body, Defence",
                                  "Payment through: Treasury, PFMS", "Airline crew rate", "Rate basis: Fixed rate per room type, Discount off BAR, Use a rate plan as it is"], "SL-01"),
    ]),
    "rss-20-reason-codes": ("20", [
        ("Reason for a change", ["Guest asked to change", "Change of plans", "Correction", "Hotel initiated"], "RS-08"),
        ("Reason for an extension", ["Guest asked to stay longer", "Change of travel plans", "Flight cancelled or delayed", "Medical or personal reason", "Hotel initiated"], "RS-08"),
        ("Who asked for a change or cancellation", ["Guest", "Company", "Travel agent", "Hotel"], "RS-08, RS-12"),
        ("Void a payment", ["Entered by mistake", "Wrong amount", "Duplicate"], "RS-10"),
        ("Close a waitlist entry", ["Guest no longer needs it", "Booked with us", "Booked elsewhere", "No response"], "RS-16"),
        ("Swap or un-allocate a room", ["Guest request", "Preference", "Keep a group together", "Room problem", "Guest asked for another room", "Re-planning allocations", "Other"], "FD-40"),
        ("Cancel a meal service", ["Guest will eat out", "Early departure", "Booked by mistake", "Other"], "RS-24"),
        ("Over-booking", ["Re-accommodate guest", "Likely cancellations / no-shows", "Repeat or VIP guest", "Corporate or group commitment", "Other"], "RS-05"),
        ("Blacklist", ["Payment dispute", "Property damage", "Behaviour"], "RS-18"),
        ("Out of order and out of service", ["Repair", "Renovation", "Deep cleaning", "Pest control", "Painting", "Water leakage", "Electrical", "Show room", "Management hold"], "HK-11, RSS-04, RS-21"),
    ]),
}


def tf(mid, n, label, inner, req=False, hint=""):
    r = ' <span class="field__req">*</span>' if req else ""
    h = f'<span class="field__hint">{hint}</span>' if hint else ""
    return f'<div class="field"><label class="field__label" for="{mid}-f{n}">{label}{r}</label>{inner.replace("@ID", f"{mid}-f{n}")}{h}</div>'


def modal(mid, title, desc, name, used, values, save, hint):
    rows = max(4, len(values) + 1)
    body = (
        '<div class="s-grid2">'
        + tf(mid, 1, "List", f'<input class="field__input" id="@ID" type="text" value="{esc(name)}" placeholder="For example Guest welcome gifts">', True)
        + tf(mid, 2, "Used on", f'<input class="field__input" id="@ID" type="text" value="{esc(used)}" placeholder="For example RS-05, RS-14">', False, "The screens whose dropdown reads this list")
        + "</div>"
        + tf(mid, 3, "Values", f'<textarea class="field__input" id="@ID" rows="{rows}" placeholder="One value per line">{esc(chr(10).join(values))}</textarea>', True, hint)
    )
    return (
        f'<div class="modal" id="{mid}" data-flow="lists-edit" role="dialog" aria-modal="true" aria-labelledby="{mid}-t">'
        '<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a>'
        f'<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="{mid}-t">{esc(title)}</h2><p class="modal__desc">{esc(desc)}</p></div>'
        f'<a class="modal__close" href="#" aria-label="Close">{CLOSE}</a></div>'
        f'<div class="modal__body">{body}</div>'
        f'<div class="modal__foot"><a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#flow-done">{save}</a></div></div></div>'
    )


def card(num, rows):
    pre = f"lst-{num}"
    trs = []
    mods = []
    for i, (name, vals, used) in enumerate(rows, 1):
        mid = f"{pre}-{i}"
        trs.append(
            f'<tr><td class="dt__td" data-label="List" data-w2 data-t>{esc(name)}</td>'
            f'<td class="dt__td" data-label="Values" data-w2>{esc(", ".join(vals))}</td>'
            f'<td class="dt__td" data-label="Used on" data-w2>{esc(used)}</td>'
            f'<td class="dt__td nw" data-a><a class="btn" href="#{mid}" aria-label="Edit list {esc(name)}">Edit</a></td></tr>'
        )
        mods.append(modal(mid, f"Edit list · {name}", f"The dropdowns on {used} show these values, in this order.", name, used, vals, "Save list",
                          "A value that is already used on a booking cannot be deleted; take it out of the list for new bookings only."))
    mods.append(modal(f"{pre}-new", "Add a list", "A new list for a dropdown on a reservation screen.", "", "", [], "Save list", "Each line becomes one choice in the dropdown."))
    section = (
        '<section class="card" data-flow="lists-used" style="margin-top:16px"><h2 class="s-card-title">Lists used on other screens</h2>'
        '<div class="s-toolbar"><p class="field__hint">The dropdowns on those screens read these lists. Edit a list to add, rename or remove a value; add a list for a new dropdown.</p>'
        f'<a class="btn btn--primary" href="#{pre}-new">{PLUS}Add a list</a></div>'
        '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Lists used on other screens</caption>'
        '<thead><tr><th scope="col">List</th><th scope="col">Values</th><th scope="col">Used on</th><th scope="col"></th></tr></thead>'
        f'<tbody>{"".join(trs)}</tbody></table></div></section>'
    )
    return section, "".join(mods)


def rebuild_cards():
    for folder, (num, rows) in CARDS.items():
        p = SETUP / folder / "index.html"
        s = p.read_text(encoding="utf-8")
        # drop every old modal of this feature
        s = re.sub(r'<div class="modal" id="lst-\d+-[^"]+" data-flow="lists-edit".*?</div></div></div>(?=<)', "", s, flags=re.S)
        i = s.find('<section class="card" data-flow="lists-used"')
        j = s.find("</section>", i) + len("</section>")
        section, mods = card(num, rows)
        t = s[:i] + section + mods + s[j:]
        if t != s:
            p.write_text(t, encoding="utf-8", newline="")
        log.append(f"{folder}: lists card with {len(rows)} lists")


# ================================================================ RSS-18 guest alerts tab
ALERTS = [
    ("BLACKLIST", "Blacklisted – needs manager", "Stop. A manager approves before the booking is saved; the reason comes from the Blacklist reasons (RSS-20).", "Yes", "Booking, check-in, guest profile, arrivals"),
    ("CREDIT", "Credit risk", "Ask for an advance payment or a card guarantee.", "No", "Booking, check-in, billing"),
    ("QUIET", "Prefers quiet room", "Give a room away from the lift and the pool deck.", "No", "Room allocation, arrivals"),
    ("ALLERGY", "Allergy noted", "Tell the kitchen and housekeeping before arrival.", "No", "Booking, restaurants, housekeeping"),
]
PILL = '<span class="pill pill--ready"><svg class="icon" width="13" height="13" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#check-circle"/></svg>Active</span>'


def alert_modal(mid, title, desc, vals, save):
    code, name, do, stop, shown = vals
    sel = lambda o, cur: "".join(f'<option{" selected" if x == cur else ""}>{x}</option>' for x in o)
    body = (
        '<div class="s-grid2">'
        + tf(mid, 1, "Code", f'<input class="field__input" id="@ID" type="text" value="{code}" placeholder="For example VIPNOTE">', True)
        + tf(mid, 2, "Guest alert", f'<input class="field__input" id="@ID" type="text" value="{esc(name)}" placeholder="For example Prefers late check-out">', True)
        + tf(mid, 3, "What staff must do", f'<input class="field__input" id="@ID" type="text" value="{esc(do)}" placeholder="One short instruction">')
        + tf(mid, 4, "Stops the booking until a manager approves", f'<div class="field__wrap"><select class="field__input field__input--select" id="@ID">{sel(["No", "Yes"], stop)}</select>{CHEV}</div>')
        + tf(mid, 5, "Shown on", f'<input class="field__input" id="@ID" type="text" value="{esc(shown)}" placeholder="For example Booking, check-in">')
        + tf(mid, 6, "Status", f'<div class="field__wrap"><select class="field__input field__input--select" id="@ID">{sel(["Active", "Inactive"], "Active")}</select>{CHEV}</div>')
        + "</div>"
    )
    return (
        f'<div class="modal" id="{mid}" data-flow="add-form" role="dialog" aria-modal="true" aria-labelledby="{mid}-t">'
        '<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a>'
        f'<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="{mid}-t">{esc(title)}</h2><p class="modal__desc">{esc(desc)}</p></div>'
        f'<a class="modal__close" href="#" aria-label="Close">{CLOSE}</a></div><div class="modal__body">{body}</div>'
        f'<div class="modal__foot"><a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#flow-done">{save}</a></div></div></div>'
    )


def rss18():
    p = SETUP / "rss-18-guest-lists" / "index.html"
    s = p.read_text(encoding="utf-8")
    t = s.replace(">Aviv Club Member / Silver / Gold / Platinum<", ">Aviv Club Member, Aviv Club Silver, Aviv Club Gold, Aviv Club Platinum<")
    if t != s:
        s = t
        p.write_text(s, encoding="utf-8", newline="")
        log.append("rss-18: Aviv Club tiers named in full")
    if 'id="gl-6"' in s:
        log.append("rss-18: guest alerts tab already there")
        return
    s = s.replace('<input type="radio" name="gl" id="gl-5" aria-label="Guest classes">', '<input type="radio" name="gl" id="gl-5" aria-label="Guest classes"><input type="radio" name="gl" id="gl-6" aria-label="Guest alerts">', 1)
    s = s.replace('<label for="gl-5">Guest classes</label>', f'<label for="gl-5">Guest classes</label>\n              <label for="gl-6">Guest alerts<span class="stabs__n">{len(ALERTS)}</span></label>', 1)
    rows = "".join(
        f'<tr><td class="dt__td nw" data-label="Code" data-t><b>{c}</b></td><td class="dt__td" data-label="Guest alert" data-w2>{esc(n)}</td>'
        f'<td class="dt__td" data-label="What staff must do" data-w2>{esc(d)}</td><td class="dt__td nw" data-label="Stops the booking" data-w2>{st}</td>'
        f'<td class="dt__td" data-label="Shown on" data-w2>{esc(sh)}</td><td class="dt__td" data-label="Status" data-s>{PILL}</td>'
        f'<td class="dt__td nw" data-a><a class="btn" href="#rss18-alert-{c.lower()}" aria-label="Edit {esc(n)}">Edit</a></td></tr>'
        for c, n, d, st, sh in ALERTS
    )
    panel = (
        '<section class="stabs__panel" data-code="RSS-18-6" aria-label="Guest alerts">'
        '<div class="s-toolbar"><p class="field__hint">The alert is chosen on the guest profile (RS-18) and on the booking (RS-05, RS-14). It shows on every booking of that guest. '
        '"None" is always available and is not kept in this list.</p>'
        f'<a class="btn btn--primary" href="#rss18-new-alert">{PLUS}New guest alert</a></div>'
        '<div class="s-scroll"><table class="dt__table" data-code="RSS-18-6-list" data-mc><caption class="sr-only">Guest alerts</caption>'
        '<thead><tr><th scope="col">Code</th><th scope="col">Guest alert</th><th scope="col">What staff must do</th><th scope="col">Stops the booking</th><th scope="col">Shown on</th><th scope="col">Status</th><th scope="col"></th></tr></thead>'
        f"<tbody>{rows}</tbody></table></div></section>"
    )
    k = s.find('data-code="RSS-18-5"')
    e = s.find("</section>", k) + len("</section>")
    s = s[:e] + "\n              " + panel + s[e:]
    mods = alert_modal("rss18-new-alert", "New guest alert", "Shown on the guest profile (RS-18) and on bookings (RS-05, RS-14).", ("", "", "", "No", ""), "Save guest alert")
    mods += "".join(alert_modal(f"rss18-alert-{a[0].lower()}", f"Guest alert · {a[1]}", "Shown on the guest profile (RS-18) and on bookings (RS-05, RS-14).", a, "Save guest alert") for a in ALERTS)
    i = s.find('<div class="modal modal--sm" id="flow-done"')
    s = s[:i] + mods + s[i:]
    p.write_text(s, encoding="utf-8", newline="")
    log.append("rss-18: Guest alerts tab, 4 alerts, 5 pop-ups")


# ================================================================ RSS-02 / RSS-11 / RSS-23
def rss02():
    p = SETUP / "rss-02-hotel-details" / "index.html"
    s = p.read_text(encoding="utf-8")
    old = '<input class="field__input" id="f53" type="text" value="Hindi, Malayalam">'
    new = ('<input class="field__input" id="f53" type="text" value="Malayalam, Hindi, Tamil, Arabic, German, French">'
           '<span class="field__hint">The language list on the guest profile and the enquiry (RS-18, RS-02) is the primary language plus these. '
           'Message templates exist in English, Malayalam and Hindi (RSS-21); other guests are written to in English.</span>')
    if old in s:
        p.write_text(s.replace(old, new), encoding="utf-8", newline="")
        log.append("rss-02: additional languages")
    else:
        log.append("rss-02: already done or not found")


def rss11():
    p = SETUP / "rss-11-inventory-and-overbooking" / "index.html"
    s = p.read_text(encoding="utf-8")
    if "Hold an offered room for" in s:
        log.append("rss-11: already done")
        return
    old = "<span class=field__hint>Then it is cancelled and the guest is told</span></div>"
    new = (old + '<div class="field" data-fw="s"><label class="field__label">Hold an offered room for</label><div class="field__wrap">'
           '<select aria-label="Hold an offered room for" class="field__input field__input--select"><option>2 hours</option><option selected>6 hours</option><option>12 hours</option><option>24 hours</option></select>'
           f'{CHEV}</div><span class=field__hint>When a room frees up and the guest is offered it, the room is kept for this long (Waitlist, RS-16)</span></div>')
    n = s.count(old)
    p.write_text(s.replace(old, new), encoding="utf-8", newline="")
    log.append(f"rss-11: hold of an offered room ({n})")


def rss23():
    p = SETUP / "rss-23-payment-modes-and-currencies" / "index.html"
    s = p.read_text(encoding="utf-8")
    if "Payment link valid for" in s:
        log.append("rss-23: already done")
        return
    parts = re.split(r'(?=<div class="modal" id=)', s)
    out, n = [], 0
    for part in parts:
        if 'value="Payment link"' in part and "Kind of payment" in part:
            k = part.find('<div class="s-note">', part.find("Kind of payment"))
            add = ('<div class="field" style="max-width:260px"><label class="field__label" for="rss23-linkvalid">Payment link valid for</label><div class="field__wrap">'
                   '<select class="field__input field__input--select" id="rss23-linkvalid"><option>6 hours</option><option selected>24 hours</option><option>3 days</option></select>'
                   f'{CHEV}</div><span class="field__hint">The choices offered when a payment link is sent (RS-10). An expired link cannot be paid.</span></div>')
            part = part[:k] + add + part[k:]
            n += 1
        out.append(part)
    p.write_text("".join(out), encoding="utf-8", newline="")
    log.append(f"rss-23: payment link validity ({n})")


def main():
    rebuild_cards()
    rss18()
    rss02()
    rss11()
    rss23()
    print("\n".join(log))


if __name__ == "__main__":
    main()

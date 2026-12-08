"""Reservation (RS) and Reservation Setup (RSS): every remaining dead end from rules-rss.txt."""
from kit import *
import datetime as dt

R = "reservation/"
MON = dict(Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Aug=8, Sep=9, Oct=10, Nov=11, Dec=12)


def after_parent(s, i):
    """index just after the div that encloses position i (i must sit between its children)"""
    depth = 1
    for m in re.finditer(r"<div\b|</div>", s[i:]):
        depth += 1 if m.group(0) != "</div>" else -1
        if depth == 0:
            return i + m.end()
    raise ValueError


log = {}

# ---- RS-04 Availability chart: selling rules per date (RSS-09, 10, 11)
F = R + "rs-04-availability-and-rate-search/index.html"
s = rd(F)
if not has(s, "rs04-rules"):
    out, pos, n = [], 0, 0
    for m in re.finditer(r'<table class="avc-t"', s):
        end = close_of(s, m.start(), "table")
        t = s[m.start():end]
        year_m = re.search(r'aria-label="(\w{3}) (\d{4})"', s[max(0, m.start() - 200):m.start()])
        base_y = int(year_m.group(2)) if year_m else None
        row = re.search(r"<tr><th[^>]*>Rooms out of service</th>(.*?)</tr>", t, re.S)
        if not row:
            continue
        cells = re.findall(r"<td([^>]*)>", row.group(1))
        info = []
        for a in cells:
            lab = re.search(r'data-label="\w{3} (\d{1,2}) (\w{3})"', a)
            d, mo = int(lab.group(1)), MON[lab.group(2)]
            y = base_y or (2026 if mo >= 6 else 2027)
            info.append((dt.date(y, mo, d), re.sub(r"\bis-flag\b|\blv-\d\b", "", a).replace('class=" ', 'class="').replace(' "', '"')))

        def line(label, fn):
            return f'<tr data-flow="rs04-rules"><th scope="row" data-label="Description" data-w2 data-t>{label}</th>' + "".join(f"<td{a}>{fn(d) or '–'}</td>" for d, a in info) + "</tr>"

        grp = '<tr class="avc-g" data-flow="rs04-rules"><th scope="rowgroup" colspan="%d"><span>Selling rules</span></th></tr>' % (len(info) + 1)
        rows = grp + line("Season", season) + line("Special date", lambda d: special(d)[0]) + line("Minimum stay (nights)", lambda d: restrict(d)[0]) + line("Closed to arrival", lambda d: restrict(d)[1]) + line("Closed to departure", lambda d: restrict(d)[2]) + line("Stop-sell", lambda d: restrict(d)[3]) + line("Rooms held back / allotment", lambda d: "0") + line("Group block not picked up", lambda d: "0")
        k = t.rfind("</tbody>")
        out.append(s[pos:m.start()] + t[:k] + rows + t[k:])
        pos = end
        n += 1
    s = "".join(out) + s[pos:]
    wr(F, s)
    log["rs04 tables"] = n

# ---- RS-07 details: inclusions and package
F = R + "rs-07-reservation-details/index.html"
s = rd(F)
if not has(s, "rs07-inc"):
    def fn(m):
        code = m.group(2)
        p = PLANS.get(code)
        if not p:
            return m.group(0)
        pk = "AYUR · Ayurveda retreat" if code == "PKG-AYUR" else "None"
        return m.group(0) + f'<dt data-flow="rs07-inc">Inclusions</dt>\n<dd>{p["inc"]}</dd>\n<dt>Package</dt>\n<dd>{pk}</dd>\n'

    s, n = re.subn(r"(<dt>Rate plan</dt>\s*<dd>)([A-Z0-9-]+) – [^<]*</dd>\s*", fn, s)
    wr(F, s)
    log["rs07"] = n

# ---- RS-08 modify: rules beside the guests, master reasons, extras
F = R + "rs-08-modify-reservation/index.html"
s = rd(F)
if not has(s, "rs08-rules"):
    s, n = re.subn(r"(<label class=\"field__label\" for=\"[^\"]*\">Reason for change</label><div class=\"field__wrap\"><select[^>]*>)(.*?)(</select>)", lambda m: m.group(1) + m.group(2) + "<option>Loyal guest (discount)</option><option>Price match (discount)</option><option>Service recovery (discount)</option><option>Rate correction (rate change)</option><option>Negotiated rate (rate change)</option>" + m.group(3), s)
    NOTE = (
        '<p class="field__hint" data-flow="rs08-rules">Limits from setup: maximum 4 guests in a deluxe room or suite (5 in the Premium Suite), up to 3 adults (4), children 11 and under free with existing beds (max 2). Extra adult ₹1,800 / night · extra bed ₹1,500 / night, max 1 per room. '
        "Longest stay 30 nights. New dates are checked against minimum stay, closed to arrival and departure and stop-sell (RSS-10). A discount above your limit (RSS-25) goes for approval.</p>"
        + '<div class="field" data-flow="rs08-rules"><label class="field__label">Add an extra to this booking</label><div class="field__wrap"><select class="field__input field__input--select"><option selected>No extra</option>'
        + "".join(f'<option>{a["n"]} · {a["basis"]}</option>' for a in ADDONS.values())
        + "</select></div></div>"
    )
    out, pos, c = [], 0, 0
    for m in re.finditer(r'<div class="field" data-fw="x"><label class="field__label" for="[^"]*">Adults</label>', s):
        if m.start() < pos:
            continue
        end = after_parent(s, m.start())
        out.append(s[pos:end] + NOTE)
        pos = end
        c += 1
    s = "".join(out) + s[pos:]
    s = re.sub(r'(<label class="field__label" for="[^"]*">)Children(</label>)', r"\1Children (11 and under)\2", s)
    wr(F, s)
    log["rs08"] = (n, c)

# ---- RS-10 payments: what happens when unpaid, reminder, currency, card digits
F = R + "rs-10-payments-and-deposits/index.html"
s = rd(F)
if not has(s, "rs10-rule"):
    NOTE = '<p class="field__hint" data-flow="rs10-rule">Advance rule of this rate plan (RSS-13). If it is not paid by the due date the desk is alerted; Full-payment plans cancel the booking and group blocks release the rooms. <a href="/setup/rss-13-advance-and-guarantee-policies/" data-leads-to="RSS-13">Advance policies</a> · <a href="/front-desk/fd-38-guest-communication/" data-leads-to="FD-38">Send advance reminder (ADVREM-WA)</a></p>'
    s, n = re.subn(r'(<div class="rs10-tiles rs10-tiles--3")', lambda m: NOTE + m.group(1), s)
    EXTRA = '<div class="field" data-flow="rs10-rule"><label class="field__label">Currency and rate</label><div class="field__wrap"><select class="field__input field__input--select"><option selected>INR – Indian rupee</option><option>USD – ₹88.00</option><option>EUR – ₹96.00</option><option>GBP – ₹112.00</option><option>AED – ₹24.00</option><option>SGD – ₹65.00</option><option>AUD – ₹58.00</option></select></div></div><div class="field" data-flow="rs10-rule"><label class="field__label">Card last 4 digits and type</label><input class="field__input" inputmode="numeric" placeholder="4 digits · Visa, Mastercard, Amex, RuPay"></div>'
    s, n2 = re.subn(r'(<div class="field"[^>]*>\s*<label class="field__label"[^>]*>Transaction reference)', lambda m: EXTRA + m.group(1), s)
    wr(F, s)
    log["rs10"] = (n, n2)

# ---- RS-11 confirmations: hotel information block on every document
F = R + "rs-11-confirmation-and-voucher/index.html"
s = rd(F)
if not has(s, "rs11-info"):
    INFO = (
        '<dl class="s-kv" data-flow="rs11-info"><dt>Hotel</dt><dd>5 star · airport transfer on request ₹1,940 one way</dd>'
        "<dt>Getting here</dt><dd>Cochin International Airport (COK), 42 km, about 60 min. Directions: Bristow Road, Willingdon Island, next to the Cochin Port Trust office.</dd>"
        "<dt>Meals</dt><dd>Breakfast 06:30–10:30 · lunch 12:30–15:00 · dinner 19:00–23:00 · Travancore Restaurant</dd>"
        "<dt>Children and extra beds</dt><dd>Children 11 and under stay free with existing beds (max 2). Extra bed ₹1,500 / night.</dd>"
        "<dt>At the hotel</dt><dd>Free Wi-Fi · free parking, EV charging on request · non-smoking rooms, smoking in designated areas · pets not allowed</dd>"
        '<dt>Check in online</dt><dd>Save time with online check-in, the link comes with the pre-arrival message. Privacy notice: avivkochi.example/privacy</dd></dl>'
    )
    s, n = re.subn(r'(<p class="field__hint">Free cancellation[^<]*</p>\s*</div>)', lambda m: m.group(1)[:m.group(1).rfind("</div>")] + INFO + "</div>", s)
    # inclusions and add-ons line next to the rooms
    s, n2 = re.subn(r"(<dt>Rooms</dt>\s*<dd>[^<]*·\s*(Room with breakfast|Room only|Breakfast and dinner|All meals)</dd>)", lambda m: m.group(1) + "<dt>Inclusions</dt><dd>" + {"Room with breakfast": "Breakfast, Wi-Fi", "Room only": "Wi-Fi", "Breakfast and dinner": "Breakfast, dinner, Wi-Fi", "All meals": "Breakfast, lunch, dinner, Wi-Fi"}[m.group(2)] + " · add-ons on request: airport transfer, Ayurveda therapy session, extra bed</dd>", s)
    wr(F, s)
    log["rs11"] = (n, n2)

# ---- RS-12 cancellation: master reasons, refund number, template
F = R + "rs-12-cancellation/index.html"
s = rd(F)
if not has(s, "rs12-note"):
    s, n = re.subn(r"(Cancellation reason <span class=\"field__req\">\*</span></label><div class=\"field__wrap\"><select[^>]*>).*?(</select>)", lambda m: m.group(1) + "<option selected>Change of plans</option><option>Found a better price</option><option>Illness or emergency</option><option>Flight cancelled</option><option>Duplicate booking</option>" + m.group(2), s, flags=re.S)
    NOTE = '<p class="field__hint" data-flow="rs12-note">The note uses template CANCEL-EMAIL (Cancellation – Email). Any refund takes the next refund number RF-0012, reason Booking cancelled or Excess payment, on Payments &amp; Deposits (RS-10).</p>'
    s, n2 = re.subn(r"(<label[^>]*>(?:<input[^>]*>\s*)?(?:<span[^>]*></span>\s*)?Send the cancellation note[^<]*</label>)", lambda m: m.group(1) + NOTE, s)
    wr(F, s)
    log["rs12"] = (n, n2)

# ---- RS-13 no-show reason
F = R + "rs-13-no-show-and-reinstate/index.html"
s = rd(F)
if not has(s, "rs13-reason"):
    FLD = '<div class="field" data-flow="rs13-reason"><label class="field__label">No-show reason <span class="field__req">*</span></label><div class="field__wrap"><select class="field__input field__input--select"><option selected>Guest did not arrive</option></select></div><span class="field__hint">No-show cut-off 02:00 on the business date; late-arrival exception 4 hours (RSS-12)</span></div>'
    s, n = re.subn(r"(<button[^>]*>(?:\s*<svg.*?</svg>)?\s*Mark selected as no-show)", lambda m: FLD + m.group(1), s, count=1, flags=re.S)
    wr(F, s)
    log["rs13"] = n

# ---- RS-14 group: segment, source, children rule, extras
F = R + "rs-14-group-reservation/index.html"
s = rd(F)
if not has(s, "rs14-seg"):
    SEG = {"Wedding": "Wedding", "Conference": "Conference & events", "Corporate": "Corporate", "Leisure": "Leisure (FIT)"}

    def fn(m):
        ty = m.group(2)
        seg = next((v for k, v in SEG.items() if k.lower() in ty.lower()), "Conference & events")
        return m.group(0) + f'<dt data-flow="rs14-seg">Segment</dt><dd>{seg}</dd><dt>Children</dt><dd>11 and under free with existing beds (max 2 per room)</dd><dt>Extras available</dt><dd>' + ", ".join(a["n"] for a in ADDONS.values()) + "</dd>"

    s, n = re.subn(r"(<dt>Type</dt>\s*<dd>)([^<]*)</dd>", fn, s)
    wr(F, s)
    log["rs14"] = n

# ---- RS-18 guest profile: language, accessibility
F = R + "rs-18-guest-profile/index.html"
s = rd(F)
if not has(s, "rs18-lang"):
    s, n = re.subn(r"(<dt>Nationality</dt>\s*<dd>)(India)(</dd>)", lambda m: m.group(0) + '<dt data-flow="rs18-lang">Language</dt><dd>English, Malayalam</dd><dt>Access needs</dt><dd>None (accessible room on request)</dd>', s)
    s, n1 = re.subn(r"(<dt>Nationality</dt>\s*<dd>)(?!India)([^<]*)(</dd>)", lambda m: m.group(0) + '<dt data-flow="rs18-lang">Language</dt><dd>English</dd><dt>Access needs</dt><dd>None (accessible room on request)</dd>', s)
    FLD = '<label class="field" data-flow="rs18-lang"><span class="field__label">Language</span><select class="field__input field__input--select">' + options(LANGS) + "</select></label>"
    s, n2 = re.subn(r'(<div class="field"[^>]*>\s*<label class="field__label"[^>]*>VIP level)', lambda m: FLD + m.group(1), s, count=1)
    s = s.replace("ID proofs are scanned at check-in (Front Desk, next phase).", "ID proofs are scanned at check-in (FD-03).")
    wr(F, s)
    log["rs18"] = (n, n1, n2)

# ---- RS-02 enquiry: title, country, language, quote number
F = R + "rs-02-enquiry-entry/index.html"
s = rd(F)
if not has(s, "rs02-more"):
    FLD = '<div class="field" data-flow="rs02-more"><label class="field__label">Title</label><div class="field__wrap"><select class="field__input field__input--select">' + options(TITLES) + "</select></div></div>"
    s, n = re.subn(r'(<div class="field"><label class="field__label" for="[^"]*">First name <span class="field__req">\*</span></label>)', lambda m: FLD + m.group(1), s)
    F2 = '<div class="field" data-flow="rs02-more"><label class="field__label">Country</label><div class="field__wrap"><select class="field__input field__input--select"><option selected>India (+91)</option><option>United States (+1)</option><option>United Kingdom (+44)</option><option>United Arab Emirates (+971)</option><option>Germany (+49)</option><option>France (+33)</option><option>Australia (+61)</option><option>Singapore (+65)</option><option>Canada (+1)</option><option>Saudi Arabia (+966)</option><option>Qatar (+974)</option><option>Sri Lanka (+94)</option><option>Nepal (+977)</option><option>Netherlands (+31)</option><option>Italy (+39)</option><option>Russia (+7)</option><option>Japan (+81)</option><option>Switzerland (+41)</option><option>Sweden (+46)</option><option>Bangladesh (+880)</option></select></div></div><div class="field" data-flow="rs02-more"><label class="field__label">Language</label><div class="field__wrap"><select class="field__input field__input--select">' + options(LANGS) + "</select></div></div>"
    s, n2 = re.subn(r'(<div class="field" data-fw="s"><label class="field__label" for="[^"]*">Preferred contact</label>)', lambda m: F2 + m.group(1), s)
    q = [0]

    def qn(m):
        q[0] += 1
        return m.group(1) + f'<p class="field__hint" data-flow="rs02-more">Quote number QT-26-27-{q[0]:04d} is given when the quote is sent.</p>'

    s, n3 = re.subn(r'(<div class="modal[^"]*" id="RS-02a-[^"]*"[^>]*>.*?<div class="modal__body">)', qn, s, flags=re.S)
    wr(F, s)
    log["rs02"] = (n, n2, n3)

# ---- RS-23: who collects the payment, per channel
F = R + "rs-23-channel-booking-queue/index.html"
s = rd(F)
if not has(s, "rs23-coll"):
    NOTE = '<p class="field__hint" data-flow="rs23-coll">Who collects the payment comes from Sources, Segments &amp; Channels (RSS-15): the OTA collects prepaid and virtual-card bookings; the hotel collects Aviv app and website bookings.</p>'
    s, n = re.subn(r'(</caption><thead><tr><th scope="col">Channel</th><th scope="col">Rate rule</th>)', lambda m: m.group(1), s)
    i = s.find("Channel manager rate and the rate on each channel")
    j = s.rfind("<table", 0, i)
    s = s[:j] + NOTE + s[j:]
    wr(F, s)
    log["rs23"] = 1

# ---- RS-24: add-ons and special requests by department
F = R + "rs-24-service-view/index.html"
s = rd(F)
if not has(s, "rs24-addons"):
    QTY = dict(EXTRABED=3, BKFAST=83, TRANSFER=4, GALA=0, AYURSESS=2, SEAFOOD=5, EARLYCI=2, LATECO=3, CAKE=1)
    rows = "".join(
        f'<tr><td class="dt__td" data-label="Add-on" data-w2 data-t>{a["n"]}</td><td class="dt__td" data-label="Department" data-w2>{a["dept"]}</td><td class="dt__td" data-label="Outlet" data-w2>{a["outlet"]}</td><td class="dt__td" data-label="Charged" data-w2>{a["basis"]}</td><td class="dt__td" data-label="Posts to the bill" data-w2>{a["post"]}</td><td class="dt__td" data-label="Book ahead" data-w2>{(str(a["notice"]) + " hours") if a["notice"] else "–"}</td><td class="dt__td" data-label="Maximum per day" data-w2>{a["maxd"]}</td><td class="dt__td dt__td--right num" data-label="Booked today" data-w2>{QTY[c]}</td></tr>'
        for c, a in ADDONS.items()
    )
    req = [("Flowers in room", "Housekeeping", 2), ("Birthday / anniversary cake", "F&B", 1), ("Baby cot", "Housekeeping", 1), ("Airport pickup", "Transport", 4), ("Early check-in", "Front office", 2), ("Late check-out", "Front office", 3), ("High floor", "Front office", 5), ("Quiet room", "Front office", 3), ("Special diet", "F&B", 2), ("Honeymoon set-up", "Housekeeping", 1), ("Book Ayurveda session", "Spa", 2), ("Adjoining rooms", "Front office", 1)]
    rows2 = "".join(f'<tr><td class="dt__td" data-label="Special request" data-w2 data-t>{a}</td><td class="dt__td" data-label="Department notified" data-w2>{b}</td><td class="dt__td dt__td--right num" data-label="Open today" data-w2>{c}</td></tr>' for a, b, c in req)
    BLOCK = (
        '<section class="card" data-flow="rs24-addons" style="margin-top:16px"><h2 class="s-card-title">Add-ons and packages booked with rooms</h2><p class="field__hint">From Add-ons &amp; Packages (RSS-17). Package inclusions such as the daily Ayurveda therapy of PKG-AYUR appear here too.</p>'
        '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Add-ons booked</caption><thead><tr><th scope="col">Add-on</th><th scope="col">Department</th><th scope="col">Outlet</th><th scope="col">Charged</th><th scope="col">Posts to the bill</th><th scope="col">Book ahead</th><th scope="col">Maximum per day</th><th scope="col" class="dt__th--right">Booked today</th></tr></thead><tbody>'
        + rows
        + '</tbody></table></div></section><section class="card" data-flow="rs24-addons" style="margin-top:16px"><h2 class="s-card-title">Special requests by department</h2><p class="field__hint">From Special Request Codes (RSS-19); each request notifies its department.</p><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Special requests</caption><thead><tr><th scope="col">Special request</th><th scope="col">Department notified</th><th scope="col" class="dt__th--right">Open today</th></tr></thead><tbody>'
        + rows2
        + "</tbody></table></div></section>"
    )
    i = s.find('<div class="sv-grid-card">')
    end = close_of(s, i)
    s = s[:end] + BLOCK + s[end:]
    wr(F, s)
    log["rs24"] = 1

# ---- RS-25: upgrade reason on the allocate pop-up
F = R + "rs-25-room-allocation/index.html"
s = rd(F)
if not has(s, "rs25-up"):
    NOTE = '<label class="field" data-flow="rs25-up"><span class="field__label">Reason, if this is an upgrade</span><select class="field__input field__input--select"><option selected>Not an upgrade</option><option>VIP upgrade</option><option>Room type oversold</option></select></label>'
    s, n = re.subn(r'(<section class="ra-grp" data-t="GDLX">)', lambda m: NOTE + m.group(1), s, count=1)
    wr(F, s)
    log["rs25"] = n

# ---- RS-09 stale "next phase" text
F = R + "rs-09-room-assignment/index.html"
s = rd(F)
s2, n = re.subn(r"Check-in itself happens at the Front Desk – coming in the next phase\.?", 'Check-in itself happens at the Front Desk (<a href="/front-desk/fd-03-check-in/" data-leads-to="FD-03">Check-in</a>).', s)
if n:
    wr(F, s2)
log["rs09"] = n

print(log)

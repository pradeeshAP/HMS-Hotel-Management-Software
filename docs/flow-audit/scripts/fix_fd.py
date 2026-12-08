"""Front Desk: dead ends from rules-rss.txt, rules-ops.txt and the master-list check."""
from kit import *
import datetime as dt, json

FD = "front-desk/"
log = {}
MON = dict(Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Aug=8, Sep=9, Oct=10, Nov=11, Dec=12)
P = json.load(open(ROOT / "docs/flow-audit/pages.json", encoding="utf8"))
PG = {p["path"]: p for p in P}
ADDON_OPTS = "<option selected>No extra</option>" + "".join(f'<option>{a["n"]} · {a["basis"]}</option>' for a in ADDONS.values())


def sec(title, body, key):
    return f'<section class="fd-sec" data-flow="{key}"><h2 class="fd-sec__t">{title}</h2>{body}</section>'


def before_form_end(s, html_):
    return s.replace("</form>", html_ + "</form>")


def fd_form_blocks(s, html_):
    """insert html_ at the end of every form.fd-form"""
    out, pos, n = [], 0, 0
    for m in re.finditer(r'<form class="fd-form"', s):
        if m.start() < pos:
            continue
        end = close_of(s, m.start(), "form")
        blk = s[m.start():end]
        k = blk.rfind("</form>")
        # stay above the action bar when the form ends with one
        bar = blk.rfind('<div class="fd-actions', 0, k)
        if bar < 0:
            bar = blk.rfind('<footer', 0, k)
        at = bar if bar > 0 else k
        out.append(s[pos:m.start()] + blk[:at] + html_ + blk[at:])
        pos = end
        n += 1
    return "".join(out) + s[pos:], n


# ---- FD-01 home: house information (FDS-21)
F = FD + "fd-01-front-desk-home/index.html"
s = rd(F)
if not has(s, "fd01-house"):
    fv = {}
    for f in PG["front-desk-setup/fds-21-house-information/index.html"]["fields"]:
        fv[f["label"]] = f["value"]
    rows = "".join(f'<tr><td class="dt__td" data-label="Outlet" data-w2 data-t>{fv.get(f"Name row {i}", "")}</td><td class="dt__td" data-label="Location" data-w2>{fv.get(f"Location row {i}", "")}</td><td class="dt__td" data-label="Timings" data-w2>{fv.get(f"Timings row {i}", "")}</td><td class="dt__td" data-label="Extension" data-w2>{fv.get(f"Extension row {i}", "")}</td></tr>' for i in range(1, 8) if fv.get(f"Name row {i}"))
    cons = " · ".join(f'{fv.get(f"Contact row {i}")} {fv.get(f"Number row {i}")}' for i in range(1, 7) if fv.get(f"Contact row {i}"))
    H = (
        '<section class="card" data-flow="fd01-house" style="margin-top:16px"><h2 class="s-card-title">House information</h2>'
        f'<p class="field__hint">Guest Wi-Fi: {fv.get("Wi-Fi network name", "")} · Local information: {fv.get("Local information", "")[:120]} · Emergency contacts: {cons}. <a href="/front-desk-setup/fds-21-house-information/" data-leads-to="FDS-21">House information setup</a></p>'
        '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Outlets and timings</caption><thead><tr><th scope="col">Outlet</th><th scope="col">Location</th><th scope="col">Timings</th><th scope="col">Extension</th></tr></thead><tbody>'
        + rows
        + "</tbody></table></div></section>"
    )
    s = s.replace("</main>", H + "</main>", 1)
    wr(F, s)
    log["fd01"] = 1

# ---- FD-02 arrivals: late-arrival hold
F = FD + "fd-02-arrivals/index.html"
s = rd(F)
if not has(s, "fd02-late"):
    NOTE = '<p class="field__hint" data-flow="fd02-late">Late arrivals: rooms not guaranteed are held 4 hours after the given arrival time (late-arrival hold, RSS-14; late-arrival exception, RSS-12), then appear on the No-show list (RS-13).</p>'
    m = re.search(r'</header>', s[s.find('<main'):])
    i = s.find('<main') + m.end()
    s = s[:i] + NOTE + s[i:]
    wr(F, s)
    log["fd02"] = 1

# ---- FD-03 check-in
F = FD + "fd-03-check-in/index.html"
s = rd(F)
s, n = re.subn(r'(<select[^>]*name="title"[^>]*>.*?)(</select>)', lambda m: m.group(1) + ("" if "Prof" in m.group(1) else "<option>Prof</option><option>Capt</option><option>Mx</option>") + m.group(2), s, flags=re.S)
log["fd03 titles"] = n
wr(F, s)
F = FD + "fd-03-check-in/step-4-room-rate.html"
s = rd(F)
if not has(s, "fd03-extras"):
    B = (
        '<p class="field__hint">Extra bed allowed on this room type, max 1 per room, ₹1,500 / night (RSS-03, RSS-14). Extra adult ₹1,800 / night (RSS-07). Children 11 and under free with existing beds. Maximum guests per room is enforced (FDS-04).</p><div class="s-grid3">'
        '<div class="field"><label class="field__label">Extra beds</label><input class="field__input num" type="number" min="0" max="1" value="0"></div>'
        '<div class="field"><label class="field__label">Extra adults</label><input class="field__input num" type="number" min="0" value="0"></div>'
        f'<div class="field"><label class="field__label">Add an extra</label><div class="field__wrap"><select class="field__input field__input--select">{ADDON_OPTS}</select></div></div></div>'
    )
    s, n = fd_form_blocks(s, sec("Extra bed, extra guests and add-ons", B, "fd03-extras"))
    wr(F, s)
    log["fd03 extras"] = n
F = FD + "fd-03-check-in/step-7-key-finish.html"
s = rd(F)
if not has(s, "fd03-key"):
    B = '<p class="field__hint">Door lock ID comes from the room record (RSS-04), e.g. LK-101; the lock system and key limits come from Door Lock &amp; Key Settings (FDS-15).</p><label class="check"><input class="check__input" type="checkbox"><span class="check__box"></span>Issue a mobile key</label>'
    s, n = fd_form_blocks(s, sec("Door lock and mobile key", B, "fd03-key"))
    wr(F, s)
    log["fd03 key"] = n

# ---- FD-04 walk-in
F = FD + "fd-04-walk-in-check-in/index.html"
s = rd(F)
if not has(s, "fd04-rules"):
    s = s.replace('<option value="Rack rate">Rack rate</option>', '<option value="BAR-EP">BAR-EP · room only</option><option value="BAR-MAP">BAR-MAP · breakfast and dinner</option><option value="BAR-AP">BAR-AP · all meals</option><option value="CLUB">CLUB · member rate</option><option value="AGENT">AGENT · travel agent net rate</option><option value="COMP">COMP · complimentary</option>')
    B = (
        '<p class="field__hint">Minimum age of the primary guest 18 (FDS-04). Maximum 4 guests per room, 5 in the Premium Suite. Children 11 and under free with existing beds, max 2. Deposit for a walk-in: first night plus incidental deposit ₹1,000 per night.</p><div class="s-grid3">'
        '<div class="field"><label class="field__label">Kind of stay</label><div class="field__wrap"><select class="field__input field__input--select"><option selected>Overnight</option><option>Day use (09:00–18:00)</option></select></div><span class="field__hint">Day-use window from FDS-04; posts charge code DUSE</span></div>'
        f'<div class="field"><label class="field__label">Add an extra</label><div class="field__wrap"><select class="field__input field__input--select">{ADDON_OPTS}</select></div></div></div>'
    )
    s, n = fd_form_blocks(s, sec("Stay rules and extras", B, "fd04-rules"))
    wr(F, s)
    log["fd04"] = n
F = FD + "fd-04-walk-in-check-in/step-2-guest.html"
s = rd(F)
if not has(s, "fd04-id"):
    s = re.sub(r'<option value="FIT" selected>FIT</option>', '<option value="LEISURE" selected>Leisure (FIT)</option><option>Conference &amp; events</option><option>Wedding</option><option>Travel agent</option><option>Online travel agency</option><option>Club member</option><option>Long stay</option><option>Complimentary</option>', s)
    s = re.sub(r'(<select[^>]*name="title"[^>]*>)(.*?)(</select>)', lambda m: m.group(1) + options(TITLES) + m.group(3), s, flags=re.S)
    B = (
        '<div class="s-grid3"><div class="field"><label class="field__label">ID type *</label><div class="field__wrap"><select class="field__input field__input--select"><option>Passport</option><option selected>Aadhaar (masked)</option><option>Driving licence</option><option>Voter ID</option><option>PAN card</option><option>OCI card</option><option>Government employee ID</option><option>Other photo ID</option></select></div></div>'
        '<div class="field"><label class="field__label">ID number *</label><input class="field__input" placeholder="Stored masked (FDS-06)"></div>'
        '<div class="field"><label class="field__label">Scan with</label><div class="field__wrap"><select class="field__input field__input--select"><option selected>ID scanner – Front Desk 1</option><option>Passport (MRZ) reader</option><option>Webcam</option></select></div><span class="field__hint">Devices come from FDS-16</span></div></div>'
    )
    s, n = fd_form_blocks(s, sec("ID document", B, "fd04-id"))
    wr(F, s)
    log["fd04b"] = n

# ---- FD-06 legend: pickup status
F = FD + "fd-06-room-board/index.html"
s = rd(F)
if not has(s, "fd06-pick"):
    s, n = re.subn(r'(<ul class="rb-legend__list">)', r'\1<li data-flow="fd06-pick"><span class="pill hk-pill">PU Pickup / touch-up (if switched on in HKS-02)</span></li>', s, count=1)
    wr(F, s)
    log["fd06"] = n

# ---- FD-07 in-house: segment in the rate cell, master reasons on rate change
seg = {}
for p in P:
    if p["screen"].startswith("rs-07"):
        for m in re.finditer(r"(FK\d{5})", p["text"][:400]):
            seg.setdefault(m.group(1), None)
s7 = rd("reservation/rs-07-reservation-details/index.html")
for m in re.finditer(r'id="(?:[^"]*)(FK\d{5})"', s7):
    pass
# booking → segment read straight from RS-07 variants
for blk in re.finditer(r'class="variant v-(FK\d{5})[^"]*".*?<dt>Segment</dt>\s*<dd>([^<]*)</dd>', s7, re.S):
    seg[blk.group(1)] = blk.group(2)
F = FD + "fd-07-in-house-guests/index.html"
s = rd(F)
if not has(s, "fd07-seg"):
    def fn(m):
        row = m.group(0)
        b = re.search(r"FK\d{5}", row)
        sg = seg.get(b.group(0)) if b else None
        sg = sg or "Leisure (FIT)"
        return re.sub(r'(data-label="Rate / plan"[^>]*>)', lambda x: x.group(1) + f'<span class="fd-sub" data-flow="fd07-seg">Segment: {sg}</span> ', row, count=1)

    s, n = re.subn(r"<tr\b[^>]*>(?:(?!</tr>).)*data-label=\"Rate / plan\".*?</tr>", fn, s, flags=re.S)
    s, n2 = re.subn(r'(New rate plan <span[^>]*>\*</span></label>.*?<select[^>]*>)(.*?)(</select>)', lambda m: m.group(1) + m.group(2) + "".join(f"<option>{c}</option>" for c in ("BAR-EP", "BAR-MAP", "BAR-AP", "ADV15", "AGENT", "GROUP", "PKG-AYUR", "COMP")) + m.group(3), s, flags=re.S)
    s, n3 = re.subn(r'(<select[^>]*>\s*<option[^>]*>Choose…</option>\s*<option[^>]*>CORPRATE[^<]*</option>.*?)(</select>)', lambda m: m.group(1) + "<option>Loyal guest (discount)</option><option>Price match (discount)</option><option>Service recovery (discount)</option><option>Rate correction</option><option>Negotiated rate</option>" + m.group(2), s, flags=re.S)
    wr(F, s)
    log["fd07"] = (n, n2, n3)

# ---- FD-08 folio: meal plan in the header, currency master
F = FD + "fd-08-guest-folio/index.html"
s = rd(F)
if not has(s, "fd08-meal"):
    # the meal plan comes from the rate plan of the stay
    s, n = re.subn(r"(<div><dt>Rate plan</dt><dd>)([^<]*)(</dd></div>)", lambda m: m.group(0) + '<div data-flow="fd08-meal"><dt>Meal plan</dt><dd>' + (re.search(r"\b(EP|CP|MAP|AP)\b", m.group(2)).group(1) if re.search(r"\b(EP|CP|MAP|AP)\b", m.group(2)) else "CP") + "</dd></div>", s)
    s, n2 = re.subn(r"<option[^>]*>SAR[^<]*</option>", '<option value="SGD">SGD</option><option value="AUD">AUD</option>', s)
    wr(F, s)
    log["fd08"] = (n, n2)

# ---- FD-09 connecting rooms
F = FD + "fd-09-room-move/index.html"
s = rd(F)
if not has(s, "fd09-conn"):
    NOTE = '<p class="field__hint" data-flow="fd09-conn">Connecting rooms come from the room record (RSS-04). When the guest needs connecting or adjoining rooms, choose a room shown with a connecting door.</p>'
    s, n = re.subn(r"(<h2 class=\"fd-sec__t\">Available rooms</h2>)", lambda m: m.group(1) + NOTE, s)
    wr(F, s)
    log["fd09"] = n

# ---- FD-10: rate of each date, longest stay (was one flat rate)
F = FD + "fd-10-extend-shorten-stay/index.html"
s = rd(F)
if not has(s, "fd10-nights"):
    def table(ty, dep):
        base = TYPES[ty]["rate"]
        rows = ""
        d = dep
        for i in range(3):
            we = d.weekday() in (4, 5)
            r = round(base * (1.10 if we else 1))
            gst = round(r * 0.18)
            sp = special(d)[0]
            rows += f'<tr><td class="dt__td" data-label="Night" data-w2 data-t>+{i + 1} · {d.strftime("%a")} {d.day} {d.strftime("%b")}</td><td class="dt__td" data-label="Season" data-w2>{season(d)}{" · " + sp if sp else ""}</td><td class="dt__td dt__td--right num" data-label="Loaded rate" data-w2>₹{r:,}{" (Fri / Sat +10%)" if we else ""}</td><td class="dt__td dt__td--right num" data-label="GST" data-w2>₹{gst:,}</td><td class="dt__td" data-label="Discount" data-w2><input class="field__input num" type="number" value="0" min="0" aria-label="Discount %, night {i + 1}"></td></tr>'
            d += dt.timedelta(days=1)
        return (
            '<section class="fd-sec" data-flow="fd10-nights"><h2 class="fd-sec__t">Rate for each extra night</h2><p class="field__hint">Each extra night takes the rate loaded for its own date (RSS-08), the same as Modify Reservation (RS-08). Longest stay 30 nights (RSS-14). New dates are checked against stop-sell and closed dates (RSS-10). A discount above your limit goes for approval.</p>'
            '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Rate for each extra night</caption><thead><tr><th scope="col">Night</th><th scope="col">Season</th><th scope="col" class="dt__th--right">Loaded rate</th><th scope="col" class="dt__th--right">GST 18%</th><th scope="col">Discount %</th></tr></thead><tbody>'
            + rows
            + "</tbody></table></div></section>"
        )

    out, pos, n = [], 0, 0
    for m in re.finditer(r'<form class="fd-form" action="/front-desk/fd-07-in-house-guests/#ext-[^"]*"', s):
        head = s[max(0, m.start() - 1800):m.start()]
        ty = re.findall(r"× (GDLX|PDLX|DLXS|PRMS)", head)
        st = re.findall(r"<dt>Stay</dt><dd>\d{1,2} \w{3} → (\d{1,2}) (\w{3})", head)
        if not st:
            continue
        d = dt.date(2026, MON[st[-1][1]], int(st[-1][0]))
        i = s.find('<section class="fd-sec">', m.start())
        e = close_of(s, i, "section")
        out.append(s[pos:e] + table(ty[-1] if ty else "GDLX", d))
        pos = e
        n += 1
    s = "".join(out) + s[pos:]
    wr(F, s)
    log["fd10"] = n

# ---- FD-17 credit limit behaviour (FNS-03)
F = FD + "fd-17-company-billing-city-ledger-transfer/index.html"
s = rd(F)
if not has(s, "fd17-cr"):
    NOTE = '<p class="field__hint" data-flow="fd17-cr">Credit control (FNS-03): above 90% of the limit the desk gets a warning; above the limit the transfer is blocked until Finance releases the hold (FN-02).</p>'
    i = s.find("<main")
    m = re.search(r"</header>", s[i:])
    k = i + m.end()
    s = s[:k] + NOTE + s[k:]
    wr(F, s)
    log["fd17"] = 1

# ---- FD-23: categories of the shared register (LFS-02)
F = FD + "fd-23-lost-found/index.html"
s = rd(F)
if "Electronics</option>" not in s:
    s, n = re.subn(r"(<select class=\"hf-f__c\" name=\"category\"><option>All categories</option>)(.*?)(</select>)", lambda m: m.group(1) + "".join(f"<option>{c}</option>" for c in ("Electronics", "Mobile phone", "Jewellery", "Watch", "Cash", "Cards / documents", "Passport / ID", "Clothing", "Bag / luggage", "Spectacles", "Medicines", "Toys", "Perishable", "Other")) + m.group(3), s)
    wr(F, s)
    log["fd23"] = n

# ---- FD-30 concierge: airport facts (RSS-02)
F = FD + "fd-30-concierge-services/index.html"
s = rd(F)
if not has(s, "fd30-air"):
    NOTE = '<p class="field__hint" data-flow="fd30-air">Nearest airport (RSS-02): Cochin International Airport (COK), 42 km, transfer time about 60 min. Railway: Ernakulam Junction, 8 km. Guest prices by car type come from FDS-26.</p>'
    i = s.find("<main")
    m = re.search(r"</header>", s[i:])
    k = i + m.end()
    s = s[:k] + NOTE + s[k:]
    wr(F, s)
    log["fd30"] = 1

# ---- FD-34: post-stay charges (FDS-04)
F = FD + "fd-34-folio-history-tracking/index.html"
s = rd(F)
if not has(s, "fd34-post"):
    NOTE = '<p class="field__hint" data-flow="fd34-post">Post-stay charges and late charges may be added within the days allowed in Check-in &amp; Check-out Rules (FDS-04) by re-opening the bill; the credit-note limit applies.</p>'
    i = s.find("<main")
    m = re.search(r"</header>", s[i:])
    k = i + m.end()
    s = s[:k] + NOTE + s[k:]
    wr(F, s)
    log["fd34"] = 1

# ---- FD-38: language beside the template
F = FD + "fd-38-guest-communication/index.html"
s = rd(F)
if not has(s, "fd38-lang"):
    FLD = '<div class="field" data-fw="s" data-flow="fd38-lang"><label class="field__label">Language</label><div class="field__wrap"><select class="field__input field__input--select"><option selected>English</option><option>Malayalam</option><option>Hindi</option></select></div></div>'
    s, n = re.subn(r'(<div class="field" data-fw="s"><label class="field__label" for="[^"]*">Template <span)', lambda m: FLD + m.group(1), s)
    wr(F, s)
    log["fd38"] = n

# ---- outputs
F = FD + "fd-o01-registration-card/index.html"
s = rd(F)
if not has(s, "fdo01"):
    s, n = re.subn(r"(<h2>House rules</h2><p class=\"paper__small\">)", r'\1<span data-flow="fdo01">Pets are not allowed. Parking is free; please give your vehicle number at the desk. Guest Wi-Fi is free. </span>', s)
    s, n2 = re.subn(r"(<h2>Consent</h2>)", r'<p class="paper__small" data-flow="fdo01">Guest photo: taken at check-in when the setting is on (FDS-05).</p>\1', s)
    wr(F, s)
    log["fdo01"] = (n, n2)
F = FD + "fd-o02-guest-bill/index.html"
s = rd(F)
if not has(s, "fdo02"):
    s, n = re.subn(r"<th class=\"num\">Win\.</th>", '<th class="num" data-flow="fdo02" title="Bill window (FDS-10)">Window</th>', s)
    wr(F, s)
    log["fdo02"] = n
F = FD + "fd-o03-gst-tax-invoice/index.html"
s = rd(F)
if not has(s, "fdo03"):
    s, n = re.subn(r"(Tax payable on reverse charge: <strong>No</strong>\. Place of supply: [^<]*</p>)", lambda m: m.group(1) + '<p class="paper__small" data-flow="fdo03">Declaration and terms (FDS-11): we declare that this invoice shows the actual price of the services described and that all particulars are true and correct.</p>', s)
    wr(F, s)
    log["fdo03"] = n
F = FD + "fd-o10-guest-messages/index.html"
s = rd(F)
if not has(s, "fdo10"):
    NOTE = '<section class="card" data-flow="fdo10" style="margin-top:16px"><h2 class="s-card-title">Pre-arrival message</h2><p class="field__hint">Template PREARR-WA (RSS-21). Check-in 15:00 · Directions: Bristow Road, Willingdon Island, next to the Cochin Port Trust office · Cochin International Airport (COK) 42 km · Guest Wi-Fi: see the welcome message · online check-in link.</p></section>'
    s = s.replace("</main>", NOTE + "</main>", 1)
    wr(F, s)
    log["fdo10"] = 1
F = FD + "fd-o17-cash-handover-slip/index.html"
s = rd(F)
if not has(s, "fdo17"):
    NOTE = '<p class="field__hint" data-flow="fdo17">Counter and shift come from Cashier Counters &amp; Shifts (FDS-13): Front Desk 1 · Morning shift.</p>'
    i = s.find("<main")
    m = re.search(r"</header>", s[i:])
    k = i + m.end()
    s = s[:k] + NOTE + s[k:]
    wr(F, s)
    log["fdo17"] = 1
print(log)

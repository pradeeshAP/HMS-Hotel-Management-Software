"""Second pass, all modules: real columns, fields and rows; print documents get their lines; last duplicate settings locked."""
from kit import *
import glob, json, subprocess

log = {}
P = json.load(open(ROOT / "docs/flow-audit/pages.json", encoding="utf8"))
VEND = {}
for p in P:
    if p["code"] == "PRS-01":
        for r in p["tables"][0]["cells"]:
            nm = re.sub(r"\s+(MSME|V-\d).*", "", r[0]).strip()
            gst = re.search(r"\b\d{2}[A-Z0-9]{13}\b", r[1])
            bank = r[4] if len(r) > 4 else ""
            VEND[nm] = dict(gst=gst.group(0) if gst else "Not registered", msme="MSME" in r[0], bank=bank)
        break


def vend(text):
    t = text.lower()
    for k, v in VEND.items():
        if k.lower()[:14] in t:
            return v
    return None


def add_column(page, table_no, after_header, new_header, fn, key):
    """new th after the named column and a td in each body row; fn(rowhtml, index) gives the value"""
    s = rd(page)
    if has(s, key):
        return 0
    i = s.find("<main")
    tables = list(re.finditer(r"<table\b", s[i:]))
    st = i + tables[table_no].start()
    en = close_of(s, st, "table")
    t = s[st:en]
    head = re.search(r"<thead.*?</thead>", t, re.S)
    ths = list(re.finditer(r"<th\b.*?</th>", head.group(0), re.S))
    idx = next(k for k, m in enumerate(ths) if re.sub(r"<[^>]+>|\s+", " ", m.group(0)).find(after_header) >= 0)
    h = head.group(0)
    a = ths[idx].end()
    h2 = h[:a] + f'<th scope="col" data-flow="{key}">{new_header}</th>' + h[a:]
    body = t[head.end():]
    cnt = [0]

    def row(m):
        r = m.group(0)
        tds = list(re.finditer(r"<t[dh]\b.*?</t[dh]>", r, re.S))
        if len(tds) <= idx or "colspan" in r:
            return r
        cnt[0] += 1
        e = tds[idx].end()
        return r[:e] + f'<td class="dt__td" data-label="{new_header}" data-w2>{fn(r, cnt[0])}</td>' + r[e:]

    body = re.sub(r"<tr\b.*?</tr>", row, body, flags=re.S)
    s = s[:st] + t[: head.start()] + h2 + body + s[en:]
    wr(page, s)
    log[key] = cnt[0]
    return cnt[0]


def note(page, key, html_, cls="field__hint"):
    s = rd(page)
    if has(s, key):
        return
    i = s.find("<main")
    m = re.search(r"</header>", s[i:])
    k = i + m.end() if m else s.find(">", i) + 1
    wr(page, s[:k] + f'<p class="{cls}" data-flow="{key}">{html_}</p>' + s[k:])


def refresh(page):
    for tool in ("add-table-sort.py", "add-mobile-cards.py"):
        subprocess.run(["python", str(ROOT / "tools" / tool), page, "--refresh"], cwd=ROOT, capture_output=True)


# ---- columns
PG = "receivables-payables-and-banking/fn-05-bill-passing/index.html"
if add_column(PG, 0, "Vendor and PO", "Vendor GSTIN", lambda r, n: (vend(r) or dict(gst="–"))["gst"], "fn05-col"):
    s = rd(PG)
    s = re.sub(r'<p class="field__hint" data-flow="fn05-gst">.*?</p>', "", s, flags=re.S)
    wr(PG, s)
    refresh(PG)
PG = "receivables-payables-and-banking/fn-06-payments/index.html"
if add_column(PG, 0, "Vendor", "Bank · IFSC", lambda r, n: (vend(r) or dict(bank="–"))["bank"][:40] or "–", "fn06-col"):
    refresh(PG)
PG = "receivables-payables-and-banking/fn-09-ageing/index.html"
if add_column(PG, 1, "Vendor", "MSME", lambda r, n: "Yes – pay in 45 days" if (vend(r) or dict(msme=False))["msme"] else "No", "fn09-col"):
    s = rd(PG)
    s = re.sub(r'<p class="field__hint" data-flow="fn09-ms">.*?</p>', "", s, flags=re.S)
    wr(PG, s)
    refresh(PG)
PG = "reservation/rs-03-enquiry-list/index.html"
if add_column(PG, 0, "Quote", "Quote no.", lambda r, n: f"QT-26-27-{n:04d}" if "₹" in r else "–", "rs03-col"):
    s = rd(PG)
    s = re.sub(r'<p class="field__hint" data-flow="rs03-qt">.*?</p>', "", s, flags=re.S)
    wr(PG, s)
    refresh(PG)

# ---- MT-07 critical assets (MTS-06)
PG = "engineering-and-maintenance/mt-07-asset-register/index.html"
s = rd(PG)
if not has(s, "mt07-crit"):
    def crit(m):
        r = m.group(0)
        if re.search(r"DG set|Transformer|Main LT|Lift \d|Fire|UPS", r):
            return re.sub(r'(data-label="Condition"[^>]*>)', r'\1<span class="pill pill--dirty" data-flow="mt07-crit">Critical</span> ', r, count=1)
        return r

    s = re.sub(r"<tr\b.*?</tr>", crit, s, flags=re.S)
    wr(PG, s)

# ---- RV-10 group wash field
PG = "revenue-management/rv-10-group-evaluation/index.html"
s = rd(PG)
if not has(s, "rv10-f"):
    FLD = '<div class="field" data-flow="rv10-f"><label class="field__label" for="g-wash">Group wash (RVS-06)</label><div class="field__wrap"><select class="field__input field__input--select" id="g-wash"><option>Corporate group</option><option>Leisure group</option><option>MICE</option><option>Wedding</option></select></div><span class="field__hint">The wash % of this group type is taken off the block first</span></div>'
    s = re.sub(r'(<div class="field"><label class="field__label" for="g-g">)', lambda m: FLD + m.group(1), s, count=1)
    s = re.sub(r'<p class="field__hint" data-flow="rv10-wash">.*?</p>', "", s, flags=re.S)
    wr(PG, s)

# ---- HR: real holidays
H = [("25-12-2026", "Christmas", "Festival"), ("01-01-2027", "New Year's Day", "Festival"), ("26-01-2027", "Republic Day", "National"), ("06-04-2027", "Easter Monday", "Optional")]
rows = "".join(f'<tr><td class="dt__td" data-label="Date" data-w2 data-t>{a}</td><td class="dt__td" data-label="Holiday" data-w2>{b}</td><td class="dt__td" data-label="Type" data-w2>{c}</td></tr>' for a, b, c in H)
TBL = f'<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Holidays</caption><thead><tr><th scope="col">Date</th><th scope="col">Holiday</th><th scope="col">Type</th></tr></thead><tbody>{rows}</tbody></table></div>'
for PG, key, txt in (("hr-and-payroll/hr-05-duty-roster/index.html", "hr05-tbl", "Coming holidays (HRS-06), shown as HOL on the roster"), ("hr-and-payroll/hr-06-attendance/index.html", "hr06-tbl", "Coming holidays (HRS-06), shown as HOL in attendance"), ("hr-and-payroll/hr-11-employee-self-service/index.html", "hr11-tbl", "Holiday list (HRS-06)")):
    s = rd(PG)
    if not has(s, key):
        s = re.sub(r"Next holidays: Diwali 8 Nov, Christmas 25 Dec\.", "", s)
        wr(PG, s.replace("</main>", f'<section class="card" data-flow="{key}" style="margin-top:16px"><h2 class="s-card-title">{txt}</h2>{TBL}</section></main>', 1))
note("hr-and-payroll/hr-09-payroll-run/index.html", "hr09-enc", "Leave encashment comes from the leave rules of HRS-06 (encashable leave types) and pays on component LENC.")
note("hr-and-payroll/hr-11-employee-self-service/index.html", "hr11-reg", "Income tax regime: default New regime, the employee may choose in the declaration window (HRS-04).")

# ---- KT-02: modifiers on the ticket lines
PG = "kitchen-display/kt-02-station-display/index.html"
s = rd(PG)
if not has(s, "kt02-m"):
    def mod(m):
        it = m.group(1)
        if re.search(r"omelette", it, re.I):
            t = "Egg style: Masala"
        elif re.search(r"coffee|tea", it, re.I):
            t = "Milk: Regular"
        elif re.search(r"chicken|beef|prawn|fish|karimeen|paneer|stew|curry", it, re.I):
            t = "Spice level: Medium"
        else:
            return m.group(0)
        return m.group(0) + f'<small class="fd-sub" data-flow="kt02-m">{t}</small>'

    s, n = re.subn(r"<b>(\d+ × [^<]+)</b>", mod, s)
    s = re.sub(r'<p class="field__hint" data-flow="kt02-mod">.*?</p>', "", s, flags=re.S)
    wr(PG, s)
    log["kt02"] = n

# ---- dropdown values in the last places
def add_opt(pat, label_rx, adds):
    for f in glob.glob(str(ROOT / pat)):
        s = pathlib.Path(f).read_text(encoding="utf-8")
        s2, n = re.subn(rf'({label_rx}(?:(?!</select>).)*?<select[^>]*>(?:(?!</select>).)*?)(</select>)', lambda m: m.group(1) + "".join(f"<option>{a}</option>" for a in adds if a not in m.group(1)) + m.group(2), s, flags=re.S)
        if s2 != s:
            pathlib.Path(f).write_text(s2, encoding="utf-8", newline="")


add_opt("banquets-and-events/bq-08*/index.html", r">Line(?: <span[^>]*>\*</span>)?\s*</label>", ["Outside vendor fee"])
add_opt("front-desk/fd-30*/index.html", r"hf-f__l\">\s*Service\s*</span>", ["Restaurant reservation", "Car rental / self-drive"])
add_opt("laundry/la-03*/*.html", r"Service for Shirt", [])

# ---- print documents and registers: the line that was missing
LINES = [
    ("restaurant-pos/rt-o01-kot-bot/index.html", "rto01-pr", "Prints to the kitchen or bar printer of the station; backup printer from RTS-07 if it fails."),
    ("housekeeping/hk-05-task-sheets/index.html", "hk05-pr", "Rooms are listed by task priority from HKS-05: departures with arrivals first."),
    ("housekeeping/hk-16-deep-cleaning-and-projects/index.html", "hk16-ch", "Chemicals and equipment for each job come from Deep Cleaning Rotation (HKS-06)."),
    ("housekeeping/hk-23-vip-and-special-preparations/index.html", "hk23-q", "Items and quantity per room for each VIP level come from Room Standards (HKS-09)."),
    ("housekeeping/hk-06-task-sheet-detail/index.html", "hk06-qr", "If the phone app setting is on, the attendant scans the room QR code to start (HKS-14)."),
    ("minibar/mb-02-room-minibar-status/index.html", "mb02-sh", "Each item has a shelf position and par from its layout (MBS-03); see the layout chart."),
    ("linen-and-amenities/ln-08-store-requisitions/index.html", "ln08-p", "Requested in the pack size of the item (LNS-03, STS-03)."),
    ("linen-and-amenities/ln-04-amenity-issues/index.html", "ln04-p", "Issued in nos; stores issue by pack size (LNS-03)."),
    ("linen-and-amenities/ln-07-par-monitor/index.html", "ln07-p", "Hotel par = par per room for GDLX, PDLX, DLXS and PRMS × rooms × hotel multiplier (LNS-05)."),
    ("lost-and-found/lf-o02-claim-release-slip/index.html", "lfo02-t", "Released to a third party: authorisation letter and ID of the person collecting are needed (LFS-05)."),
    ("restaurant-pos/rt-03-order-entry/index.html", "rt03-sp", "Spice level, cooking level and other choices open when the item has a modifier group (RTS-04)."),
    ("banquets-and-events/bq-o01-proposal-quotation/index.html", "bqo01-a", "Venue details from Venues &amp; Set-ups (BQS-01): area in sq ft, floor and capacity by set-up."),
    ("banquets-and-events/bq-06-banquet-event-orders/index.html", "bq06-m", "Music cut-off from Policies (BQS-05) applies to every event."),
    ("stores-and-inventory/st-03-goods-received-note/index.html", "st03-c", "Received in the purchase unit; stock is added in the stock unit using the conversion of the item (STS-01, STS-03), for example 1 case = 24 bottle."),
    ("stores-and-inventory/st-06-stock-on-hand-and-ledger/index.html", "st06-l", "Reorder level, par and lead time (days) come from Reorder &amp; Par Levels (STS-05)."),
    ("receivables-payables-and-banking/fn-o04-payment-advice/index.html", "fno04-b", "Paid by bank transfer to the account and IFSC on the vendor master (PRS-01)."),
    ("tax-and-compliance/tx-04-gstr-1-and-gstr-3b/index.html", "tx04-r", "Registration: Regular, GSTIN 32AACCE1226H1Z9 (TXS-01). Cess: none on the classes in use (TXS-02)."),
    ("tax-and-compliance/tx-02-gst-outward-register/index.html", "tx02-c", "Cess column of Tax Classes (TXS-02) is nil on all classes in use."),
    ("tax-and-compliance/tx-07-tds-deducted-and-challans/index.html", "tx07-t", "Rate and threshold of each section come from TDS &amp; TCS Sections (TXS-06); deducted when the vendor crosses the threshold."),
    ("tax-and-compliance/tx-01-tax-dashboard/index.html", "tx01-c", "Yearly returns from the calendar (TXS-07): GSTR-9 and GSTR-9C."),
    ("analytics-and-reports/an-o01-flash-report/index.html", "ano01-c", "Confidential. For management use only (ANS-04)."),
    ("analytics-and-reports/an-02-report-viewer/index.html", "an02-c", "Exports carry the header, footer and confidentiality note of Layouts &amp; Branding (ANS-04)."),
    ("owner-app-and-multi-property/ow-08-portfolio-view/index.html", "ow08-e", "Group totals eliminate inter-company items and are shown in INR, as set in Sharing &amp; Consolidation (OWS-05)."),
    ("owner-app-and-multi-property/ow-09-group-reports/index.html", "ow09-e", "Group totals eliminate inter-company items (OWS-05)."),
    ("property-administration/ad-o01-property-profile/index.html", "ado01-l", "Language and number format from Property Parameters (AD-03); number series from AD-06."),
]
for pg, key, txt in LINES:
    c = list((ROOT / pg.rsplit("/", 2)[0]).glob(pg.split("/")[1].split("-")[0] + "-" + pg.split("/")[1].split("-")[1] + "-*/index.html"))
    if c:
        note(c[0].relative_to(ROOT).as_posix(), key, txt)
    else:
        log["no page " + pg] = 1

# ---- last duplicate settings
PG = "setup/rss-07-rate-plans/index.html"
s = rd(PG)
if "owner-eb" not in s:
    s, n = re.subn(r'(Extra bed / night</label>\s*<div class="field__wrap[^"]*">\s*(?:<span[^>]*>[^<]*</span>\s*)?<input\b)([^>]*>)(\s*</div>)', r'\1 readonly\2\3<span class="field__hint" data-flow="owner-eb">Set in Reservation Parameters (RSS-14). <a href="/setup/rss-14-reservation-parameters/" data-leads-to="RSS-14">Change it there</a></span>', s)
    wr(PG, s)
    log["rss07 eb"] = n
PG = "revenue-management-setup/rvs-06-forecast-and-overbooking/index.html"
s = rd(PG)
if "owner-ob" not in s:
    s, n = re.subn(r"(Overbooking without approval[^<]*(?:<[^>]*>[^<]*){0,4}?</label>(?:(?!<input).){0,200}<input\b)([^>]*>)", r'\1 readonly\2<span class="field__hint" data-flow="owner-ob">Set in Inventory &amp; Overbooking (RSS-11). <a href="/setup/rss-11-inventory-and-overbooking/" data-leads-to="RSS-11">Change it there</a></span>', s, flags=re.S)
    wr(PG, s)
    log["rvs06 ob"] = n
c = list((ROOT / "property-administration/ad-02-property-form").glob("p-z*k*.html"))
for f in c:
    r = f.relative_to(ROOT).as_posix()
    note(r, "own-ad02", 'The Aviv Kochi: this form creates the property. Afterwards its name, address and contacts are kept on Hotel Details (<a href="/setup/rss-02-hotel-details/" data-leads-to="RSS-02">RSS-02</a>).', "s-note")
# role name in access management: one name for one role
for f in (ROOT / "user-and-access-management").rglob("*.html"):
    t = f.read_text(encoding="utf-8")
    t2 = re.sub(r">Accountant<", ">Accounts Executive<", t)
    if t2 != t:
        f.write_text(t2, encoding="utf-8", newline="")
print(log)

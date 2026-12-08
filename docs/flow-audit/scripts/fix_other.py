"""Stale placeholder links, remaining setup→screen dead ends in the other modules, master lists, options with no setup source."""
from kit import *
import datetime as dt
import glob, json

log = {}


def note(page, key, html_, cls="field__hint"):
    if not (ROOT / page).exists():
        log["MISSING " + page] = 1
        return
    s = rd(page)
    if has(s, key):
        return
    i = s.find("<main")
    m = re.search(r"</header>", s[i:])
    k = i + m.end() if m else i + s[i:].find(">") + 1
    s = s[:k] + f'<p class="{cls}" data-flow="{key}">{html_}</p>' + s[k:]
    wr(page, s)


def pages(folder):
    return [p.relative_to(ROOT).as_posix() for p in (ROOT / folder).glob("*.html")]


def sub_all(folder, rx, rep, flags=0):
    t = 0
    for p in pages(folder):
        s = rd(p)
        s2, n = re.subn(rx, rep, s, flags=flags)
        if n:
            wr(p, s2)
            t += n
    log[folder.split("/")[-1][:12] + ":" + rx[:22]] = t


# ---- 1 stale placeholder links
def link_fix(p):
    s = rd(p)
    o = s

    def code_link(m):
        code = m.group(1)
        mod = "reservation" if code.startswith("RS-") else "setup"
        base = re.match(r"(RSS?-\d+)", code).group(1).lower()
        d = next(iter(glob.glob(str(ROOT / mod / (base + "-*")))), None)
        if not d:
            return m.group(0)
        name = pathlib.Path(d).name
        t = (pathlib.Path(d) / "index.html").read_text(encoding="utf-8")
        frag = f"{code}-new"
        return f'href="/{mod}/{name}/' + (f"#{frag}" if f'id="{frag}"' in t else "") + '"'

    s = re.sub(r'href="/common/coming-next/\?code=([A-Za-z0-9-]+)"', code_link, s)
    s = re.sub(r'href="/housekeeping-setup/coming-next/#BQ-05"', 'href="/banquets-and-events/bq-06-banquet-event-orders/"', s)
    s = re.sub(r'href="/housekeeping-setup/coming-next/#FN-AP"([^>]*)>((?:PAY|ADV)-)', r'href="/receivables-payables-and-banking/fn-06-payments/"\1>\2', s)
    s = re.sub(r'href="/housekeeping-setup/coming-next/#FN-AP"', 'href="/receivables-payables-and-banking/fn-05-bill-passing/"', s)
    s = s.replace('href="/housekeeping-setup/coming-next/">FD-17', 'href="/front-desk/fd-17-company-billing-city-ledger-transfer/">FD-17')
    s = s.replace('href="/housekeeping-setup/coming-next/">Budgets (MIS &amp; Budgeting – coming in the next phase)', 'href="/mis-and-budgeting/ms-02-budget-versions/">Budgets (MIS &amp; Budgeting)')
    s = s.replace("Budgets (MIS &amp; Budgeting – coming in the next phase)", "Budgets (MIS &amp; Budgeting)")
    s = s.replace("which is not built yet", "(LNS-02)")
    if s != o:
        wr(p, s)
        return 1
    return 0


c = 0
for f in ROOT.rglob("*.html"):
    r = f.relative_to(ROOT).as_posix()
    if r.startswith(("docs/", "dev-tools/", ".git")) or "coming-next/" in r:
        continue
    t = f.read_text(encoding="utf-8", errors="ignore")
    if "coming-next" in t or "not built yet" in t:
        c += link_fix(r)
log["placeholder pages"] = c
for d in glob.glob(str(ROOT / "banquets-and-events/bq-06*")):
    log["bq06"] = pathlib.Path(d).name

# ---- 2 reservation leftovers
s = rd("reservation/rs-01-reservation-dashboard/index.html")
if "92 rooms" not in s:
    s = s.replace("Thu 22 Oct 2026 ", "The Aviv Kochi · 92 rooms · Thu 22 Oct 2026 ", 1)
    s2 = re.sub(r"(<h1>Good morning, Anita.*?<p>)", r"\1The Aviv Kochi · 92 rooms · ", s, count=1, flags=re.S) if "92 rooms" not in s else s
    wr("reservation/rs-01-reservation-dashboard/index.html", s2)
note("reservation/rs-03-enquiry-list/index.html", "rs03-qt", "Quotes take a number from Numbering Series (RSS-22), e.g. QT-26-27-0014, shown on the enquiry when the quote is sent.")

SOURCES = ["Aviv mobile app", "Aviv website", "Booking.com", "Agoda", "Expedia", "MakeMyTrip / Goibibo", "EaseMyTrip", "Trip.com", "Walk-in", "Phone", "Email", "WhatsApp", "Travel agent", "Company booking"]
CHANNELS = ["Aviv mobile app (CRS)", "Aviv website booking engine", "Booking.com", "Agoda", "Expedia", "MakeMyTrip / Goibibo", "EaseMyTrip", "Trip.com"]


def filter_opts(page, label, vals, first):
    s = rd(page)
    rx = rf'(<span class="hf-f__l">\s*(?:<svg.*?</svg>)?\s*{label}\s*</span>\s*<select[^>]*>).*?(</select>)'
    s2, n = re.subn(rx, lambda m: m.group(1) + f"<option>{first}</option>" + "".join(f"<option>{v}</option>" for v in vals) + m.group(2), s, count=1, flags=re.S)
    if n:
        wr(page, s2)
    log[page.split("/")[1][:6] + ":" + label[:14]] = n


filter_opts("reservation/rs-06-reservation-search-list/index.html", "Source", SOURCES, "All sources")
filter_opts("reservation/rs-23-channel-booking-queue/index.html", "Channel", CHANNELS, "All")
filter_opts("revenue-management/rv-09-rate-parity/index.html", "Channel", CHANNELS, "All channels")
filter_opts("front-desk/fd-02-arrivals/index.html", "Source", SOURCES, "All sources")
filter_opts("front-desk/fd-22-front-desk-reports/index.html", "Source", SOURCES, "All sources")
for pg in ("reservation/rs-21-reservation-reports/index.html", "reservation/rs-27-pick-up-performance/index.html"):
    s = rd(pg)
    s2 = s.replace("Group / conference", "Conference &amp; events")
    if s2 != s:
        wr(pg, s2)
s = rd("reservation/rs-25-room-allocation/index.html")
if "Extra pillows</option>" not in s:
    s = re.sub(r"(<option[^>]*>Near lift</option>)", r"\1<option>King bed</option><option>Extra pillows</option><option>Baby cot</option><option>Vegetarian meals</option><option>Jain meals</option><option>Nut allergy</option><option>Early check-in</option><option>Late check-out</option><option>Accessible room</option>", s)
    wr("reservation/rs-25-room-allocation/index.html", s)

# ---- 3 setup screens: facts and calendars
s = rd("setup/rss-03-room-types/index.html")
if not has(s, "rss03-area"):
    for t, f in TYPES.items():
        i = s.find(f'id="RSS-03a-{t}"')
        if i < 0:
            continue
        m = re.compile(r'(Area \(m²\)</label>\s*<input[^>]*?)(\s*value="[^"]*")?(\s*/?>)').search(s, i)
        if m:
            s = s[:m.start()] + m.group(1) + f' value="{f["area"]}" data-flow="rss03-area"' + m.group(3) + s[m.end():]
    wr("setup/rss-03-room-types/index.html", s)

s = rd("setup/rss-08-rate-calendar/index.html")
if not has(s, "rss08-rules"):
    rows, d = "", dt.date(2026, 10, 22)
    for i in range(14):
        mn, cta, ctd, stop = restrict(d)
        rows += f'<tr><td class="dt__td" data-label="Date" data-w2 data-t>{d.strftime("%a")} {d.day} {d.strftime("%b")}</td><td class="dt__td" data-label="Season" data-w2>{season(d)}</td><td class="dt__td" data-label="Special date" data-w2>{special(d)[0] or "–"}</td><td class="dt__td" data-label="Min stay" data-w2>{mn or "–"}</td><td class="dt__td" data-label="Closed to arrival" data-w2>{cta or "–"}</td><td class="dt__td" data-label="Stop-sell" data-w2>{stop or "–"}</td><td class="dt__td" data-label="Pricing rule" data-w2>Occupancy above 85%: +10% (RSS-26)</td></tr>'
        d += dt.timedelta(days=1)
    B = '<section class="card" data-flow="rss08-rules" style="margin-top:16px"><h2 class="s-card-title">What applies on these dates</h2><p class="field__hint">From Seasons &amp; Special Dates (RSS-09), Restrictions (RSS-10) and Pricing Rules (RSS-26).</p><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Season and restrictions by date</caption><thead><tr><th scope="col">Date</th><th scope="col">Season</th><th scope="col">Special date</th><th scope="col">Min stay</th><th scope="col">Closed to arrival</th><th scope="col">Stop-sell</th><th scope="col">Pricing rule</th></tr></thead><tbody>' + rows + "</tbody></table></div></section>"
    s = s.replace("</main>", B + "</main>", 1)
    wr("setup/rss-08-rate-calendar/index.html", s)

note("setup/rss-09-seasons-and-special-dates/index.html", "rss09-map", 'Season names on the rate grid and on company rates: Regular = Winter, Christmas – New Year peak = High peak, Summer shoulder = Summer, Monsoon = Monsoon (RSS-02 Rates &amp; distribution, RS-19, RS-05).', "s-note")

s = rd("setup/rss-18-guest-lists/index.html")
if "ACCESSIBLE" not in s:
    s, n = re.subn(r'(<tr[^>]*>\s*<td[^>]*>LATECO</td>.*?</tr>)', lambda m: m.group(1) + m.group(1).replace("LATECO", "ACCESSIBLE").replace("Late check-out", "Accessible room").replace("Service", "Room"), s, count=1, flags=re.S)
    wr("setup/rss-18-guest-lists/index.html", s)
    log["rss18"] = n

# ---- 4 front desk: lists against masters
s = rd("front-desk/fd-08-guest-folio/index.html")
if "<option>Gift voucher</option>" not in s:
    s, n = re.subn(r'(Mode <span[^>]*>\*</span></label>\s*<div class="field__wrap">\s*<select[^>]*>.*?)(</select>)', lambda m: m.group(1) + "<option>Cheque</option><option>Corporate prepaid</option><option>Gift voucher</option>" + m.group(2), s, flags=re.S)
    wr("front-desk/fd-08-guest-folio/index.html", s)
    log["fd08 modes"] = n
s = rd("front-desk/fd-35-advance-deposit-ledger/index.html")
s2 = re.sub(r"<option[^>]*>SAR[^<]*</option>", "<option>SGD</option><option>AUD</option>", s)
s2, n = re.subn(r'(Mode <span[^>]*>\*</span></label>\s*<div class="field__wrap">\s*<select[^>]*>.*?)(</select>)', lambda m: m.group(1) + ("<option>Cheque</option><option>Corporate prepaid</option><option>Gift voucher</option>" if "Gift voucher" not in m.group(1) else "") + m.group(2), s2, flags=re.S)
wr("front-desk/fd-35-advance-deposit-ledger/index.html", s2)
for pg in ("front-desk/fd-13-paid-outs/index.html", "front-desk/fd-18-cashier-shift/index.html", "front-desk/fd-36-front-desk-cash-book/index.html"):
    s = rd(pg)
    s2 = re.sub(r"<option([^>]*)>Night desk</option>", r"<option\1>Front Desk 2 (night)</option>", s)
    if s2 != s:
        wr(pg, s2)

# ---- 5 housekeeping: values no setup knows
for f in ("hk-13-turndown-service", "hk-20-attendant-productivity", "hk-r02-attendant-productivity", "hk-r06-cleaning-time-analysis"):
    p = f"housekeeping/{f}/index.html"
    s = rd(p)
    s2 = s
    for a, b in (("A", "S1 · Floor 1 east"), ("B", "S2 · Floors 1–2 link"), ("C", "S3 · Floor 2 west"), ("D", "S4 · Floor 3 east")):
        s2 = re.sub(rf"<option([^>]*)>Section {a}</option>", rf"<option\1>{b}</option>", s2)
    s2 = re.sub(r"<option([^>]*)>Afternoon</option>", r"<option\1>Evening</option>", s2)
    if s2 != s:
        wr(p, s2)
s = rd("housekeeping/hk-23-vip-and-special-preparations/index.html")
s2 = re.sub(r"<option([^>]*)>VVIP</option>", r"<option\1>VIP-A · Owner / General Manager guest</option>", s)
if s2 != s:
    wr("housekeeping/hk-23-vip-and-special-preparations/index.html", s2)
s = rd("housekeeping/hk-03-room-detail/index.html")
if not has(s, "hk03-more"):
    out, pos, n = [], 0, 0
    for m in re.finditer(r'<dl class="rd-dl">', s):
        head = s[max(0, m.start() - 6000):m.start()]
        rm = re.findall(r"\b([1-5]\d\d)\b", head)
        r = rm[-1] if rm else ""
        add = f'<div data-flow="hk03-more"><dt>Door lock ID</dt><dd>LK-{r}</dd></div><div data-flow="hk03-more"><dt>Extra bed</dt><dd>Allowed · none in the room</dd></div>'
        e = m.end()
        out.append(s[pos:e] + add)
        pos = e
        n += 1
    s = "".join(out) + s[pos:]
    wr("housekeeping/hk-03-room-detail/index.html", s)
    log["hk03"] = n

# ---- 6 laundry machines: codes of LAS-07
for f in ("la-07-washing-batches", "la-10-machines-and-run-log", "la-r07-machine-utilisation"):
    p = glob.glob(str(ROOT / "laundry" / (f + "*") / "index.html"))
    for q in p:
        r = pathlib.Path(q).relative_to(ROOT).as_posix()
        s = rd(r)
        s2 = s
        for a, b in (("Washer 1", "WE-01 · Washer-extractor"), ("Washer 2", "WE-02 · Washer-extractor"), ("Dryer 1", "TD-01 · Tumble dryer")):
            s2 = re.sub(rf"<option([^>]*)>{a}</option>", rf"<option\1>{b}</option>", s2)
        if s2 != s:
            wr(r, s2)

# ---- 7 other modules: setup value with no place
note("revenue-management/rv-06-rate-grid/index.html", "rv06-sea", "Season of these dates: Regular (RSS-09). Peak +35% from 20 Dec, Shoulder −5% from 1 Apr, Monsoon −15% from 1 Jun.")
note("revenue-management/rv-07-restrictions-and-overbooking/index.html", "rv07-held", "Rooms held back and allotments come from Inventory &amp; Overbooking (RSS-11): 0 rooms held back today, no allotments.")
note("revenue-management/rv-10-group-evaluation/index.html", "rv10-wash", "Group wash from Forecast &amp; Overbooking (RVS-06) is taken off the block before displacement is worked out: Corporate, Leisure, MICE and Wedding each have their own wash %.")
note("hr-and-payroll/hr-05-duty-roster/index.html", "hr05-hol", 'HOL = holiday from Leave &amp; Holidays (<a href="/hr-and-payroll-setup/hrs-06-leave-and-holidays/" data-leads-to="HRS-06">HRS-06</a>). Next holidays: Diwali 8 Nov, Christmas 25 Dec.')
note("hr-and-payroll/hr-06-attendance/index.html", "hr06-hol", "A holiday from HRS-06 shows as HOL; work on a holiday earns a compensatory off or holiday pay as set in HRS-06.")
note("hr-and-payroll/hr-11-employee-self-service/index.html", "hr11-more", "On the phone: holiday list (HRS-06) and income tax regime, default New regime, declaration window (HRS-04).")
note("kitchen-display/kt-02-station-display/index.html", "kt02-mod", "Modifiers from Modifier Groups (RTS-04), such as spice level, cooking level and medium, print under the item on each ticket.")
note("restaurant-pos/rt-o01-kot-bot/index.html", "rto01-mod", "Modifiers from RTS-04 (spice level, cooking level, medium) print under the item.")
note("restaurant-pos/rt-10-day-close/index.html", "rt10-more", "Tips are counted per outlet where allowed (RTS-09). Invoice range TRV/26-27/ for the day comes from the series in RTS-10.")
note("restaurant-pos/rt-11-outlet-reports/index.html", "rt11-out", "Outlets: Travancore Restaurant, Seafood Grill, Cochin Trade Bar, In-room Dining, Pool Café, Rooftop Bar (RTS-02).")
note("cost-control/cc-03-daily-fandb-cost/index.html", "cc03-out", "Outlets: Travancore Restaurant, Seafood Grill, Cochin Trade Bar, In-room Dining (RTS-02); targets from CCS-01.")
note("cost-control/cc-02-recipe-cards/index.html", "cc02-rec", "Recipe numbers REC-095 onward link each card to its menu item on Menu &amp; Items (RTS-03).")
note("tax-and-compliance/tx-02-gst-outward-register/index.html", "tx02-gst", "Registration: GSTIN 32AACCE1226H1Z9, Kerala (TXS-01).")
note("tax-and-compliance/tx-03-gst-inward-register/index.html", "tx03-hsn", "Item lines carry the HSN and tax class of the item master (STS-01, TXS-03); the register totals by bill.")
note("receivables-payables-and-banking/fn-05-bill-passing/index.html", "fn05-gst", "Vendor GSTIN, PAN and TDS section come from the vendor master (PRS-01) and are checked before input tax credit is taken (TX-03).")
note("receivables-payables-and-banking/fn-06-payments/index.html", "fn06-ser", "Payment numbers come from the series PAY-2026-nnnnn (FNS-05).")
note("receivables-payables-and-banking/fn-08-petty-cash-and-cash-handovers/index.html", "fn08-fl", "Front office float (FDS-13, FNS-02) and outlet floats (RTS-10, FNS-02) are counted here with the main cash.")
note("receivables-payables-and-banking/fn-09-ageing/index.html", "fn09-ms", "MSME vendors (PRS-01) must be paid within 45 days; use the MSME only filter on Creditor Ageing (FN-R04).")
note("banquets-and-events/bq-03-venue-diary/index.html", "bq03-day", "Day type sets the rental (BQS-02): weekday, weekend ×1.x, Muhurtham dates ×1.x.")
note("banquets-and-events/bq-08-banquet-billing/index.html", "bq08-ven", "Outside vendor fee (BQS-04) is billed as its own line when the client brings an outside vendor.")
note("engineering-and-maintenance/mt-o01-job-card/index.html", "mto01-lab", "Labour cost = hours × labour rate of the technician (MTS-04).")
s = rd("restaurant-pos/rt-o02-bill-gst-invoice/index.html")
if not has(s, "rto02-lic"):
    s = re.sub(r"(GSTIN 32AACCE1226H1Z9 · SAC 996331)", r'\1</span><span data-flow="rto02-lic">FSSAI licence no. as set on Outlets (RTS-02)', s)
    wr("restaurant-pos/rt-o02-bill-gst-invoice/index.html", s)
print(log)

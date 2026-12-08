"""Recheck round: leftovers, labels of the new fields, orphan pages, HSN on the GRN."""
from kit import *
import json

log = {}
# ---- new fields: tie each label to its control for screen readers
c = 0
for f in ROOT.rglob("*.html"):
    r = f.relative_to(ROOT).as_posix()
    if r.split("/")[0] in ("docs", "tools", "dev-tools"):
        continue
    t = f.read_text(encoding="utf-8", errors="replace")
    if 'data-flow="' not in t:
        continue

    def fn(m):
        lab = re.sub(r"<[^>]+>|\s*\*\s*", "", m.group(1)).strip().replace('"', "&quot;")
        return m.group(0)[: -len(m.group(3))] + m.group(3).replace("<" + m.group(4), f'<{m.group(4)} aria-label="{lab}"', 1)

    t2, n = re.subn(r'<label class="field__label">((?:(?!</label>).)*)</label>(\s*)((?:<div class="field__wrap">\s*)?<(select|input)\b)(?![^>]*aria-label)', fn, t)
    if n:
        f.write_text(t2, encoding="utf-8", newline="")
        c += n
log["labels"] = c

# ---- RS-01
p = "reservation/rs-01-reservation-dashboard/index.html"
s = rd(p)
if "92 rooms" not in s:
    s = re.sub(r"(<h1>Good morning.*?<p>)", r"\1The Aviv Kochi · 92 rooms · ", s, count=1, flags=re.S)
    wr(p, s)

# ---- RSS-08 next special dates
p = "setup/rss-08-rate-calendar/index.html"
s = rd(p)
if "Next special dates" not in s:
    s = s.replace('<p class="field__hint">From Seasons &amp; Special Dates (RSS-09), Restrictions (RSS-10) and Pricing Rules (RSS-26).</p>', '<p class="field__hint">From Seasons &amp; Special Dates (RSS-09), Restrictions (RSS-10) and Pricing Rules (RSS-26). Next special dates: Diwali 8–9 Nov +15%, Christmas 24–26 Dec +10%, New Year gala 30–31 Dec +15%.</p>')
    wr(p, s)

# ---- RSS-18 preference for accessible rooms
p = "setup/rss-18-guest-lists/index.html"
s = rd(p)
if "ACCESSIBLE" not in s:
    i = s.find(">LATECO<")
    a = s.rfind("<tr", 0, i)
    b = s.find("</tr>", i) + 5
    row = s[a:b]
    new = row.replace("LATECO", "ACCESSIBLE").replace("Late check-out", "Accessible room").replace(">Service<", ">Room<")
    new = re.sub(r'href="#[^"]*"', 'href="#flow-done"', new)
    s = s[:b] + new + s[b:]
    wr(p, s)
    log["rss18"] = 1

# ---- FD-08 / FD-02 / FD-22 lists
p = "front-desk/fd-08-guest-folio/index.html"
s = rd(p)
if "Gift voucher" not in s:
    s, n = re.subn(r'(>Mode(?: <span[^>]*>\*</span>)?\s*</label>(?:(?!</select>).){0,300}?<select[^>]*>(?:(?!</select>).)*?)(</select>)', lambda m: m.group(1) + "<option>Cheque</option><option>Corporate prepaid</option><option>Gift voucher</option>" + m.group(2), s, flags=re.S)
    wr(p, s)
    log["fd08 modes"] = n
SOURCES = ["Aviv mobile app", "Aviv website", "Booking.com", "Agoda", "Expedia", "MakeMyTrip / Goibibo", "EaseMyTrip", "Trip.com", "Walk-in", "Phone", "Email", "WhatsApp", "Travel agent", "Company booking"]
for p in ("front-desk/fd-02-arrivals/index.html", "front-desk/fd-22-front-desk-reports/index.html"):
    s = rd(p)
    s, n = re.subn(r"(<select[^>]*>\s*<option[^>]*>All sources</option>)(?:(?!</select>).)*(</select>)", lambda m: m.group(1) + "".join(f"<option>{v}</option>" for v in SOURCES) + m.group(2), s, flags=re.S)
    if not n:
        s, n = re.subn(r"(>Source(?:(?!</select>).){0,200}?<select[^>]*>)((?:(?!</select>).)*Booking\.com(?:(?!</select>).)*)(</select>)", lambda m: m.group(1) + "<option>All sources</option>" + "".join(f"<option>{v}</option>" for v in SOURCES) + m.group(3), s, flags=re.S)
    wr(p, s)
    log[p[11:16]] = n

# ---- states: full list wherever a place of supply or vendor state is chosen
ALL = STATES
def st_opts(fmt, sel="Kerala"):
    out = ""
    for x in ALL:
        nm, cd = re.match(r"(.*) \((\d\d)\)", x).groups()
        out += f'<option{" selected" if nm == sel else ""}>{fmt(nm, cd)}</option>'
    return out
for p, label, fmt in (
    ("purchase-setup/prs-01-vendor-master/index.html", r"State(?: <span[^>]*>\*</span>)?", lambda n, c: n),
    ("tax-setup/txs-01-gst-registrations/index.html", r"State(?: <span[^>]*>\*</span>)?", lambda n, c: f"{c} · {n}"),
    ("banquets-and-events/bq-08-banquet-billing/index.html", r"Place of supply(?: <span[^>]*>\*</span>)?", lambda n, c: f"{n} ({c})"),
):
    s = rd(p)
    s, n = re.subn(rf'({label}\s*</label>\s*(?:<div class="field__wrap">\s*)?<select[^>]*>)(?:(?!</select>).)*(</select>)', lambda m: m.group(1) + st_opts(fmt) + m.group(2), s, flags=re.S)
    wr(p, s)
    log[p.split("/")[1][:6] + " states"] = n

# ---- orphan pages get a link from their parent
LINKS = {
    "user-and-access-management/lg-11-login-and-security-monitor/index.html": [("LG-R02 Login history and failures", "/user-and-access-management/lg-r02-login-history-and-failures/"), ("LG-R03 Permission change history", "/user-and-access-management/lg-r03-permission-change-history/"), ("LG-R04 Dormant and temporary accounts", "/user-and-access-management/lg-r04-dormant-and-temporary-accounts/"), ("LG-R05 Segregation-of-duties conflicts", "/user-and-access-management/lg-r05-segregation-of-duties-conflicts/")],
    "user-and-access-management/lg-02-users/index.html": [("LG-O01 User access report", "/user-and-access-management/lg-o01-user-access-report/")],
    "mis-and-budgeting/ms-08-monthly-mis-pack/index.html": [("MS-R02 Departmental schedules", "/mis-and-budgeting/ms-r02-departmental-schedules/"), ("MS-R05 Balance sheet and cash flow", "/mis-and-budgeting/ms-r05-balance-sheet-and-cash-flow/")],
    "system-and-audit/sy-05-backups-and-restore/index.html": [("SY-R04 Backup compliance", "/system-and-audit/sy-r04-backup-compliance/")],
    "hr-and-payroll/hr-o01-payslip/index.html": [("Payslip EMP-1003", "/hr-and-payroll/hr-o01-payslip/emp-1003.html")],
    "purchase/pr-06-purchase-orders/index.html": [("PO-2026-00305", "/purchase/pr-o02-purchase-order/po-2026-00305.html"), ("PO-2026-00309", "/purchase/pr-o02-purchase-order/po-2026-00309.html"), ("PO-2026-00312", "/purchase/pr-o02-purchase-order/po-2026-00312.html")],
}
for p, ls in LINKS.items():
    fp = ROOT / p
    if not fp.exists():
        c = list(fp.parent.parent.glob(p.split("/")[1][:5] + "*/index.html"))
        if not c:
            log["no parent " + p] = 1
            continue
        fp = c[0]
        p = fp.relative_to(ROOT).as_posix()
    s = rd(p)
    if has(s, "orph"):
        continue
    B = '<p class="field__hint" data-flow="orph">Related: ' + " · ".join(f'<a href="{u}">{t}</a>' for t, u in ls) + "</p>"
    k = s.rfind("</main>")
    wr(p, s[:k] + B + s[k:])
    log["orph " + p.split("/")[1][:6]] = len(ls)

# ---- HSN on the GRN print (STS-01)
P = json.load(open(ROOT / "docs/flow-audit/pages.json", encoding="utf8"))
hsn = {}
for x in P:
    if x["code"] == "STS-01":
        for t in x["tables"]:
            for r in t["cells"]:
                m = re.search(r"(ST-[A-Z]+-\d+)", r[0])
                h = re.search(r"HSN (\d+)", " ".join(r))
                if m and h:
                    hsn[m.group(1)] = h.group(1)
cnt = 0
for f in (ROOT / "stores-and-inventory/st-o01-grn").glob("*.html"):
    r = f.relative_to(ROOT).as_posix()
    s = rd(r)
    if has(s, "grn-hsn"):
        continue
    i = s.find("<main")
    m = re.search(r"<th[^>]*>\s*Item\s*</th>", s[i:])
    if not m:
        continue
    k = i + m.end()
    s = s[:k] + '<th scope="col" data-flow="grn-hsn">HSN</th>' + s[k:]

    def rowfix(mm):
        row = mm.group(0)
        code = re.search(r"ST-[A-Z]+-\d+", row)
        if not code:
            return row
        tds = list(re.finditer(r"<td\b[^>]*>.*?</td>", row, re.S))
        if len(tds) < 2:
            return row
        e = tds[1].end()
        return row[:e] + f'<td data-label="HSN">{hsn.get(code.group(0), "–")}</td>' + row[e:]

    t0 = s.find("<tbody", k)
    t1 = s.find("</tbody>", t0)
    s = s[:t0] + re.sub(r"<tr\b.*?</tr>", rowfix, s[t0:t1], flags=re.S) + s[t1:]
    wr(r, s)
    cnt += 1
log["grn"] = (cnt, len(hsn))
print(log)

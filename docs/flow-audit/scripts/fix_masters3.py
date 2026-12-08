"""Last dropdown gaps from the full comparison. Each list is found by the values it already holds, so filters are caught too."""
from kit import *
import glob, json, collections

P = json.load(open(ROOT / "docs/flow-audit/pages.json", encoding="utf8"))
mach = []
tech = []
for p in P:
    if p["code"] == "LAS-07" and not mach:
        mach = [re.sub(r"\s+", " ", r[0])[:44] for r in p["tables"][0]["cells"]]
    if p["code"] == "MTS-04" and not tech:
        tech = [re.sub(r"\s+EMP-.*", "", r[0]) for r in p["tables"][0]["cells"] if "EMP-" in r[0]]
SEC = ["S1 · Floor 1 east", "S2 · Floors 1–2 link", "S3 · Floor 2 west", "S4 · Floor 3 east", "S5 · Floors 3–4 link", "S6 · Floor 4 west", "S7 · Floor 5"]
PLANS_ALL = ["BAR-CP", "BAR-EP", "BAR-MAP", "BAR-AP", "CLUB", "ADV15", "CORP", "AGENT", "GROUP", "PKG-AYUR", "COMP"]
MODS = "RSS RS FDS FD HKS HK LAS LA MBS MB LNS LN LFS LF MTS MT RTS RT KTS KT BQS BQ PRS PR STS ST CCS CC FNS FN ACS AC TXS TX HRS HR RVS RV DAS DA ANS AN MSS MS OWS OW LG AD IN SY".split()
JOBS = [
    (["restaurant-pos/*/*.html", "kitchen-display/*/*.html", "kitchen-display-setup/*/*.html", "cost-control/*/*.html", "restaurant-pos-setup/rts-03*/*.html", "restaurant-pos-setup/rts-06*/*.html"], r">\s*Travancore Restaurant[^<]*<.*Seafood Grill", ["Pool Café"]),
    (["laundry/*/*.html"], r"Washer 1|WE-01", mach),
    (["housekeeping/*/*.html"], r">\s*(Section A|S1 · )", SEC),
    (["engineering-and-maintenance/*/*.html"], r"Manoj Varghese|Vinod P|Sajan Thomas", tech),
    (["hr-and-payroll/hr-08*/*.html"], r"Festival advance", ["Education advance"]),
    (["general-ledger/*/*.html"], r">\s*ROOMS\b", ["HK · Housekeeping"]),
    (["lost-and-found/lf-07*/*.html", "lost-and-found/lf-r03*/*.html", "lost-and-found-setup/lfs-02*/*.html"], r">\s*(Donate|Destroy)", ["Hand to police", "Give to finder", "Return to hotel stock", "Hand to embassy / consulate"]),
    (["tax-and-compliance/tx-07*/*.html"], r">\s*194C", ["194O", "194A"]),
    (["front-desk/fd-35*/*.html"], r"Credit card", ["Foreign currency cash", "Advance transfer"]),
    (["front-desk/fd-02*/*.html"], r">\s*(Aviv Club )?Gold", ["Platinum"]),
    (["setup/rss-08*/*.html", "setup/rss-10*/*.html", "setup/rss-16*/*.html"], r">\s*BAR-CP[^<]*<.*BAR-EP", PLANS_ALL),
    (["laundry/la-06*/*.html"], r"Floor pantry F1", ["Uniform room", "Pool towel kiosk"]),
    (["stores-and-inventory/st-08*/*.html"], r">\s*nos\s*<", ["tray", "g", "ml", "bottle", "can", "pair", "roll", "sachet", "kit", "m", "dozen", "case"]),
    (["system-and-audit/sy-02*/*.html"], r">\s*(All modules|RS)\s*<.*>\s*FD\s*<", MODS),
]
st = collections.Counter()
for pats, must, adds in JOBS:
    for pat in pats:
        for f in glob.glob(str(ROOT / pat)):
            s = pathlib.Path(f).read_text(encoding="utf-8")
            n = [0]

            def fx(m):
                b = m.group(2)
                if not re.search(must, b, re.S):
                    return m.group(0)
                have = [x.strip().lower() for x in re.findall(r">([^<]*)</option>", b)]
                miss = []
                for a in adds:
                    k = a.split(" · ")[0].lower()
                    if not any(h == k or h.startswith(k + " ") or h.startswith(k + "·") for h in have):
                        miss.append(a)
                if not miss:
                    return m.group(0)
                n[0] += 1
                return m.group(1) + b + "".join(f"<option>{a}</option>" for a in miss) + "</select>"

            s2 = re.sub(r"(<select\b[^>]*>)(.*?)</select>", fx, s, flags=re.S)
            # the old short names of machines and sections go
            s2 = re.sub(r"<option([^>]*)>Ironer</option>", r"<option\1>FI-01 · Flatwork ironer</option>", s2) if "laundry" in pat else s2
            if s2 != s:
                pathlib.Path(f).write_text(s2, encoding="utf-8", newline="")
                st[pat.split("/")[0][:14] + " " + must[:14]] += n[0]
print(dict(st))
s = rd("property-administration/ad-05-common-masters/index.html")
if not has(s, "own-ad05"):
    i = s.find("<main")
    m = re.search(r"</header>", s[i:])
    k = i + m.end()
    wr("property-administration/ad-05-common-masters/index.html", s[:k] + '<p class="s-note" data-flow="own-ad05">Group-wide lists for new properties. For this hotel, guest lists are kept on <a href="/setup/rss-18-guest-lists/" data-leads-to="RSS-18">RSS-18</a> and currencies on <a href="/setup/rss-23-payment-modes-and-currencies/" data-leads-to="RSS-23">RSS-23</a>.</p>' + s[k:])
s = rd("tax-setup/txs-06-tds-tcs-sections/index.html")
if "lists-used" not in s:
    wr("tax-setup/txs-06-tds-tcs-sections/index.html", s.replace("</main>", '<p class="field__hint" data-flow="lists-used">Section 192 (salary) is applied by payroll from the tax regime on HRS-04 and appears on TX-07.</p></main>', 1))

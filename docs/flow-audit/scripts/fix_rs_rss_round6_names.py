#!/usr/bin/env python3
"""Reservation <-> Reservation Setup audit of 2026-11-19, step 1: make every option list and every
code / name shown on the Reservation screens (RS) read exactly like its master in Reservation Setup (RSS).

Idempotent. Run from the project root:  python docs/flow-audit/scripts/fix_rs_rss_round6_names.py
Backup: ../live screens_ARCHIVE/before-rs-rss-audit-2026-11-19.tar.gz
"""
import pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[3]
RS = sorted((ROOT / "reservation").rglob("*.html"))

SEL = re.compile(r"(<select\b[^>]*>)(.*?)(</select>)", re.S)
OPT = re.compile(r"<option\b([^>]*)>(.*?)</option>", re.S)
LABEL_FOR = re.compile(r'<label\b[^>]*\bfor="([^"]+)"[^>]*>(.*?)</label>', re.S)
TAG = re.compile(r"<[^>]+>")


def clean(s):
    return re.sub(r"\s+", " ", TAG.sub(" ", s)).replace("*", "").strip()


def select_label(html, start, tag, labels):
    m = re.search(r'\bid="([^"]+)"', tag)
    if m and m.group(1) in labels:
        return labels[m.group(1)]
    m = re.search(r'\baria-label="([^"]+)"', tag)
    if m:
        return m.group(1)
    back = html[max(0, start - 400):start]
    m = None
    for m in re.finditer(r'<span class="(?:hf-f__l|field__label)">(.*?)</span>', back):
        pass
    if m:
        return clean(m.group(1))
    return ""


# ---------------------------------------------------------------- rules: (label, options) -> new options or None
MEAL = {"EP": "EP · Room only", "CP": "CP · Room with breakfast", "MAP": "MAP · Breakfast and dinner", "AP": "AP · All meals"}


def r_meal(label, o):
    ms = [re.match(r"^(EP|CP|MAP|AP)\b(.*)$", x) for x in o]
    if sum(1 for m in ms if m) < 4:
        return None
    described = any(m and re.sub(r"\(now\)", "", m.group(2)).strip() for m in ms)
    if not described:
        return None
    out = []
    for x, m in zip(o, ms):
        if not m:
            out.append(x)
            continue
        now = " (now)" if "(now)" in m.group(2) else ""
        out.append(MEAL[m.group(1)] + now)
    return out


def r_pay(label, o):
    if not ({"Cash", "UPI", "Cheque"} <= set(o)):
        return None
    ren = {"Card": "Credit / debit card", "Bank transfer": "Bank transfer (NEFT / RTGS)"}
    out = [ren.get(x, x) for x in o]
    return out if out != o else None


POL = {"Standard (72 hours)": "Standard – free until 72 hours", "Peak season (7 days)": "Peak season – free until 7 days", "Group (staged)": "Group – staged charges"}


def r_policy(label, o):
    if not any(x in POL for x in o):
        return None
    return [POL.get(x, x) for x in o]


GUAR = ["Advance payment", "Card", "Company guarantee", "Travel agent guarantee", "OTA prepaid", "None (tentative)"]


def r_guar(label, o):
    if "Company guarantee" in o and "None (tentative)" in o and "Travel agent guarantee" in o:
        new = GUAR
        return new if new != o else None
    return None


def r_release(label, o):
    if "Custom date and time" in o and "96 hours" in o and "7 days" not in o:
        i = o.index("Custom date and time")
        return o[:i] + ["7 days"] + o[i:]
    return None


DEPT = ["Housekeeping", "F&B", "Transport", "Front office", "Spa", "Engineering"]
DEPT_MAP = {"Food and beverage": "F&B", "Ayurvedic centre": "Spa", "Front-Office": "Front office"}


def r_dept(label, o):
    if label.strip() not in ("Goes to", "Show to department"):
        return None
    head = [x for x in o if x.startswith("Select")]
    new = head + DEPT
    return new if new != o else None


def r_group_requests(label, o):
    if label.strip() != "Special request for the group":
        return None
    ren = {"Flowers in the rooms": "Flowers in room", "Quiet rooms": "Quiet room"}
    out = [ren.get(x, x) for x in o]
    return out if out != o else None


def r_group_source(label, o):
    if label.strip() == "Source" and "Enquiry (RS-02)" in o:
        return ["Phone", "Email", "WhatsApp", "Walk-in", "Aviv website", "Travel agent", "Company booking"]
    return None


CHANNEL = ["Direct (phone, walk-in)", "Aviv mobile app", "Aviv website", "OTA / channel manager", "Travel agent", "Company"]


def r_channel(label, o):
    if label.strip() != "Booking channel":
        return None
    head = [x for x in o if x in ("Any",)]
    new = head + CHANNEL
    return new if new != o else None


def r_source_channel_filter(label, o):
    if "E-mail" in o and "Phone" in o and "Walk-in" in o:
        out = []
        for x in o:
            if x == "Corporate":
                continue
            out.append("Email" if x == "E-mail" else x)
        return out if out != o else None
    return None


CLASSES = ["First timer", "Repeat guest", "CIP", "VIP-A", "VIP-B", "VIP-C", "VIP-D", "Aviv Club Member", "Aviv Club Silver", "Aviv Club Gold", "Aviv Club Platinum", "Long stay"]


def r_class(label, o):
    if not (("First timer" in o or "Regular" in o) and any(x.startswith("Aviv Club") for x in o)):
        return None
    head = [o[0]] if o and (o[0].lower().startswith("all")) else []
    new = head + CLASSES
    return new if new != o else None


REQ = ["All", "Discount", "Rate override", "Refund", "Penalty waiver", "Overbooking", "Complimentary nights", "Void payment"]


def r_request_filter(label, o):
    if label.strip() == "Request" and "Cancellation fee waiver" in o:
        return REQ
    return None


GROUP = ["Conference or seminar", "Wedding party", "Corporate training or retreat", "Sports team", "Tour group", "Airline crew", "Government delegation", "Other"]
GROUP_MAP = {"Conference / meeting": "Conference or seminar", "Corporate training": "Corporate training or retreat", "Wedding / family": "Wedding party",
             "Corporate / conference": "Conference or seminar", "Sports / event team": "Sports team", "Tour group (travel agent)": "Tour group"}


def r_group(label, o):
    if label.strip().startswith(("Purpose", "Group type")) and ("Tour group" in o or "Tour group (travel agent)" in o):
        return GROUP if o != GROUP else None
    return None


def r_hotel_initiated(label, o):
    if any(x.startswith("Hotel initiated (maintenance") for x in o):
        return ["Hotel initiated" if x.startswith("Hotel initiated (maintenance") else x for x in o]
    return None


RATEPLAN = {
    "BAR-CP · breakfast": "BAR-CP · Best available rate – with breakfast",
    "BAR-EP · room only": "BAR-EP · Best available rate – room only",
    "BAR-MAP · bkfst + dinner": "BAR-MAP · Best available rate – breakfast and dinner",
    "BAR-AP · all meals": "BAR-AP · Best available rate – all meals",
    "CLUB · Aviv Club": "CLUB · Member rate",
    "CORP · corporate": "CORP · Corporate rate",
    "AGENT · travel agent": "AGENT · Travel agent net rate",
    "ADV15 · advance": "ADV15 · Advance purchase – 15% off",
    "GROUP · group rate": "GROUP · Group rate",
    "PKG-AYUR · Ayurveda retreat": "PKG-AYUR · Ayurveda retreat package",
    "COMP · complimentary": "COMP · Complimentary",
}
RP_ORDER = ["BAR-CP", "BAR-EP", "BAR-MAP", "BAR-AP", "CLUB", "ADV15", "CORP", "AGENT", "GROUP", "PKG-AYUR", "COMP"]
RP_FULL = {v.split(" · ")[0]: v for v in RATEPLAN.values()}


def r_rateplan(label, o):
    if any(x in RATEPLAN for x in o):
        return [RATEPLAN.get(x, x) for x in o]
    if label.strip() == "Rate plan" and "BAR-CP – with breakfast" in o:
        return [RP_FULL[c] for c in RP_ORDER]
    return None


SOURCES14 = ["Aviv mobile app", "Aviv website", "Booking.com", "Agoda", "Expedia", "MakeMyTrip / Goibibo", "EaseMyTrip", "Trip.com", "Walk-in", "Phone", "Email", "WhatsApp", "Travel agent", "Company booking"]


def r_source_groups(label, o):
    if not any(x in o for x in ("Phone, e-mail and walk-in", "Direct (phone, email, walk-in)")):
        return None
    head = [o[0]] if o and o[0].lower().startswith("all") else []
    rest = [x for x in SOURCES14 if x not in CHANNEL]
    new = head + CHANNEL + rest
    return new if new != o else None


ACCOUNTS = ["Malabar Spice Exports Pvt Ltd", "Cochin Marine Services Ltd", "Periyar Infotech Solutions", "Willingdon Logistics LLP", "Backwater Analytics Pvt Ltd",
            "Kerala Heritage Foods Ltd", "Ernakulam Pharma Distributors", "Arabian Sea Shipping Agency", "Spice Route Hospitality Consultants", "TechPark Kochi Systems",
            "Sahyadri Textiles Ltd", "Coir Craft Industries", "Vypin Engineering Works", "Thevara Motors Pvt Ltd", "Deccan Capital Advisors", "Periyar Tours & Travels",
            "Backwater Holidays", "Kerala Trails Travel Co", "Spice Coast Journeys", "Heritage Routes Travel", "Bluewave Travel Mart", "Munnar Mist Holidays",
            "Gateway Kochi Travels", "Sunrise Tours India", "Fort Kochi Experiences", "Global Pathways DMC", "Southern Skies Travel", "Kerala State Delegation Office",
            "Skyline Airways Crew Desk", "Monsoon Escapes Travel"]


def r_agent_name(label, o):
    if label.strip() == "Agent name" and "Concept Hospitality Pvt Ltd" in o:
        return ["ALL"] + ACCOUNTS
    return None


RULES = [r_rateplan, r_agent_name, r_source_groups, r_meal, r_pay, r_policy, r_guar, r_release, r_dept, r_group_requests, r_group_source, r_channel,
         r_source_channel_filter, r_class, r_request_filter, r_group, r_hotel_initiated]
REMAP = {}
for d in (DEPT_MAP, GROUP_MAP, {"Credit card": "Card", "Enquiry (RS-02)": "Phone"}):
    REMAP.update(d)


def rewrite_select(html, labels, counts):
    out, pos = [], 0
    for m in SEL.finditer(html):
        tag, inner, end = m.groups()
        opts = [(a, clean(t)) for a, t in OPT.findall(inner)]
        if not opts:
            continue
        texts = [t for _, t in opts]
        label = select_label(html, m.start(), tag, labels)
        new = None
        for rule in RULES:
            new = rule(label, texts)
            if new is not None:
                counts[rule.__name__] = counts.get(rule.__name__, 0) + 1
                break
        if new is None:
            continue
        selected = next((t for a, t in opts if re.search(r"\bselected\b", a)), None)
        sel_new = None
        if selected is not None:
            if selected in new:
                sel_new = selected
            elif REMAP.get(selected) in new:
                sel_new = REMAP[selected]
            elif len(new) == len(texts):
                sel_new = new[texts.index(selected)]
        valmap = {t: a for a, t in opts}
        body = []
        for t in new:
            a = valmap.get(t, "")
            a = re.sub(r"\s*\bselected\b", "", a)
            if sel_new is not None and t == sel_new:
                a = a + " selected"
            body.append(f"<option{a}>{t.replace('&', '&amp;') if '&amp;' not in t and '&' in t else t}</option>")
        out.append((m.start(), m.end(), tag + "".join(body) + end))
    for s, e, rep in reversed(out):
        html = html[:s] + rep + html[e:]
    return html


AGENTS = {
    "Kerala Holidays &amp; Tours": "Kerala Trails Travel Co", "Kerala Holidays & Tours": "Kerala Trails Travel Co",
    "Backwater Trails DMC": "Backwater Holidays", "Spice Route Travels": "Spice Coast Journeys",
    "Indus Corporate Travel": "Periyar Tours &amp; Travels", "Cochin Port Authority": "Kerala State Delegation Office",
    "Muziris Biennale Foundation": "Heritage Routes Travel",
}


def cell_fixes(html, name, counts):
    n0 = html
    html = re.sub(r">BAR · (EP|CP|MAP|AP)<", r">BAR-\1<", html)
    html = re.sub(r">CORP-(CP|MAP|EP|AP)<", ">CORP<", html)
    html = html.replace("Hotel initiated (maintenance / overbooking)", "Hotel initiated")
    # guest-class cells: only the ones under the Guest class heading
    def cls(m):
        v = {"Regular": "Repeat guest", "Corporate": "CIP", "VIP": "VIP-C"}.get(m.group(3), m.group(3))
        return m.group(1) + v + m.group(4)
    html = re.sub(r'(data-label="Guest class"[^>]*>)()(Regular|Corporate|VIP)(</td>)', lambda m: m.group(1) + {"Regular": "Repeat guest", "Corporate": "CIP", "VIP": "VIP-C"}[m.group(3)] + m.group(4), html)
    html = re.sub(r'(data-label="(?:Payment mode|Mode)"[^>]*>)Card(<)', r"\1Credit / debit card\2", html)
    html = re.sub(r'(data-label="Reason"[^>]*>)Guest cancelled before arrival(<)', r"\1Guest did not arrive\2", html)
    for old, new in AGENTS.items():
        html = html.replace(old, new)
    if "rs-14" in name:
        html = html.replace("Tax inclusive (GST worked out backwards)", "GST included")
    if "rs-05" in name:
        html = html.replace("<option>Re-accommodate guest (WALKGUEST)</option>", "<option>Re-accommodate guest</option>")
        html = html.replace("<option>Likely cancellations / no-shows on these dates</option>", "<option>Likely cancellations / no-shows</option>")
    if "rs-28" in name:
        html = html.replace("Meera Pillai", "Meera Prem").replace("Vikram Nair", "Vikram Nathan")
    if html != n0:
        counts["cells"] = counts.get("cells", 0) + 1
    return html


def main():
    counts = {}
    changed = 0
    for f in RS:
        s = f.read_text(encoding="utf-8")
        labels = {m.group(1): clean(m.group(2)) for m in LABEL_FOR.finditer(s)}
        t = rewrite_select(s, labels, counts)
        t = cell_fixes(t, str(f), counts)
        if t != s:
            f.write_text(t, encoding="utf-8", newline="")
            changed += 1
            print("changed", f.relative_to(ROOT))
    print(changed, "files changed", counts)


if __name__ == "__main__":
    main()

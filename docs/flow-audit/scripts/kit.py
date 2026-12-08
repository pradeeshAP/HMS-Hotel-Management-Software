"""Shared helpers for the dead-end fixes. Every insert carries data-flow="<key>" so a script can run twice safely."""
import datetime as dt, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[3]


def rd(p):
    return (ROOT / p).read_text(encoding="utf-8")


def wr(p, s):
    (ROOT / p).write_text(s, encoding="utf-8", newline="")


def close_of(s, start, tag="div"):
    """index just after the </tag> that closes the <tag ...> opening at start"""
    rx = re.compile(rf"<{tag}\b|</{tag}>")
    depth = 0
    for m in rx.finditer(s, start):
        depth += 1 if m.group(0)[1] != "/" else -1
        if depth == 0:
            return m.end()
    raise ValueError("no close")


def has(s, key):
    return f'data-flow="{key}"' in s


def options(vals, sel=None):
    return "".join(f'<option{" selected" if v == sel else ""}>{v}</option>' for v in vals)


def field_text(label, name, ph="", hint=""):
    h = f'<span class="field__hint">{hint}</span>' if hint else ""
    return f'<label class="field"><span class="field__label">{label}</span><input class="field__input" name="{name}" placeholder="{ph}">{h}</label>'


def field_select(label, vals, sel=None, hint=""):
    h = f'<span class="field__hint">{hint}</span>' if hint else ""
    return f'<label class="field"><span class="field__label">{label}</span><select class="field__input field__input--select">{options(vals, sel)}</select>{h}</label>'


# ---- demo facts read from the setup screens --------------------------------
TYPES = {
    "GDLX": dict(name="Garden Deluxe Room", base=2, maxo=4, ad=3, ch=2, bed="King or twin", view="Garden view", area=30, feat="Wi-Fi, air conditioning, tea / coffee maker, work desk", rate=8799),
    "PDLX": dict(name="Pool Deluxe Room", base=2, maxo=4, ad=3, ch=2, bed="King or twin", view="Pool view", area=32, feat="Wi-Fi, air conditioning, tea / coffee maker, work desk", rate=9299),
    "DLXS": dict(name="Deluxe Suite", base=2, maxo=4, ad=3, ch=2, bed="King", view="Pool view", area=55, feat="Wi-Fi, air conditioning, work desk, lounge, bathtub", rate=15999),
    "PRMS": dict(name="Premium Suite", base=2, maxo=5, ad=4, ch=2, bed="King", view="Pool view", area=75, feat="Wi-Fi, air conditioning, work desk, lounge, dining nook, bathtub", rate=26399),
}
CH_ALL = "Aviv app and website, Booking.com, Agoda, Expedia, MakeMyTrip / Goibibo, EaseMyTrip, Trip.com"
PLANS = {
    "BAR-CP": dict(name="Best available rate – with breakfast", type="Best available", meal="CP", inc="Breakfast, Wi-Fi", vis="Everyone", rule="Stored prices (base)", ch=CH_ALL),
    "BAR-EP": dict(name="Best available rate – room only", type="Best available", meal="EP", inc="Wi-Fi", vis="Everyone", rule="Same as BAR-CP", ch=CH_ALL),
    "BAR-MAP": dict(name="Best available rate – breakfast and dinner", type="Best available", meal="MAP", inc="Breakfast, dinner, Wi-Fi", vis="Everyone", rule="Same as BAR-CP", ch=CH_ALL),
    "BAR-AP": dict(name="Best available rate – all meals", type="Best available", meal="AP", inc="Breakfast, lunch, dinner, Wi-Fi", vis="Everyone", rule="Same as BAR-CP", ch=CH_ALL),
    "CLUB": dict(name="Member rate", type="Member", meal="CP", inc="Breakfast, Wi-Fi, late check-out on request", vis="Aviv Club members", rule="BAR-CP −10%", ch="Aviv app and website"),
    "ADV15": dict(name="Advance purchase – 15% off", type="Advance purchase", meal="CP", inc="Breakfast, Wi-Fi", vis="Everyone", rule="BAR-CP −15%", cancel="Non-refundable", adv="Full payment at booking", ahead=14, ch=CH_ALL),
    "CORP": dict(name="Corporate rate", type="Corporate", meal="CP", inc="Breakfast, Wi-Fi", vis="Corporate accounts", rule="BAR-CP −12%", adv="Company credit – no advance", ch="Direct only"),
    "AGENT": dict(name="Travel agent net rate", type="Travel agent", meal="CP", inc="Breakfast, Wi-Fi", vis="Travel agents", rule="BAR-CP −18%", adv="Company credit – no advance", ch="Direct only"),
    "GROUP": dict(name="Group rate", type="Group", meal="CP", inc="Breakfast, Wi-Fi", vis="Staff only", rule="BAR-CP −20%", cancel="Group – staged charges", adv="Group – 25% at confirmation", ch="Direct only"),
    "PKG-AYUR": dict(name="Ayurveda retreat package", type="Package", meal="MAP", inc="Breakfast, dinner, Wi-Fi, daily Ayurveda therapy", vis="Everyone", rule="BAR-CP + ₹3,800", minst=3, ch="Aviv app and website"),
    "COMP": dict(name="Complimentary", type="Complimentary", meal="CP", inc="Room only for the guest named, no charge", vis="Staff only", rule="BAR-CP −100%", adv="Company credit – no advance", ch="Direct only"),
}
for p in PLANS.values():
    p.setdefault("cancel", "Standard – free until 72 hours")
    p.setdefault("adv", "Standard – one night advance")
    p.setdefault("ahead", 0)
    p.setdefault("minst", 1)
ADDONS = {
    "EXTRABED": dict(n="Extra bed", basis="per night", gst=18, dept="Housekeeping", outlet="–", post="Daily", notice=0, maxd="–"),
    "BKFAST": dict(n="Breakfast", basis="per person per night", gst=5, dept="F&B", outlet="Travancore Restaurant", post="Daily", notice=0, maxd="–"),
    "TRANSFER": dict(n="Airport transfer (one way)", basis="per item", gst=18, dept="Transport", outlet="–", post="On the date", notice=6, maxd="8"),
    "GALA": dict(n="Gala dinner", basis="per person", gst=5, dept="F&B", outlet="Periyar Hall", post="On the date", notice=48, maxd="120"),
    "AYURSESS": dict(n="Ayurveda therapy session", basis="per person", gst=18, dept="Spa", outlet="Ayurvedic Centre", post="On the date", notice=12, maxd="12"),
    "SEAFOOD": dict(n="Seafood Grill dinner", basis="per person", gst=5, dept="F&B", outlet="Seafood Grill", post="On the date", notice=4, maxd="40"),
    "EARLYCI": dict(n="Early check-in", basis="per stay", gst=18, dept="Front office", outlet="–", post="At check-in", notice=0, maxd="–"),
    "LATECO": dict(n="Late check-out (until 18:00)", basis="per stay", gst=18, dept="Front office", outlet="–", post="At check-out", notice=0, maxd="–"),
    "CAKE": dict(n="Celebration cake", basis="per item", gst=5, dept="F&B", outlet="Travancore Restaurant", post="On the date", notice=24, maxd="10"),
}
STATES = ["Andaman & Nicobar Islands (35)", "Andhra Pradesh (37)", "Arunachal Pradesh (12)", "Assam (18)", "Bihar (10)", "Chandigarh (04)", "Chhattisgarh (22)", "Dadra & Nagar Haveli and Daman & Diu (26)", "Delhi (07)", "Goa (30)", "Gujarat (24)", "Haryana (06)", "Himachal Pradesh (02)", "Jammu & Kashmir (01)", "Jharkhand (20)", "Karnataka (29)", "Kerala (32)", "Ladakh (38)", "Lakshadweep (31)", "Madhya Pradesh (23)", "Maharashtra (27)", "Manipur (14)", "Meghalaya (17)", "Mizoram (15)", "Nagaland (13)", "Odisha (21)", "Puducherry (34)", "Punjab (03)", "Rajasthan (08)", "Sikkim (11)", "Tamil Nadu (33)", "Telangana (36)", "Tripura (16)", "Uttar Pradesh (09)", "Uttarakhand (05)", "West Bengal (19)"]
TITLES = ["Mr", "Ms", "Mrs", "Miss", "Dr", "Prof", "Capt", "Mx"]
LANGS = ["English", "Malayalam", "Hindi", "Tamil", "Arabic", "German", "French", "Other"]
MODES = ["Cash", "Credit / debit card", "UPI", "Payment link", "Bank transfer (NEFT / RTGS)", "Cheque", "Company credit (bill to company)", "OTA prepaid / virtual card", "Corporate prepaid", "Gift voucher"]

# ---- season / restriction calendar (RSS-09, RSS-10) --------------------------
D = dt.date
SEASONS = [(D(2026, 6, 1), D(2026, 9, 30), "Monsoon"), (D(2026, 10, 1), D(2026, 12, 19), "Regular"), (D(2026, 12, 20), D(2027, 1, 5), "Peak"), (D(2027, 1, 6), D(2027, 3, 31), "Regular"), (D(2027, 4, 1), D(2027, 5, 31), "Shoulder"), (D(2027, 6, 1), D(2027, 9, 30), "Monsoon"), (D(2027, 10, 1), D(2027, 12, 19), "Regular")]
SPECIAL = [(D(2026, 11, 8), D(2026, 11, 9), "Diwali", 2), (D(2026, 12, 24), D(2026, 12, 26), "Christmas", 2), (D(2026, 12, 30), D(2026, 12, 31), "New Year gala", 2), (D(2027, 4, 14), D(2027, 4, 15), "Vishu", 0), (D(2027, 9, 10), D(2027, 9, 14), "Onam", 0)]


def season(d):
    for a, b, n in SEASONS:
        if a <= d <= b:
            return n
    return "–"


def special(d):
    for a, b, n, m in SPECIAL:
        if a <= d <= b:
            return n, m
    return "", 0


def restrict(d):
    """min stay text, closed to arrival text, closed to departure text, stop-sell text for a date"""
    mn = ""
    if D(2026, 12, 30) <= d <= D(2026, 12, 31) or D(2026, 12, 24) <= d <= D(2026, 12, 25):
        mn = "2"
    elif D(2026, 11, 11) <= d <= D(2026, 11, 18):
        mn = "2 DLXS"
    s = special(d)
    if s[1] and not mn:
        mn = str(s[1])
    cta = "ADV15" if D(2026, 10, 22) <= d <= D(2027, 10, 22) and d.weekday() in (4, 5) else ""
    stop = "PRMS" if D(2026, 12, 21) <= d <= D(2026, 12, 24) else ""
    return mn, cta, "", stop

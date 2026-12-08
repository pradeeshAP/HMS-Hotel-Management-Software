"""Click round 2026-11-05, part 2: actions that need details opened only the generic 'Done' message.
Each now opens a pop-up with the fields it needs. Saving still ends on 'Done' (no backend), except the
rule pop-up of RSS-12, which goes back to the policy it was opened from. Idempotent."""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from fix_add_forms import ROOT, modal  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
ROOMS = ["GDLX · Garden Deluxe Room", "PDLX · Pool Deluxe Room", "DLXS · Deluxe Suite", "PRMS · Premium Suite"]
PLANS = ["EP · Room only", "CP · With breakfast", "MAP · Breakfast and one meal", "AP · All meals"]
SEASONS = ["Shoulder", "Monsoon", "Regular", "Peak"]
EXISTS = ["Replace it", "Keep the existing rate", "Ask me for each line"]


def relink(t, label, new, only_in=None):
    """Point every '#flow-done' link with this exact text at the new pop-up."""
    n = [0]

    def sub(m):
        txt = re.sub(r"<svg.*?</svg>|<[^>]+>|\s+", " ", m.group(3), flags=re.S).strip()
        if txt != label:
            return m.group(0)
        n[0] += 1
        return f'<a{m.group(1)}href="#{new}"{m.group(2)}>{m.group(3)}</a>'

    t = re.sub(r'<a\b([^>]*?)href="#flow-done"([^>]*)>(.*?)</a>', sub, t, flags=re.S)
    return t, n[0]


def insert(t, html):
    k = t.index('<div class="modal modal--sm" id="flow-done"')
    # a pop-up form must not end up inside a page form
    before = t[:k]
    assert len(re.findall(r"<form\b", before)) == before.count("</form>"), "flow-done sits inside a form"
    return t[:k] + html + t[k:]


FORMS = [
    ("reservation/rs-18-guest-profile/index.html", "Add note", "rs18-add-note", "Add note", "A note on this guest's profile, carried into their next stays.", "Save note", [
        dict(label="Note", req=1, type="textarea"),
        dict(label="Show to department", type="select", options=["Front office", "Housekeeping", "F&amp;B", "Spa", "Transport"], hint="Departments of Special Request Codes (RSS-19)."),
        dict(label="Alert at check-in", type="select", options=["No", "Yes"]),
    ]),
    ("reservation/rs-05-new-reservation/index.html", "Add another room", "rs05-add-room", "Add another room", "Up to 5 rooms on one booking; for 6 or more, make it a group reservation.", "Add room", [
        dict(label="Room type", req=1, type="select", options=ROOMS),
        dict(label="Meal plan", req=1, type="select", options=PLANS),
        dict(label="Adults", req=1, type="number", ph="2"),
        dict(label="Children", type="number", ph="0", hint="Children up to 11 stay free in existing beds (2 at most)."),
        dict(label="Extra bed", type="select", options=["No", "Yes"]),
        dict(label="Guest in this room", ph="Leave empty if it is the main guest"),
    ]),
    ("reservation/rs-10-payments-and-deposits/index.html", "Record payment", "rs10-record", "Record payment", "A payment received against a booking. Card numbers are never stored.", "Save payment", [
        dict(label="Booking number", req=1, ph="FK10006"),
        dict(label="Kind", req=1, type="select", options=["Advance", "Deposit", "Balance"]),
        dict(label="Mode", req=1, type="select", options=["Cash", "Credit / debit card", "UPI", "Payment link", "Bank transfer", "Cheque"], hint="Payment modes of RSS-23."),
        dict(label="Amount (₹)", req=1, type="number", ph="0"),
        dict(label="Provider reference", ph="UPI, bank or terminal reference"),
        dict(label="Remarks"),
    ]),
    ("reservation/rs-14-group-reservation/index.html", "Upload rates", "rs14-upload", "Upload group rates", "One Excel or CSV file with every room category, meal plan and occupancy.", "Check and upload", [
        dict(label="File", req=1, type="file"),
        dict(label="When a rate already exists", type="select", options=EXISTS),
    ]),
    ("reservation/rs-15-rooming-list/index.html", "Add a row", "rs15-add-row", "Add a row", "One more guest on this rooming list.", "Add row", [
        dict(label="Guest name", req=1, ph="Full name"),
        dict(label="Mobile", req=1, type="tel", ph="+91 90000 00000"),
        dict(label="Room type", req=1, type="select", options=ROOMS),
        dict(label="Arrival", req=1, type="date"),
        dict(label="Departure", req=1, type="date"),
        dict(label="Sharing with", ph="Name of the other guest, if any"),
    ]),
    ("reservation/rs-19-company-travel-agent-account/index.html", "Copy from another season", "rs19-copy-season", "Copy from another season", "Fill this season's rates from another season of the same account.", "Copy rates", [
        dict(label="Copy from", req=1, type="select", options=SEASONS),
        dict(label="Copy to", req=1, type="select", options=SEASONS),
        dict(label="Change by (%)", type="number", ph="0", hint="0 copies the rates as they are; -10 makes them 10 % lower."),
        dict(label="When a rate already exists", type="select", options=EXISTS),
    ]),
    ("reservation/rs-25-room-allocation/index.html", "Swap rooms", "rs25-swap", "Swap rooms", "Exchange rooms between the ticked booking and another arrival.", "Confirm swap", [
        dict(label="Swap with booking", req=1, ph="FK10006"),
        dict(label="Reason", req=1, type="select", options=["Guest asked for another room", "Room problem", "Re-planning allocations", "Other"]),
    ]),
    ("setup/rss-02-hotel-details/index.html", "Upload a rate sheet", "rss02-upload-rates", "Upload a rate sheet", "One Excel or CSV file with the rate of each room type and meal plan.", "Check and upload", [
        dict(label="File", req=1, type="file"),
        dict(label="Effective from", req=1, type="date"),
        dict(label="When a rate already exists", type="select", options=EXISTS),
    ]),
    ("setup/rss-15-sources-segments-and-channels/index.html", "New account type", "rss15-new-account-type", "New account type", "Used on Corporate (RS-19): decides which details the account form asks for.", "Save account type", [
        dict(label="Code", req=1, ph="For example CLUB"),
        dict(label="Account type", req=1, ph="For example Sports club"),
        dict(label="Details asked for", type="textarea"),
        dict(label="Default rates", ph="For example % off BAR"),
        dict(label="Commission", ph="For example 10 % · TDS 2 %, or –"),
        dict(label="Status", type="select", options=["Active", "Inactive"]),
    ]),
    ("setup/rss-18-guest-lists/index.html", "New guest class", "rss18-new-guest-class", "New guest class", "Shown on the arrival list (FD-02) and the room allocation list (RS-09).", "Save guest class", [
        dict(label="Code", req=1, ph="For example CREW"),
        dict(label="Guest class", req=1, ph="For example Airline crew"),
        dict(label="How it is given", req=1, type="select", options=["Automatic, from the booking", "Chosen on the guest profile"]),
        dict(label="Shown on", ph="For example Arrivals, allocation"),
        dict(label="Status", type="select", options=["Active", "Inactive"]),
    ]),
]


def rss12():
    """'Add a rule' sits inside each policy pop-up, so its pop-up returns to that policy."""
    p = ROOT / "setup/rss-12-cancellation-and-no-show-policies/index.html"
    t = p.read_text(encoding="utf-8")
    add, count = "", 0
    pos = 0
    out = ""
    for m in re.finditer(r'<a\b([^>]*?)href="#flow-done"([^>]*)>((?:(?!</a>).)*?Add a rule\s*)</a>', t, re.S):
        parent = re.findall(r'<div class="modal[^"]*" id="([^"]+)"', t[: m.start()])[-1]
        mid = f"rss12-rule-{parent}"
        out += t[pos : m.start()] + f'<a{m.group(1)}href="#{mid}"{m.group(2)}>{m.group(3)}</a>'
        pos = m.end()
        h = modal(mid, "Add a rule", "One more charge step for this policy.", "Add rule", [
            dict(label="Hours before arrival (from)", req=1, type="number", ph="24"),
            dict(label="Charge", req=1, type="select", options=["None (free)", "Nights", "Percent of stay"]),
            dict(label="Amount", type="number", ph="0", hint="Number of nights, or the percent of the stay."),
        ], t)
        add += h.replace('href="#"', f'href="#{parent}"').replace('href="#flow-done"', f'href="#{parent}"')
        count += 1
    if count:
        t = out + t[pos:]
        t = insert(t, add)
        p.write_text(t, encoding="utf-8", newline="")
    return count


def rss18_edit():
    """The one list row whose Edit had no pop-up of its own: clone a sibling's."""
    p = ROOT / "setup/rss-18-guest-lists/index.html"
    t = p.read_text(encoding="utf-8")
    if 'id="RSS-P15-pref-accessible"' in t or 'aria-label="Edit Accessible room">' not in t:
        return 0
    # relink first: the positions below must be worked out on the final text
    t = t.replace('href="#flow-done" data-opens="RSS-P15" aria-label="Edit Accessible room"', 'href="#RSS-P15-pref-accessible" data-opens="RSS-P15" aria-label="Edit Accessible room"')
    m = re.search(r'href="#(RSS-P15-[^"]+)"[^>]*aria-label="Edit Late check-out"', t)
    src = m.group(1)
    i = t.index(f'<div class="modal" id="{src}"')
    j = t.index("</form>", i)
    j = t.index("</div>", j) + 6
    b = t[i:j].replace(src, "RSS-P15-pref-accessible")
    b = b.replace("Late check-out", "Accessible room").replace('value="LATECO"', 'value="ACCESSIBLE"')
    b = re.sub(r'\bid="f(\d+)"', r'id="fa\1"', b)
    b = re.sub(r'\bfor="f(\d+)"', r'for="fa\1"', b)
    t = t[:j] + b + t[j:]
    p.write_text(t, encoding="utf-8", newline="")
    return 1


def main():
    for path, label, mid, title, desc, save, fields in FORMS:
        p = ROOT / path
        t = p.read_text(encoding="utf-8")
        t, n = relink(t, label, mid)
        if f'id="{mid}"' not in t:
            t = insert(t, modal(mid, title, desc, save, fields, t))
        if n or f'href="#{mid}"' in t:
            p.write_text(t, encoding="utf-8", newline="")
        print(f"{path.split('/')[1]:44} {label:28} relinked {n}")
    print("RSS-12 rule links", rss12())
    print("RSS-18 Edit Accessible", rss18_edit())


if __name__ == "__main__":
    main()

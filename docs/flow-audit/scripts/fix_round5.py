"""Last small items after the recheck."""
from kit import *
import glob


def sub(p, a, b, regex=False):
    s = rd(p)
    s2 = re.sub(a, b, s) if regex else s.replace(a, b)
    if s2 != s:
        wr(p, s2)


for a, b in (("Steward 1", "Vipin R"), ("Steward 2", "Anju M"), ("Steward 3", "Rajan P")):
    sub("restaurant-pos/rt-09-open-checks/index.html", f">{a}<", f">{b}<")
for p in glob.glob(str(ROOT / "linen-and-amenities/ln-05*/index.html")) + glob.glob(str(ROOT / "linen-and-amenities/ln-r02*/index.html")):
    sub(pathlib.Path(p).relative_to(ROOT).as_posix(), r"<option([^>]*)>Torn</option>", r"<option\1>Tear</option>", True)
sub("reservation/rs-19-company-travel-agent-account/index.html", "Group / conference", "Conference &amp; events")
sub("housekeeping/hk-09-room-inspection/index.html", r"<option([^>]*)>TV / IT</option>", r"<option\1>IT / TV / Wi-Fi</option>", True)


def add_row(p, marker, row):
    s = rd(p)
    if marker in s:
        return
    i = s.find('data-flow="lists-used"')
    j = s.find("</tbody>", i)
    wr(p, s[:j] + row + s[j:])


def row(a, b, c):
    return f'<tr><td class="dt__td" data-label="List" data-w2 data-t>{a}</td><td class="dt__td" data-label="Values" data-w2>{b}</td><td class="dt__td" data-label="Used on" data-w2>{c}</td></tr>'


add_row("setup/rss-15-sources-segments-and-channels/index.html", "Account detail lists", row("Account detail lists", "Travel association: TAAI, IATO, ADTOI, TAFI, Kerala Travel Mart Society · Government level: Central government, State government, Local body, Defence · Payment through: Treasury, PFMS · Airline crew rate · Rate basis: Fixed rate per room type, Discount off BAR, Use a rate plan as it is", "RS-19"))
add_row("housekeeping-setup/hks-11-housekeeping-codes/index.html", "Other choices", row("Other choices", "Key type: Section key (HKS-12) · Discrepancy type: Person count, Occupied vs vacant, Skip / sleep · Deep-clean job: Minibar clean", "HK-10, HK-16, HK-22, HK-R04"))

# FD-02 and FD-14 "Assign" links to a booking RS-09 has no panel for: open the screen itself
s9 = rd("reservation/rs-09-room-assignment/index.html")
ids = set(re.findall(r'id="(FK\d{5})"', s9))
for p in ("front-desk/fd-02-arrivals/index.html", "front-desk/fd-14-departures/index.html", "reservation/rs-25-room-allocation/index.html", "reservation/rs-26-expected-arrivals/index.html"):
    s = rd(p)
    s2 = re.sub(r'href="/reservation/rs-09-room-assignment/#(FK\d{5})"', lambda m: m.group(0) if m.group(1) in ids else 'href="/reservation/rs-09-room-assignment/"', s)
    if s2 != s:
        wr(p, s2)
print("ok")

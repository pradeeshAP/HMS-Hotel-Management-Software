#!/usr/bin/env python3
"""Partner reference numbers for OTA bookings: one map (existing refs + generated), shown on RS-06, RS-07, FD-02 summary, RS-23 header."""
import re, json, sys
from pathlib import Path
ROOT = Path(r"D:/PMS (OR) HMS/live screens")
PREFIX = {"Booking.com": "BO", "Agoda": "AG", "Expedia": "EX", "MakeMyTrip / Goibibo": "MM", "MakeMyTrip": "MM", "Goibibo": "MM",
          "EaseMyTrip": "EM", "Trip.com": "TR", "Cleartrip": "CT"}

def read(p):
    return (ROOT / p).read_text(encoding="utf-8")

def write(p, t):
    (ROOT / p).write_text(t, encoding="utf-8", newline="")

refs = {}   # FK -> (channel, ref)
# 1 existing: RS-23
b = read("reservation/rs-23-channel-booking-queue/index.html")
for m in re.finditer(r'<tr style="--k0[^>]*>(.*?)</tr>', b, re.S):
    r = m.group(1)
    a = re.search(r'<strong>([A-Z0-9-]+)</strong>\s*<small>([^<]+)</small>', r)
    f = re.search(r'#(FK\d+)', r)
    if a and f and a.group(2) in PREFIX:
        refs.setdefault(f.group(1), (a.group(2), a.group(1)))
# 2 existing: FD-02 table
t = read("front-desk/fd-02-arrivals/index.html")
for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', t, re.S):
    r = m.group(1)
    f = re.search(r'(FK\d+)', r)
    c = re.search(r'data-label="Caller information"[^>]*>([^<]*)<', r)
    if f and c:
        mm = re.search(r'^(.*?) · ref ([A-Z]{2}-\d+)', c.group(1).strip())
        if mm:
            refs.setdefault(f.group(1), (mm.group(1), mm.group(2)))
# 3 existing: RS-07
t7 = read("reservation/rs-07-reservation-details/index.html")
for m in re.finditer(r'<div class="variant v-(FK\d+)', t7):
    pass
vs = [(m.start(), m.group(1)) for m in re.finditer(r'<div class="variant v-(FK\d+)', t7)]
agent = {}
for i, (s, fk) in enumerate(vs):
    e = vs[i + 1][0] if i + 1 < len(vs) else len(t7)
    seg = t7[s:e]
    m = re.search(r'<dt>Partner reference no\.</dt><dd class="num">([A-Z]{2}-\d+) <span class="field__hint">([^·<]+?) ·', seg)
    if m:
        refs.setdefault(fk, (m.group(2).strip(), m.group(1)))
    a = re.search(r'<dt>Agent / corporate</dt><dd>([^<]*)</dd>', seg)
    if a:
        agent[fk] = a.group(1)

def gen(fk, ch):
    n = int(fk.split("-")[1])
    d = (n * 2654435761 + 97531) % 10**9
    return "%s-%09d" % (PREFIX[ch], d)

# every OTA booking in RS-07 gets one
for fk, ch in agent.items():
    if ch in PREFIX and fk not in refs:
        refs[fk] = (ch, gen(fk, ch))
print("partner references:", len(refs))
json.dump(refs, open(r"C:/Users/prade/AppData/Local/Temp/claude/32055b4bb70b3c64/9ade26d5-8c8d-4dce-9438-1e74f2c0dad3/scratchpad/partner_refs.json", "w"))

# ---------------- RS-07
cnt = 0
out = []
pos = 0
for i, (s, fk) in enumerate(vs):
    e = vs[i + 1][0] if i + 1 < len(vs) else len(t7)
    seg = t7[s:e]
    if fk in refs and "Partner reference no." not in seg:
        ch, ref = refs[fk]
        new = re.sub(r'(<dt>Agent / corporate</dt><dd>[^<]*</dd>)',
                     lambda m: m.group(1) + '<dt>Partner reference no.</dt><dd class="num">%s <span class="field__hint">%s · received from the channel manager</span></dd>' % (ref, ch), seg, count=1)
        if new != seg:
            cnt += 1
            seg = new
    out.append(t7[pos:s]); out.append(seg); pos = e
out.append(t7[pos:])
t7n = "".join(out)
write("reservation/rs-07-reservation-details/index.html", t7n)
print("RS-07 updated:", cnt)

# ---------------- RS-06 hints under the booking number
p6 = "reservation/rs-06-reservation-search-list/index.html"
t6 = read(p6)
n6 = [0]
def f6(m):
    fk, ch = m.group(1), m.group(2)
    if fk in refs and ch in PREFIX and " · " not in ch:
        n6[0] += 1
        return m.group(0).replace('<span class="field__hint">%s</span>' % ch, '<span class="field__hint">%s · %s</span>' % (ch, refs[fk][1]))
    return m.group(0)
t6 = re.sub(r'<strong>(FK\d+)</strong></a><br><span class="field__hint">([^<]+)</span>', f6, t6)
t6 = t6.replace('placeholder="Search bookings, guests, mobile or email"', 'placeholder="Search booking no., partner reference, guest, mobile or email"')
write(p6, t6)
print("RS-06 hints:", n6[0])

# ---------------- FD-02 summary windows: partner reference row where missing
p2 = "front-desk/fd-02-arrivals/index.html"
t2 = read(p2)
n2 = [0]
def f2(m):
    blk = m.group(0)
    fk = m.group(1)
    if fk in refs and "Partner ref." not in blk:
        ch, ref = refs[fk]
        new = re.sub(r'(<dt>Booking</dt>\s*<dd>.*?</dd>)', lambda x: x.group(1) + ' <dt>Partner ref.</dt> <dd class="num">%s <span class="field__hint">%s · from the channel manager</span></dd>' % (ref, ch), blk, count=1, flags=re.S)
        if new != blk:
            n2[0] += 1
            return new
    return blk
t2 = re.sub(r'<div class="modal modal--drawer" id="sum-(FK\d+)".*?(?=<div class="modal modal--drawer" id="sum-FK|</main>)', f2, t2, flags=re.S)
write(p2, t2)
print("FD-02 summaries:", n2[0])

# ---------------- RS-23 heading of the first column
p23 = "reservation/rs-23-channel-booking-queue/index.html"
t23 = read(p23)
# the first table header 'Booking' (sortable header label)
m = re.search(r'(<th scope="col"[^>]*>.*?<label class="srt-l[^>]*>)(Booking)(</label>)', t23, re.S)
if m and "Partner reference" not in t23:
    pass
print("done")

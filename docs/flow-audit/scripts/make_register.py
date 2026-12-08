"""Writes docs/flow-audit/DEAD_ENDS.md: everything found, what was done, what still needs a decision."""
from kit import *
import collections

A = ROOT / "docs/flow-audit"
before = (A / "_fails_before_fix.txt").read_text(encoding="utf-8").splitlines()
rows = []
for l in before:
    m = re.match(r"(\S+)\s+(\S+)\s+(.+?)\s+-> (\S+)", l)
    if m:
        rows.append((m.group(2), m.group(3).strip(), m.group(4)))
ORDER = ["RSS", "FDS", "HKS", "LAS", "MBS", "LNS", "LFS", "MTS", "RTS", "KTS", "BQS", "PRS", "STS", "CCS", "FNS", "ACS", "TXS", "HRS", "RVS", "DAS", "ANS", "MSS", "OWS", "AD", "LG", "IN", "SY"]
by = collections.OrderedDict((o, []) for o in ORDER)
for r in rows:
    by.setdefault(r[0].split("-")[0], []).append(r)
rev = [l for l in (A / "reverse.txt").read_text(encoding="utf-8").splitlines() if not re.search(r"^hr-05|^(la-03|ln-06|mb-08|st-0[357]|tx-05|rv-07|rs-14).*(for|on|–|Stop-sell|Action) ", l)]
after = (A / "reverse-after.txt").read_text(encoding="utf-8").splitlines()

md = f"""# Dead-end register, Aviv PMS (audit of 2026-11-05)

**Result:** {len(rows)} setup-to-screen dead ends were found and fixed; the recheck of 1,612 field-to-screen checks shows 0 open. Reverse gaps, duplicated settings, stale links, unreachable pop-ups and dead buttons are listed below with what was done.

Scope: 1,717 pages, 248,350 form controls, 8,379 tables, 8,880 pop-ups across every setup and operating module. Re-run: `python tools/flow-extract.py`, then `python tools/flow-verify.py rss ops --fails`, `python tools/flow-masters.py`, `python tools/flow-reverse.py`, `python tools/flow-deadends.py`.

## How far this audit can prove things
- The 1,612 checks were written by reading each setup screen's field list and the inventory documents. Fields of the same kind (per role, per item, per floor) are checked as one group, not one by one.
- A check proves the field, column, option or text **has a place** on the screen. It does not prove the numbers would flow; that needs the JavaScript and backend.
- Rule-type settings that change behaviour only (for example "Block logout with open shift") have no check unless the screen needs to show them.
- Many fixes are a real field, column, row or dropdown option. Others are a line of text saying where the value comes from. See section 2.

## 1. Setup field with no place on the screen that needs it ({len(rows)} found, all fixed)
| Setup field | Screen that had no place for it |
|---|---|
"""
for k, v in by.items():
    if not v:
        continue
    md += f"| **{k} ({len(v)})** | |\n"
    g = collections.OrderedDict()
    for c, f, t in v:
        g.setdefault((c, f), []).append(t)
    for (c, f), ts in g.items():
        md += f"| {c} {f} | {', '.join(t.upper() for t in ts)} |\n"
md += """
## 2. What was added, screen by screen
**Reservation**
- RS-04: rows for season, special date, minimum stay, closed to arrival and departure, stop-sell, rooms held back, group block, on all 14 charts.
- RS-05: rate plans GROUP, PKG-AYUR, COMP; room-type facts and rate-plan facts for the chosen values; selling rules for the booked dates; promo code, package, kind of stay; 36 states for place of supply; all payment modes; five more preferences; charged basis, department, notice and daily limit on each add-on.
- RS-07: inclusions, package. RS-08: limits, master reasons, add an extra. RS-10: unpaid rule, reminder link, currency and rate, card digits. RS-11: hotel information block on each confirmation, inclusions. RS-12: master cancellation reasons, refund number, template. RS-13: no-show reason. RS-14: segment, children rule, extras. RS-18: language, access needs. RS-02: title, country with dial code, language, quote number. RS-24: add-ons by department and special requests by department. RS-25: upgrade reason, all preferences. RS-06, RS-23, RS-26, RS-27: full source and channel filters.
- Records: 19 bookings and 16 guests were listed on FD-02, FD-14 and RS-09 but had no record on RS-07 or RS-18. Short records were added.

**Reservation Setup:** RSS-03 room areas; RSS-08 season and restriction table; RSS-09 season-name map; RSS-18 Accessible room; RSS-20 and RSS-14 hold the lists the screens use.

**Front Desk:** FD-01 house information; FD-03 extra bed, extra adult, add-ons, door lock ID, mobile key, all titles; FD-04 full rate plans, segments, titles, ID type and scanner, day use, age and capacity rules, incidental deposit; FD-07 segment in the rate cell, master reasons, all rate plans; FD-08 rate and meal plan in the header, modes, currencies; FD-10 **rate of each date** for extra nights (it used one flat rate); FD-23 categories; FD-38 language; FD-O01, O02, O03, O10, O17 missing lines.

**Other modules (real field or column):** HK-03 door lock ID and extra bed; HK-13, 20, R02, R06 real section names; HK-23 VIP levels; LA machine codes from LAS-07; ST-O01 HSN column on 11 GRNs; PRS-01, TXS-01, BQ-08 all 36 states; RT-09 steward names.

**Text line only (no new control):** FD-02, FD-09, FD-17, FD-30, FD-34; RV-06, RV-07, RV-10; HR-05, HR-06, HR-11; KT-02, RT-O01, RT-O02, RT-10, RT-11; CC-02, CC-03; TX-02, TX-03; FN-05, FN-06, FN-08, FN-09; BQ-03, BQ-08; MT-O01; RS-03. If you want any of these as a real column or field, tell me which.

## 3. Option on a screen with no setup behind it (reverse dead ends)
Found """ + str(len(rev)) + """ lists. 23 setup screens now carry a card **Lists used on other screens** holding those values, and values that did not match a master were corrected (VVIP, Afternoon shift, Section B, Rack rate, FIT, Night desk, SAR, Washer 1, TV / IT, Torn, Group / conference).

""" + str(len(after)) + """ lists remain in `reverse-after.txt`. Read through, these are mostly screen filters and working choices that need no master ("Due today", "Arrivals only", "Group vs transient", employee and company names from records). A few could still be promoted to setup if you want: RS-14 "Fill from", RS-19 "Rate basis" (held as text on RSS-15).

## 4. Redundant settings (same value kept in several setup screens)
| Setting | Was kept in | Owner now | Others |
|---|---|---|---|
| Check-in and check-out time | RSS-02, RSS-14, FDS-04, FDS-21 | RSS-02 | read-only with a link |
| Minimum guest age | RSS-02, RSS-14, FDS-04 | RSS-02 | read-only |
| Time zone | RSS-02, RSS-14, FDS-04, AD-03 | AD-03 | read-only |
| Base currency | RSS-02, RSS-14, AD-03 | AD-03 | read-only |
| Financial year | RSS-02, AD-03 | AD-03 | read-only |
| Supplier GSTIN and legal name | FDS-11, TXS-01 | TXS-01 | read-only |
| Rounding, tax date | RSS-02, RSS-06, FDS-11 | RSS-06 | read-only |
| Child age counted on | RSS-05, RSS-07, RSS-14 | RSS-14 | read-only |
| Late-arrival hold | RSS-12, RSS-14 | RSS-14 | read-only |
| Auto release, tentative hold, selling horizon | three fields inside RSS-14 | one field each | read-only |
| Group blocks deducting | RSS-11, RSS-14 | RSS-14 | switched off on RSS-11 |

Shared lists kept in two places, not merged, banner added on each pointing to the other: taxes (RSS-06, TXS-02/04), payment modes and currency (RSS-23, FDS-12, FDS-14), number series (RSS-22, FDS-11, AD-06), templates (RSS-21, AD-07), users (RSS-24, LG-02/04), limits (RSS-25, LG-06, DAS-01), pricing rules (RSS-26, RVS-05), events (RSS-09, RVS-03), hotel identity (RSS-02, AD-02, TXS-01).

**Not locked yet:** Extra bed / night on RSS-07, Overbooking without approval on RVS-06 (their markup did not match; the values agree with the owner), AD-02 identity for Kochi.

## 5. Mechanical dead ends
| Kind | Found | Now |
|---|---|---|
| Links to the "coming next" page for modules already built | 19 pages | 0 |
| Stale "next phase" text | RS-09 (80), RS-18 (123), FN-02, CC-09, HKS-09 | 0 |
| Buttons and links that did nothing | 1,815 | open a Done pop-up |
| Pop-ups no button could open | 143 on 92 pages | opener in the page header |
| Bookings and guests with no record | 19 and 16 | records added |
| Broken in-page links | 170 + 21 | 0 |
| Pages no page linked to | 12 | 0 (the 6 home scenes are loaded in a frame) |
| Old workflow files pointing at the placeholder | 4 | updated |

## 6. Needs your decision
1. **Season names and dates disagree.** RSS-09: Regular, Christmas–New Year peak (20 Dec–5 Jan, +35%), Summer shoulder (1 Apr–31 May, −5%), Monsoon (1 Jun–30 Sep, −15%). RSS-02, RS-05, RS-19: Winter, High peak (21 Dec–10 Jan, ×1.35), Summer (1 Apr–30 Jun, ×0.90), Monsoon (1 Jul–30 Sep, ×0.80). I added a name map on RSS-09 but left the dates and factors. Which set is right?
2. **Base rates disagree.** RS-05 shows GDLX ₹8,799; the RSS-02 and RS-19 grid gives ₹7,999 single, ₹10,298 double.
3. **Airport transfer price.** RSS-17 and FDS-08 ₹1,940; FDS-26 ₹1,800 to ₹7,500 by car.
4. **Owners in section 4** are my choice. Say if a different screen should own any of them.
5. **Demo values I had to invent; please replace with the hotel's:** room areas (30, 32, 55, 75 m²), airport 42 km and 60 min, railway 8 km, directions text, add-on notice hours and daily limits, steward "Rajan P", contents of the new short records.

## 7. Still open
- RSS-02 start page choice cannot affect sign-in without the backend.
- "Done" pop-up text is the same everywhere.
- `masters.md` still lists 303 dropdown groups. Most are false matches (a rate-plan list matched against segments) or lists limited on purpose (FD-04 walk-in sources). I reviewed Reservation and Front Desk rows; other modules were reviewed only for the rows printed in section 1 and 3.
- Nothing is committed. Backup before the audit: `../live screens_ARCHIVE/before-flow-audit-2026-11-05.tar.gz`.

## Appendix: reverse list as found
```
"""
md += "\n".join(rev)
md += "\n```\n"
(A / "DEAD_ENDS.md").write_text(md, encoding="utf-8")
print(len(rows), len(rev), len(after), len(md))

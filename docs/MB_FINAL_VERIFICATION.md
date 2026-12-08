# MB final verification – Minibar Module (2026-10-31)

| Item | Result |
|---|---|
| Tracker rows (`docs/MB_BUILD_TRACKER.md`) | **34 / 34 Done** with evidence – 9 main screens, 4 tabs (MB-03-1…4), 6 pop-ups (MB-P01…P06), 5 background processes (static equivalents + System notes), 3 outputs, 7 reports |
| Pages in `minibar/` | 19 folders (9 screens + 3 outputs + 7 reports), each `index.html` + its stylesheet; shared `css/aviv/minibar.css` (+ the housekeeping-family patterns of `laundry.css`) |
| JavaScript | 0 pages with `<script` (HTML + CSS only) |
| Links | `python tools/check-links.py`: 338 pages, 0 broken; `python tools/check-anchors.py minibar housekeeping`: 0 missing `#ids` |
| Workflows (Part F) | F1 … F4 + locks + reports – 14 / 14 click paths PASS (`docs/checks/mb-flows.txt`), see `docs/MB_FLOW_INDEX.md` |
| Navigation map | `docs/MB_NAVIGATION_MAP.md` (19 pages, ~590 entries, `tools/nav-map.py`) |
| Browser checks | MB-02 floor / type chips and views, MB-P01 room card + layout grid per room, MB-03 tabs and after-states, MB-P06 reason per batch; console clean |
| Screenshots | every screen and pop-up at 1440 px; tables fitted (MB-02 fixed columns, MB-P05 wrapping items) |

## Data consistency
* Posted lines = the 10 minibar postings already on FD-08 (folio, time, amount, GST); the FD-08 void of FK10050 = the Reversed line.
* Departures (13 rooms), in-house guests and folios from FD-07; complimentary rules, prices, layouts and limits from Minibar Setup.
* HK-03 minibar notes now show the room’s real MB line; HK-03 / FD-14 / FD-08 link into the module.

## Open links (modules not built yet)
ST-02 material requisition · DA-03 approvals (RS-20 used) · AN-P02 report schedule · HM-P03 phone count (HM skipped).

## Open items
* `site-map.html` does not exist – the navigation maps cover it.

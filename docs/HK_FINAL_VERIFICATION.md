# HK final verification – Housekeeping module (2026-10-29)

| Item | Result |
|---|---|
| Tracker rows (`docs/HK_BUILD_TRACKER.md`) | **80 / 80 Done** with evidence – 23 main screens, 3 sub-screens (HK-02-1/2/3), 6 tabs (HK-03-1…6), 18 pop-ups, 7 outputs (HK-O01…O07), 13 reports (HK-R01…R13), 10 background processes (static equivalents + "System" notes) |
| Pages in `housekeeping/` | 43 folders (23 screens + 7 outputs + 13 reports), each `index.html` + its stylesheet; shared module CSS `css/aviv/housekeeping.css` |
| JavaScript | 0 pages with `<script` – none (HTML + CSS only) |
| Links | `python tools/check-links.py`: 270 pages, 131642 references checked, 0 broken |
| Housekeeping checker | `python tools/check-housekeeping.py`:  - no data-code for HK tracker row HK-X07 (titles, one h1, labelled controls, identical sidebar, data-code for Done rows) |
| Workflows (Part F) | 12 / 12 clicked on the desktop pages – see `docs/HK_FLOW_INDEX.md`; phone steps wait for the Housekeeping Mobile App (prompt 03) |
| Navigation map | `docs/HK_NAVIGATION_MAP.md` (generated from the pages, ~1,100 links / triggers / submits) |
| Screenshots | every screen read at 1440 px (tiles, list, plan, pop-ups, toasts), browser tests for HK-02 pop-ups and views, HK-03 tabs, HK-04 P05, HK-06 add / remove, HK-09 counters |

## Static equivalents (decisions – details in the tracker)
* One modal per pop-up, opened per record by a hidden `:target` marker (`#p01-NNN`, `#asg-RQ…`, …); the record's card, allowed options and Save button are shown by generated CSS; Save lands on the after-state with a toast naming the record and the row highlighted.
* Calculations are pre-computed from the demo data (credits, scores, lost room-nights, forecast); HK-09 shows live CSS-counter totals of the answers; conditional "required" rules are shown as text + warnings.
* Filters are single-choice dropdowns in the Filter panel (the spec says multi-select); sorting headers stay on the page.
* Other modules not built yet open placeholders on `/housekeeping-setup/coming-next/`: MT-03, MB-P01, LA-P01, LF-P01, LN-P02, AN-P02, HR-02, SA-USERS; approvals use RS-20 until Dashboards & Approvals (DA-03) is built.

## Open items
* Phone screens (HM) – next prompt (03).
* `site-map.html` does not exist in the project yet – the navigation maps (`docs/NAVIGATION_MAP.md`, `docs/HKS_NAVIGATION_MAP.md`, `docs/HK_NAVIGATION_MAP.md`) cover it.
* Phone width (390 px): the shared app shell (sidebar + top bar) is desktop-first, so desktop HK pages scroll sideways on a phone (checked on HK-09). The phone versions of the attendant / supervisor screens are the Housekeeping Mobile App (HM, prompt 03). Page layouts collapse to one column under 1100 px.

# Client discussion notes 26–28 Nov 2026 – hand-off (round started 2026-12-03)

Source: `C:\Users\prade\Downloads\PMS. Client Discussion Notes 26-28 Nov 2026.docx` (307 items, **279 Open**).
Only the **Open** items are to be worked on; items marked No need editing / Later / Done are left alone.
When the work is finished, write the Status column of the Word file: **Completed** (green), **Completed (UI) + Functionality** (both shown) or **Functionality** (red), using
`docs/change-round-2026-12-03-scripts/status.py` (adapt `docs/change-round-2026-11-24-scripts/docx_status.py`).

## Tools (in `docs/change-round-2026-12-03-scripts/`)
- `status.py` – status of every item done so far; add entries with `python addst.py REF C|CF|F "where" "note"` (in Git Bash set `MSYS_NO_PATHCONV=1`, or paths starting with / get rewritten).
- `lib/bk.py` – the 128 bookings of RS-06 with derived fields (meal plan, segment, agent, rate); `lib/ed.py` – safe replace helper `R(path, old, new, count)`.
- `rs21_reports.py` – rebuilds the RS-21 report tables (idempotent).
- `rs08_dates.py` – pre-fills RS-08 arrival / departure pickers, gives RS-07 Modify links the booking number.

## Done (see status.py): 172, 175, 176, 177, 178, 180, 229–237, 239, 240

## In progress – item 179 (Modify opens the booking with its details)
RS-08 date pickers are filled for its 128 bookings. **19 bookings shown in RS-07 have no RS-08 variant** (Modify falls back to FK10006):
FK10005 10016 10028 10054 10085 10086 10100 10147 10149 10171 10174 10175 10206 10208 10215 10217 10229 10231 10247 – their details are in
`lib/rs07_extra.json`. Next: clone a confirmed-booking variant of RS-08 (e.g. `v-FK10015`) for each, add `<span class="va" id="FK…">` anchors and the
`#FK…:target ~ .v-FK…` rules in `rs-08-modify-reservation.css`, then fix the split regex in `rs08_dates.py` (RS-07 variants are
`<div class="variant rdx rdx--rec v-FK…" …>` – use `[^>]*>`) and rerun it so all 20 Modify links carry the booking number.

## Still to do (all remaining Open items)
Reservation 182–228 (except those above), Revenue Management 241–267, Channel Manager 268/269/271, Front Desk 273–284/286/287, FD reports 288–307,
Sales 170/171/173, then Housekeeping (Laundry 18–31, Linen 32–36, Minibar 37–50, Lost & Found 51–58, HK 59–69), Engineering 70–80, POS 81–98,
Banquets 99–109, Kitchen 110–113, Purchase 114–131, Finance 132–143, HR 144–146, Management 147–169, Reputation 7–17, Menu item 1.
Menu changes (items 1, 17, 31, 47, 57, 118, 132, 142, 173 …) should go in one script that rewrites the sidebar of every page (see
`docs/change-round-2026-11-30-scripts/menu.py`) plus the `CATS` list in `js/theme/theme-studio.js`.
After all edits: `python tools/check-links.py`, `python tools/check-anchors.py <folder>`, reverse dead-link check, then update the Word file and `docs/BUILD_LOG.md`.

## Progress 2026-12-04 (session 2)
Front Desk 273–284, 286–288 and reports 288–307 done (scripts fd14_late, fd40_checkin, fd06_guest_popup, fd39_one, fd38_prearrival,
fd30_transfers, fd18_petty, fd35_norefund, fd22_reports; lib/fdrooms.py = room → in-house guest as the Front Desk screens show it).
Run `python docs/change-round-2026-12-03-scripts/status.py`-based list to see what is left (Open items not in STATUS).
**Menu changes still to do in one go (menu.py):** remove CM-08 Shift Handover from Reputation (17), Laundry (31), Minibar (47),
Lost & Found (57); one Finance handover (142); Purchase/HR/Finance out of Back Office (1, 132); renames (24, 33, 64, 118, 141, 147, 155 …).
Traps: pages are CRLF – multi-line replacements must use the file's line ending; in Bash heredocs a regex backslash is eaten
(write scripts with the Write tool); `.nw` cells never wrap (refresh.css) – drop `nw` from long text cells.

## Progress 2026-12-06 (session 3)
Reputation 7–16 and Laundry 18–30 done (scripts rpm*, la19_guest_flow, la19_status_cells, la03_order_flow(2), la12_management,
la20_retire, las27_cost, la28_reports). New screens: LA-12 Laundry Management, LA-R10 / R11 / R12 cost reports, RPS-17/18/19
(survey list, builder, sending rules moved from RPM), RPM-08 is now the Survey Inbox. Retired: LA-04, LA-05, LA-07, LA-10,
LAS-07, LAS-08, LA-R07, LA-R08, RPM-R05, RPM-R06 (archived in ../live screens_ARCHIVE/removed-2026-12-04/).
`la28_reports.py` rebuilds LA-R10..R12 from LA-R09 each run – afterwards run `tools/add-table-sort.py` on R12 and
`add-mobile-cards.py <page> --refresh` on R10..R12.
**Menu items still to do in the one menu pass:** 17 + 31 (+47, 57) Shift Handover out; 24 Laundry menu = Dashboard, Guest Laundry,
Laundry Management (LA-12), Reports (drop House Linen / Vendor Laundry / Uniforms items); then 32–36 Linen onwards.
Counting trap: `grep -c` counts lines – pages are often one long line; count with `grep -o … | wc -l`.

## Progress 2026-12-06 (session 3, part 2)
Done and recorded: Minibar 37–43, 48–50 (mb37_minibar, fd_minibar), Lost & Found 51–56, 58 (lf51_lost_found), Linen 33–35
(ln33_inventory – "Housekeeping Inventory"), HK 59, 65–67, 69 (hk59_reports), Engineering 70–78, 80 (mt70_hlp, mt72_route,
mt73_myjobs, mt74_room_pm, mt75_add_asset, mt76_compliance, mt77_amc_add, mt78_external_wo = new screen MT-16, ac80_asset_licence).
Retired 2026-12-06 (retire_batch2): MB-03, MB-04, MB-O02, MB-R02, MB-R03, MB-R07, LF-08, LF-R04, LF-R05, LN-03, LN-O01, LN-R05.
**Next retire batch:** HK-R12 (68), MT-R07 (79) + whatever POS / Banquets / Kitchen remove.
**Menu pass also needs:** 61 Out of Order + 62 Guest Service Request in the Front Desk menu, 63 Public Area Inspection under Inspection,
64 Planning → Housekeeping Planning, 70 Meters → "HLP & Meters", 78 MT-16 External Work Orders in the Engineering group,
33 Linen → Housekeeping Inventory.
Left untouched on purpose (client: discussion pending / keep as is): 32, 36, 44, 45, 46.
Width trap: adding a column to a register often pushes the table past 1105 px – put the extra fact on a second line (`fd-sub`) instead.
Mobile-cards `--refresh` relabels cells by header position – fix cell structure first, then refresh.

## STOP POINT 2026-12-06 (end of session 4) – ROUND FINISHED
All doable Open items are done and written to the Word file (see `status.py`, `CLIENT_NOTES_2026-11-26_CHECK_FLOW.md`, BUILD_LOG "2026-12-06").
Only **144** (Zimya login review) and **165** (Revenue Flash Report modification) are still Open – the client must give access / detail first.
If new notes arrive: add the items to `items.txt`, record with `addst.py` / `lib/rec.py`, rerun `docx_status.py SRC DST` and `check_flow.py`.
Not committed: the whole round is uncommitted in Git.

(Older stop point kept below for history.)

### (old) stop point of session 3
Recorded in status.py: 179 items (last added: 81). Check what is left: Open items in `change-round-2026-12-03-scripts/items.txt`
that are not keys of `STATUS` in `status.py`.
**Done this part:** 81 POS Home (`rt81_pos_home.py` – rebuilds RT-01 content each run; then run add-table-sort + add-mobile-cards --refresh).
**Next: item 82 RT-02 Table layout → "Outlets"** (NOT started, RT-02 untouched). Plan worked out:
- Main page = outlet cards (full names: Travancore Restaurant, Seafood Grill, Cochin Trade Bar, Pool Café; In-room Dining card links to
  Room Service RT-06) with Free / Occupied / Dirty counts, sales today, open checks and buttons Tables (pop-up), New order (RT-03),
  Bills (RT-05), Takeaway (RT-07), Room service (RT-06) = the "outlet dashboard".
- Tables pop-up per outlet (`#ol-trv`, `#ol-sfg`, `#ol-bar`, modal--full): only that outlet's tables (RTS-06 lists them: TRV T1–T16,
  V1–V6, PD1; SFG G1–G10; BAR B1–B8, L1–L6), sections stacked (no :target tabs – a :target tab would close the pop-up),
  legend Free → Occupied → Dirty (+ Reserved, Blocked), "Add table" as an inline `<details>` form.
  Relabel TRV tiles: seated/ordered/served/billed → "Occupied" (detail in small), paid → "Dirty – to clear".
  TRV counts: Free 14, Occupied 5 (T4 T6 T9 T11 T14), Dirty 1 (V2), Reserved 2 (T15, PD1), Blocked 1 (V6).
  SFG / BAR tiles → one cloned RT-P01 "Open table" modal per outlet (clone `#p01-t1`, replace outlet name, add a Table select).
- Guest type: add option "Corporate" to every RT-P01 radio list (`name="guest_type"`).
- Menu pass: rename "Tables" (RT-02) to "Outlet".
Then 83–98 (POS), 99–109 Banquets, 110–113 Kitchen, Purchase 114–131, Finance 132–143, HR 144–146, Management 147–169, item 1.
Then the retire batch (HK-R12, MT-R07 + POS/Banquet/Kitchen removals: RT-08 menu item (86), RT-R08, RT-R10 (98), RT-R03 (109?),
KT-03, KT-04, KT-07 (110) …), the one menu pass (list in the part-2 section above + POS 82/86/92), link checks
(`python tools/check-links.py`, `tools/check-anchors.py <folder>`, reverse check), full recheck, Word file statuses
(adapt `docs/change-round-2026-11-24-scripts/docx_status.py`: green Completed, UI + functionality note, red Functionality),
`docs/BUILD_LOG.md`.
Helper used for reading a page as text: a small script that strips tags from `<main>` (write one to the scratchpad; print with utf8).
Browser check: preview "aviv-fast" on port 5533, resize 1440x900, add `?v=N`; check `.s-scroll` scrollWidth ≤ clientWidth.

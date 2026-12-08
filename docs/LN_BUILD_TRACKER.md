# LN build tracker – Linen & Amenities Module (HTML + CSS only)

> Brief: `docs/LN_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/ln_*.txt` · Demo story: `docs/LN_DEMO_DATA.md`. Continue from the first row that is not `Done`.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LN-01 | Linen & Amenities Dashboard | Main screen | linen-and-amenities/ln-01-linen-and-amenities-dashboard/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): navy hero with actions, 8 tiles (bed / bath par 2.9 / 2.8 of 3, in circulation 3,671, amenity stock 4 days, pantries 5 of 5, discards 18 pcs ₹13,320.00, count due 31 Oct, uniform requests 2) each opening LN-02 / 03 / 05 / 06 / 07 / 10, room-linen par bars, System note LN-X01…X03. |
| LN-02 | Stock by Location | Main screen | linen-and-amenities/ln-02-stock-by-location/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): items × 7 locations (linen room, pantries, rooms, laundry soiled / clean, vendor, departments) with total, par / reorder (LNS-05), par sets (3 red below reorder); category chips (:has), location filter (GET); movements and Transfer per item; uniforms and amenities included. |
| LN-P01 | Item Movement History | Pop-up | linen-and-amenities/ln-02-stock-by-location/#ln-p01 | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): marker per item (#p01-<code>); date, type, from, to, qty, user, document (bath towel: exchange LEX-20261022-02, batch WB-20261022-04, discard DSC-2026-031, count adjustment); Export → #exported. |
| LN-P03 | Stock Transfer | Pop-up | linen-and-amenities/ln-02-stock-by-location/#ln-p03 | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): marker per item with linen-room availability; from / to location, quantity (max), note; Save → #transferred (slip TR-20261022-04). |
| LN-03 | Pantry Par Issue | Main screen | linen-and-amenities/ln-03-pantry-par-issue/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): one form per floor pantry (:target tabs, floor 3 default) with par, current, issue quantity (= par − current, max linen room stock), received by + signature; Issue → LN-O01 slip; Issue all floors → list with the bath-towel shortage. |
| LN-04 | Amenity Issues | Main screen | linen-and-amenities/ln-04-amenity-issues/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): today’s 8 issues (attendants, pantries, VIP rooms) with items and signature; New issue → LN-P02; #issued-512 after-state. |
| LN-P02 | Amenity Issue | Pop-up | linen-and-amenities/ln-04-amenity-issues/#ln-p02 | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): marker per HK-23 room (#p02-111 … 102) pre-filling its VIP / special standard (HKS-09), #p02-new with free lines; issue to, who, items, received by, signature; Save → HK-23 #amen-issued (HK-23 Issue amenities buttons now open this pop-up). |
| LN-05 | Linen Discard | Main screen | linen-and-amenities/ln-05-linen-discard/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): 6 requests (Draft, Pending approval ×2, Approved ×2, Rejected) with items, value at cost, reason, reuse, source; Approve / Reject → after-states with status change and toast; Discard note → LN-O03; New discard → LN-P04. |
| LN-P04 | Discard Entry | Pop-up | linen-and-amenities/ln-05-linen-discard/#ln-p04 | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): item, quantity, reason (LNS-06), reuse, source, photo; Submit → #submitted (DSC-2026-037 pending); also opened from LA-06 Discard check. |
| LN-06 | Physical Count | Main screen | linen-and-amenities/ln-06-physical-count/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): last count note → LN-R03, count date / type / locations, lines with system, counted input, calculated variance and value, reasons required above 2 % (4 lines); Start count → #started, Submit → #submitted, Print count sheet → LN-O02. |
| LN-07 | Par Monitor & Reorder | Main screen | linen-and-amenities/ln-07-par-monitor-and-reorder/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): linen and amenities with par, reorder point, stock, usage / lead time, suggested order rounded to the pack; lines below reorder ticked; Create purchase request → PR-02 (coming next). |
| LN-08 | Store Requisitions | Main screen | linen-and-amenities/ln-08-store-requisitions/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): 6 requisitions (Draft, Submitted, Approved, Issued, Part issued, Rejected); Receive issue → #received-0423 / #received-0421; New requisition → ST-P01 (coming next). |
| LN-09 | Amenity Consumption | Main screen | linen-and-amenities/ln-09-amenity-consumption/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): period filter, 10 amenities issued vs 1,302 occupied room nights against the HKS-09 standard, variance coloured; Export → #exported. |
| LN-10 | Uniform Room | Main screen | linen-and-amenities/ln-10-uniform-room/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): pending requests (Fathima S, Anil Kumar – same as LA-09), uniform room stock, 11 employees with entitlement (LNS-07), issued, last issue and replacement due; Issue / return → LN-P05. |
| LN-P05 | Uniform Issue / Return | Pop-up | linen-and-amenities/ln-10-uniform-room/#ln-p05 | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): marker per employee, scan field, action Issue / Return / Replace / Lost, item / size / quantity grid, deduction switch, signature; Save → #saved, above entitlement → approvals. |
| LN-11 | Linen & Amenities Reports | Main screen | linen-and-amenities/ln-11-linen-and-amenities-reports/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): report library with 7 cards (Run / PDF-Excel / Schedule → AN-P02). |
| LN-X01 | Stock movement engine | Background process | LN-01 / LN-02 System notes, LN-P01 | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): static equivalent – movements with document numbers; after-states of issue, transfer, receive. |
| LN-X02 | Par and reorder monitor | Background process | LN-01 tiles, LN-07 | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): static equivalent – par sets and items below reorder (3). |
| LN-X03 | Wash-life counter (optional, RFID) | Background process | LN-01 System note | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): static equivalent – shown as not installed; wash life checked at discard. |
| LN-O01 | Pantry issue slip | Output / report | linen-and-amenities/ln-o01-pantry-issue-slip/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): one slip per floor (#f1 … #f5, #all) with par, before, issued and signature line. |
| LN-O02 | Count sheet | Output / report | linen-and-amenities/ln-o02-count-sheet/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): items by location with system quantity and a blank counted column. |
| LN-O03 | Discard note | Output / report | linen-and-amenities/ln-o03-discard-note/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): one note per discard (#d031 … #d036) with item, qty, reason, reuse, value, approval. |
| LN-R01 | Linen inventory and par | Output / report | linen-and-amenities/ln-r01-linen-inventory-and-par/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): A4 report page (hotel header, summary strip, tables, footnote) from the same records as the screens; Export → #exported, Schedule → AN-P02. |
| LN-R02 | Linen loss and discard | Output / report | linen-and-amenities/ln-r02-linen-loss-and-discard/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): A4 report page (hotel header, summary strip, tables, footnote) from the same records as the screens; Export → #exported, Schedule → AN-P02. |
| LN-R03 | Count variance | Output / report | linen-and-amenities/ln-r03-count-variance/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): A4 report page (hotel header, summary strip, tables, footnote) from the same records as the screens; Export → #exported, Schedule → AN-P02. |
| LN-R04 | Amenity consumption per occupied room | Output / report | linen-and-amenities/ln-r04-amenity-consumption-per-occupied-room/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): A4 report page (hotel header, summary strip, tables, footnote) from the same records as the screens; Export → #exported, Schedule → AN-P02. |
| LN-R05 | Pantry issues | Output / report | linen-and-amenities/ln-r05-pantry-issues/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): A4 report page (hotel header, summary strip, tables, footnote) from the same records as the screens; Export → #exported, Schedule → AN-P02. |
| LN-R06 | Uniform issue and replacement | Output / report | linen-and-amenities/ln-r06-uniform-issue-and-replacement/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): A4 report page (hotel header, summary strip, tables, footnote) from the same records as the screens; Export → #exported, Schedule → AN-P02. |
| LN-R07 | Linen and amenity cost | Output / report | linen-and-amenities/ln-r07-linen-and-amenity-cost/ | Done | 2026-11-01 checked in Chrome (headless 1440 + browser pane): A4 report page (hotel header, summary strip, tables, footnote) from the same records as the screens; Export → #exported, Schedule → AN-P02. |

## Open links

- **PR-02 Purchase requisition** (LN-07) and **ST-P01 Material requisition** (LN-08) → `/housekeeping-setup/coming-next/` (Purchase prompt 21, Stores prompt 23).
- **AN-P02 report schedule** → coming next. **HM-P06** room use on the phone – HM skipped by the user.

## Workflow runs (Part F)

- 2026-11-01 F1 … F3 + VIP amenities, requisitions, uniforms, reports: `python tools/flow-check.py docs/checks/ln-flows.txt` → 12 / 12 PASS. Details: `docs/LN_FLOW_INDEX.md`.

## Pending workflows

- F1 step 3 (HM-P06 use in rooms on the phone) – HM skipped; pantry stock reduction is shown on LN-02.
- F3 step 3 purchase request in Purchase (PR-02) – not built.

## Decisions

- 2026-11-01 Folder layout per CLAUDE.md; outputs and reports in `linen-and-amenities/ln-oNN-…/`, `ln-rNN-…/`.
- 2026-11-01 Linen and amenity items, par, pantry par, discard reasons and uniforms from Linen Setup (LNS); uniform requests and employees from Laundry LA-09; VIP rooms from HK-23.
- 2026-11-01 LN pages link `css/aviv/laundry.css` (housekeeping-family cards, documents) and the new `css/aviv/linen.css` (status colours `ls--*`, after-state markers).
- 2026-11-01 Amenity par = 30 days of use, reorder point = 10 days (LNS defines par only for linen).
- 2026-11-01 Connected: HK-23 Issue amenities → LN-P02 and back (#amen-issued); LA-06 Discard check → LN-P04; LA-08 / LA-09 / LNS links → LN-02 / LN-10; the LN placeholders were removed from coming-next.
- 2026-11-01 Sidebar group **Linen** (11 entry screens) after Minibar on every page and in `js/core/nav.js`.

## Design issues

None open.

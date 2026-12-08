# MBS build tracker – Minibar Setup (HTML + CSS only)

> Brief: `docs/MBS_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/mbs_*.txt` · Demo story: `docs/MBS_DEMO_DATA.md`. Continue from the first row that is not `Done`.
> Pages follow the project layout (one folder per screen `minibar-setup/mbs-NN-name/index.html` + css; outputs `minibar-setup/mbs-oNN-…/`) instead of the brief's flat file names.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-10-31

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| MBS-01 | Minibar Setup Home | Main screen | minibar-setup/mbs-01-minibar-setup-home/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): setup-home hero 50 % ring (3 complete / 3 warning / 0 missing), Show filter (radios, Missing shows an empty state), 6 cards → MBS-02…07 with the warning of each, go-live checks 3 of 5 (MBS-X01) with Fix links, recently changed (MBS-X03), Validate → #validated toast; Menu card → MBS-O01, Layout chart → MBS-O02. |
| MBS-02 | Minibar Items & Prices | Main screen | minibar-setup/mbs-02-minibar-items-and-prices/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): price-version timeline (Superseded, Active, Approved, Pending approval, Draft) + System note MBS-X02; views All 15 / Beverages 5 / Snacks 8 / Liquor 2 / No price 1 / Inactive 1 (CSS :has – clicked: Liquor shows MI-06, MI-07; No price shows MI-14); 15 items with store item, price (next / pending price), tax, charge code MB / BAR, shelf life, alcohol, status; New price version → #pending (note + toast, RS-20 link); Add item → MBS-P01; Edit per item. Table fits at 1440. |
| MBS-P01 | Minibar Item Form | Pop-up | minibar-setup/mbs-02-minibar-items-and-prices/#mbs-p01 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): full-screen sheet, one per item (#mbs-p01-mi-01 … 15) + #mbs-p01 new; every field of MBS-02 (name, picture, store item, unit, price + incl./excl., tax category, charge code, shelf life, alcohol, active) with the rules as hints (BR-01…04); empty form blocked by native validation (checkValidity false); Alcohol switch shows the BAR / licence note (:has, clicked); Save → #added (MI-16 row highlighted) or #saved-item toast; Cancel closes. |
| MBS-03 | Minibar Layouts | Main screen | minibar-setup/mbs-03-minibar-layouts/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): room-type summary (91 of 92 rooms), 3 layout cards (Standard GDLX / PDLX with exception 102; Suite DLXS / PRMS; Alcohol-free) each with a drawn minibar (par per shelf), item table with price (MI-14 flagged), picture note; Add layout form (name, room types, rooms without minibar with a pattern, lines grid, picture) → #added (L-04 Club floor card); Copy layout → #copied-l-01/02/03 (copy card + toast); Layout chart → MBS-O02. |
| MBS-04 | Posting & Late Charge Rules | Main screen | minibar-setup/mbs-04-posting-and-late-charge-rules/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): title-rail settings: grace 30 (0–240), damaged / opened Charge, departure check On, post on departure check On, charge codes MB / BAR from FDS-08 (link), late window 2 days, methods (3 ticked), write-off ₹200; Save → #saved toast, Cancel → #cancelled. |
| MBS-05 | Complimentary Rules | Main screen | minibar-setup/mbs-05-complimentary-rules/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): KPI strip, 10 rules (8 Active, 1 Pending approval with approvals link, 1 Expired) with applies-to, items × qty per stay / day / guest per day, validity; Add rule form (rule, valid from / to, applies-to options grouped VIP levels / room types / rate plans and packages, item grid default water 2 per guest per day) → #added (CR-11 first row, Pending approval, toast). |
| MBS-06 | Stock Levels, Expiry & Count | Main screen | minibar-setup/mbs-06-stock-levels-expiry-and-count/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): level grid min / max for the 14 active items (required numbers), expiry warning 7 (1–60) with a worked example, count frequency Monthly / Quarterly, tolerance 2 %; Save → #saved, Cancel → #cancelled. |
| MBS-07 | Locks & Sensors | Main screen | minibar-setup/mbs-07-locks-and-sensors/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): later-phase note (GM approval section 6), lock toggles, Sensor minibars switch shows vendor / endpoint / key / disable-after-check-out (:has – clicked: hidden → shown); Test connection (formaction, no validation) → #tested result + toast; Save → #saved. |
| MBS-X01 | Setup validation | Background process | minibar-setup/mbs-01-minibar-setup-home/ (Go-live readiness) | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – result list on MBS-01 (data-code MBS-X01), System note, Validate → #validated toast naming the 2 problems. |
| MBS-X02 | Price version switch | Background process | minibar-setup/mbs-02-minibar-items-and-prices/ (System note) | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – Active / Approved versions on the timeline; the next switch (MPV-2026-03 on 01 Nov) shown on the timeline, in the price column (₹140.00 from 01 Nov) and in the System note. |
| MBS-X03 | Setup audit logger | Background process | minibar-setup/mbs-01-minibar-setup-home/ (Recently changed) | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – Recently changed card (5 entries with old → new values); every Save toast and form footer says the change is written to the audit log. |
| MBS-O01 | Minibar menu card | Output / report | minibar-setup/mbs-o01-minibar-menu-card/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): three printable cards (Standard, Suite, Alcohol-free) with the items and prices of MPV-2026-02, GST / excise note, complimentary water; page break per card in print; Export → #exported; ← Items & Prices. |
| MBS-O02 | Layout chart | Output / report | minibar-setup/mbs-o02-layout-chart/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): one A4 chart per layout – drawn minibar with the par per shelf + shelf / item / par table, attendant instructions; Export → #exported; ← Minibar Layouts. |

## Open links

- **Stores (ST) store items** – the MBS-P01 store-item lookup lists the Stores item codes (ST-BEV-…, ST-SNK-…, ST-LIQ-…); Stores is prompt 23.
- **Approvals (DA-03)** – a new price version and a new complimentary rule go to the existing approvals screen `/reservation/rs-20-approvals/`.
- **Minibar module (MB)** – uses every setting; the HK-03 minibar links open `/housekeeping-setup/coming-next/#MB-P01` until prompt 07 is built.

## Workflow runs (Part F)

- 2026-10-31 F1 Setting up the minibar: `python tools/flow-check.py docs/checks/mbs-flows.txt` → 10 / 10 click paths PASS (MBS-01 → each area → its after-state; outputs; approvals). Details: `docs/MBS_FLOW_INDEX.md`.

## Pending workflows

- F1 step 1 in Stores (ST) – not built; the store items are shown on MBS-02.

## Decisions

- 2026-10-31 Folder layout per CLAUDE.md (one folder per screen) instead of `minibar-setup/<code>-<name>.html`; outputs in `minibar-setup/mbs-o01-…/` and `mbs-o02-…/` instead of `minibar-setup/print/`.
- 2026-10-31 Charge codes: the spec default `MINI` does not exist in FDS-08; the existing **MB · Minibar** (SAC 996331, GST 18 %) is used for food and beverage and **BAR** (outside GST) for liquor, so the minibar postings already on FD-08 stay correct.
- 2026-10-31 Prices are entered excluding tax (radio Excluding / Including tax on MBS-P01); the demo prices agree with the existing MB postings (₹420.00 = 2 soft drinks + cashew nuts).
- 2026-10-31 Price versions are numbered `MPV-YYYY-nn` (not in the spec). Draft → Pending approval → Approved → Active → Superseded is shown on the timeline; approval goes to RS-20 (DA-03 not built).
- 2026-10-31 Multi-selects are checkbox groups (room types, applies-to, late-charge methods); “Rooms without minibar” is a room-number field with a pattern (92 rooms are too many for a checkbox list).
- 2026-10-31 Grids (layout lines, complimentary items) show four / three input rows; the backend adds more rows.
- 2026-10-31 Sidebar: one item **Minibar Setup** (MBS-01) in the Setup group on every page and in `js/core/nav.js`; the other MBS screens open from the MBS-01 cards (brief C1). New icon `minibar` in `assets/icons/sprite.svg`.
- 2026-10-31 Shared styles of MBS / MB in `css/aviv/minibar.css` (fixed after-state markers, System notes). The title-rail settings sections of `css/aviv/fds.css` now apply to every setup module (LAS, MBS and the later LNS, LFS, MTS …), not only FDS / HKS (rule 27) – the LAS forms changed to the approved look with it.
- 2026-10-31 Sensor connection test is an after-state (endpoint answered, 0 minibars) – no call is made.
- 2026-11-03 MBS-P01: "Unit" (Bottle / Can / Pack / Bar) renamed **Type**; new **Unit** = quantity + measuring unit from STS-03 (g, kg, ml, litre, m, nos, dozen …); Category › Sub-category › Sub-sub-category from STS-02, pre-filled from the store item. MBS-02 list has a Category column; MBS-06 and MB-O03 show Type and Unit; MB-05 / MB-06 / MB-R01 filters use the three levels. Types and units are added in Stores Setup (STS-03).

## Design issues

None open.

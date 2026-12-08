# STS build tracker – Stores Setup (HTML + CSS only)

> Brief: `docs/STS_BUILD_INSTRUCTIONS.md` · Spec: `docs/spec-text/sts_*.txt` · Demo: `docs/STS_DEMO_DATA.md` · Kit: `../live screens_ARCHIVE/sts-builders-2026-11-02/`.

**Last updated:** 2026-11-02

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| STS-01 | Item Master | Main screen | stores-setup/sts-01-item-master/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: 123 items in 16 sub-categories (118 Active, 5 Inactive, 1 needing attention: HSN missing), summary tiles, 10 views, search + filter, sortable columns; Deactivate #off-… / Activate #on-…, Add item #added, Import #imported (5 items added, 1 skipped), template #template. |
| STS-P01 | Item Form | Pop-up | stores-setup/sts-01-item-master/#sts-p01 | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: full-screen sheet: code, name, category / sub-category lookup, stock / purchase unit lookups, conversion, HSN (pattern), tax class, batch / expiry + shelf life, storage, active, preferred vendor lookup, last rate; STS-X01 check line; new → #added (ST-GRO-041), one edit sheet per item #if-… → #sv-…. |
| STS-02 | Categories & GL Mapping | Main screen | stores-setup/sts-02-categories-and-gl-mapping/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: 16 sub-categories in 9 categories with inventory GL, consumption GL and cost type (selects); BR-02 banner; Add sub-category → #added (KDP); Save #saved. |
| STS-03 | Units & Conversions | Main screen | stores-setup/sts-03-units-and-conversions/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: 16 units with item counts, 3 conversions, pack sizes used on items; Add unit #added (tray), Add conversion #conv, Save #saved. |
| STS-04 | Stores & Sub-stores | Main screen | stores-setup/sts-04-stores-and-sub-stores/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: 6 stores (1 main, 5 sub-stores; 5 tracked, 1 expensed; 2 responsible persons to confirm), levels count linking to STS-05; Add store #added (Banquet store); Save #saved. |
| STS-05 | Reorder & Par Levels | Main screen | stores-setup/sts-05-reorder-and-par-levels/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: 111 store × item rows with reorder, minimum, maximum, par, lead time; views by store; items without a level list; Add level #added; Save #saved. |
| STS-06 | Valuation, Tolerances & Close | Main screen | stores-setup/sts-06-valuation-tolerances-and-close/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: valuation radios (weighted average, FIFO with BR-03 warning), negative stock radios, receipt 0 % / count 1 % tolerance, numbering grid MR / GRN / ISS / TRF / RTV / ADJ, month close day 5; Save #saved; link to ST-07. |
| STS-X01 | Item validation | Background process | STS-01 System note, STS-P01 check line, Add / Import toasts, attention banner | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: static equivalent – HSN, category and units present, unique code, duplicate-name warning. |
| STS-X02 | Setup audit logger | Background process | Save footers, toasts and System notes on every STS page | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: static equivalent (added by the build) – old and new values written on every change. |

## Open links

- Physical Verification (ST-07) and the other Stores screens are built in prompt 23 (ST); STS-06 links to ST-07.
- The chart of accounts (ACS) and the HSN / GST rates (TXS) are not built yet: GL accounts and tax classes are shown as chosen values.
- Engineering (MT) spare codes ST-ENG-009 … ST-ENG-090 are the item codes of the Engineering module; Minibar (MB), Linen (LN) and Purchase (PR) rows use the same codes.

## Workflow runs (Part F)

- 2026-11-02 F1 Setting up stores (STS-02 → 03 → 01 → 04 → 05 → 06 → ST-07): `python tools/flow-check.py docs/checks/sts-flows.txt` → PASS.

## Pending workflows

- None.

## Decisions

- 2026-11-02 Files follow the project layout (folder per screen `sts-NN-name/index.html` + `sts-NN-name.css`); shared styles in `css/aviv/stores.css`. The sidebar item **Stores Setup** (Setup group) opens STS-01; a section strip on every STS page links the six screens.
- 2026-11-02 New person: Stores Manager **Joseph Chacko** (Storekeeper Ajith Kumar, Cost Controller Thomas Kurian, Financial Controller Lakshmi Iyer, GM Vikram Nair are from earlier modules). The GM document still names the Fern Kochi; the project keeps The Aviv Kochi.
- 2026-11-02 Item codes are `ST-<sub-category>-<nnn>` – the codes already shown by Minibar Setup, Linen Setup, Linen & Amenities, Engineering and Purchase are kept; the two amenity items of LNS that were "not linked" (LN-130 sewing kit, LN-132 vanity kit) get ST-AMN-208 and ST-AMN-210.
- 2026-11-02 Last rates, GST and units follow the purchase orders already shown in Purchase (PO-2026-00296 … 00310) and the minibar costs of MB-05 so that stock values agree.
- 2026-11-02 The categories of the specification are kept as 9 parents (Food, Beverage, Tobacco, Housekeeping supplies, Guest amenities, Linen, Engineering spares, Printing & stationery, Fuel) with 16 sub-categories; Beverage has "Liquor, beer & wine" as one sub-category (excise) and "Bar & F&B consumables" (RC-2026-011).
- 2026-11-02 GL accounts 1301 – 1311 / 5101 – 5402 are proposals until General Ledger Setup (ACS) is built; the chart is listed in `docs/STS_DEMO_DATA.md`.
- 2026-11-02 STS-01 edit sheets use type-ahead lookups (shared `<datalist>`) for units, sub-category and vendor so the page with 128 sheets opens quickly.
- 2026-11-02 The Kitchen store is "Issues expensed" (not tracked as stock); all other sub-stores are tracked. The Kitchen and Bar responsible persons are marked To confirm as in the GM document.
- 2026-11-02 The MR series carries the department code (HK-MR-2026-0425, KT-MR-2026-0156) and the issue series prints as SI-yyyy-nnnn, as already shown by Linen, Kitchen and Minibar.
- 2026-11-03 Category tree has three levels (user): Category › Sub-category (GL mapped, short code in the item code) › Sub-sub-category (optional, uses the GL accounts of its sub-category). New sub-category Coca-Cola range (COK). New **Item types** list (STS-03 B) separate from measuring units: Type = Bottle / Can / Pack / Bar …, Unit = quantity + measuring unit (500 ml). Items carry Sub-sub-category, Item type, Content per item and Content unit. See `docs/BUILD_LOG.md` 2026-11-03.

## Design issues

None open.

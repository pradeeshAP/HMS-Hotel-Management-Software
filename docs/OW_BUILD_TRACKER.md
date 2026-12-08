# OW build tracker – Owner App & Multi-property Module

HTML + CSS only. Kit `../live screens_ARCHIVE/ow-builders-2026-11-03/` (ow_data.py figures – Kochi read from the AN, MS, RV, FN, BQ kits; ow_lib.py shell from the MS kit; ow_ui.py hero / switcher / chips / sparklines; build_ow1.py OW-01 … 04, build_ow2.py OW-05 … 09, build_ow3.py outputs and reports; add_group.py + ow_group.json sidebar group; shots.sh). Styles `css/aviv/owner.css` (shared with OWS). Demo story `docs/OW_DEMO_DATA.md`.

Common evidence (2026-11-03): links 0 broken (whole project), anchors 0 bad, flows 17 / 17 PASS (docs/checks/ow-flows.txt) and OWS 12 / 12, overflow audit 360 · 390 · 768 · 1024 · 1280 · 1440 · 1920 · 2560 px 0 problems (OW + OWS, 160 page-sizes), theme audits pages + themes 0 problems, console clean, screenshots 1440 and 375 read.

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| OW-01 | Owner Home | Main screen | owner-app-and-multi-property/ow-01-owner-home/ | Done | hero with greeting, switch Kochi / Munnar / Varghese family holdings (#h-…, toast, last used), 9 KPI cards in the OWS-04 order + GOP September and on the books (each opens OW-02 / 03 / 04 for the same hotel), 30-day occupancy and revenue sparklines, waiting approvals / alerts / pack counters → OW-05 / 06 / 07. Common evidence |
| OW-02 | Revenue & Statistics | Main screen | owner-app-and-multi-property/ow-02-revenue-and-statistics/ | Done | day / MTD / YTD tabs per view; rooms, F&B, banquets, other vs budget and LY; occupancy, ADR, RevPAR, rooms sold, covers, average check; Flash report → AN-03; Kochi equals AN-03 (₹16,73,066 · ₹3,13,06,225). Common evidence |
| OW-03 | Business on the Books | Main screen | owner-app-and-multi-property/ow-03-business-on-the-books/ | Done | 30 (weeks) / 60 / 90 (months) tabs; rooms OTB, occupancy, revenue OTB vs budget, STLY, group rooms, banquets; events from BQ-04 and groups GRP-0001 … 0003 from RV. Common evidence |
| OW-04 | Money | Main screen | owner-app-and-multi-property/ow-04-money/ | Done | collections yesterday / MTD by mode (AN-03), ageing bars (FN-09 ₹21,36,550), Ageing detail → top 10 debtors, bank and cash by account (FN-01 ₹59,82,430), payments due this week (₹9,15,223 payment day). Common evidence |
| OW-05 | Owner Approvals | Main screen | owner-app-and-multi-property/ow-05-owner-approvals/ | Done | 6 requests (2 Waiting, 1 Question asked, 2 Approved, 1 Rejected) with module, title, amount, reason, GM comment, attachments; Approve → status + toast; Reject / Ask with required comment (formaction) → toast; views; PR-2026-00412 shown "With the GM" → DA-03. Checked in the browser |
| OW-06 | Owner Alerts | Main screen | owner-app-and-multi-property/ow-06-owner-alerts/ | Done | 8 alerts (critical / warning / information, New / Seen) from the OWS-03 rules; Open shows the detail and the related screen. Common evidence |
| OW-07 | Owner Pack & Documents | Main screen | owner-app-and-multi-property/ow-07-owner-pack-and-documents/ | Done | 5 packs (MIS pack Sep → MS-O01, Aug, budget book → MS-O02, statutory and internal audit) with Open / Download / Comment (required, toast to GM and FC); 9 documents with expiry dates and Expiring status. Checked in the browser |
| OW-08 | Portfolio View | Main screen | owner-app-and-multi-property/ow-08-portfolio-view/ | Done | my hotels / whole group switch, consolidated totals with weighted averages, ranking by 7 KPIs (CSS order, checked), traffic light vs budget, pre-opening ZTV card, Open hotel → OW-01#h-…, Export Excel toast, PDF → OW-O01. Checked in the browser |
| OW-09 | Group Reports | Main screen | owner-app-and-multi-property/ow-09-group-reports/ | Done | OW-R01 … R05 cards with property and period / date filters, Run → report. Common evidence |
| OW-X01 | Group aggregator | Background process | system notes on OW-01 … 04, 06, 08, 09 | Done | last run 22-10 03:42 after the four night audits |
| OW-X02 | Currency and calendar alignment | Background process | system notes on OW-08, OW-09; report headers | Done | all hotels INR, business date 21-10 aligned |
| OW-X03 | Owner notifier | Background process | system notes on OW-01, 05, 06, 07 | Done | daily summary 08:00 to 7 phones; approval / alert / pack pushes |
| OW-X04 | Shared profile sync (optional) | Background process | system note on OW-08 | Done | company accounts and blacklist shared, guest profiles off (OWS-05) |
| OW-O01 | Portfolio summary | Output / report | owner-app-and-multi-property/ow-o01-portfolio-summary/ | Done | print page, A4 landscape, hotels + group totals, signatures. Common evidence |
| OW-R01 | Group flash | Output / report | owner-app-and-multi-property/ow-r01-group-flash/ | Done | 4 hotels yesterday, rooms / F&B / banquets / other, group row. Common evidence |
| OW-R02 | Group revenue and statistics | Output / report | owner-app-and-multi-property/ow-r02-group-revenue-and-statistics/ | Done | MTD and YTD vs budget and LY. Common evidence |
| OW-R03 | Group outstanding | Output / report | owner-app-and-multi-property/ow-r03-group-outstanding/ | Done | ageing by hotel, targets, top 10 debtors. Common evidence |
| OW-R04 | Group forward business | Output / report | owner-app-and-multi-property/ow-r04-group-forward-business/ | Done | OTB rooms, occupancy, revenue by hotel × month for 90 days. Common evidence |
| OW-R05 | Group GOP | Output / report | owner-app-and-multi-property/ow-r05-group-gop/ | Done | September GOP by hotel vs budget and LY; Kochi = MS-05. Common evidence |

## Open links
- Super Admin – Property Administration (prompt 45 AD) creates the five properties; OW only reads them.

## Pending workflows
- None. F1 (night audit → OW-X01 → OW-01 → OW-05 → OW-07) clicks through; FD-21 night audit is the existing Front Desk screen.

## Decisions
- The signed-in owner is Mr. T. K. Varghese (OWS-02: Varghese family holdings = Kochi + Munnar); OW-01 … 04 switch between Kochi, Munnar and the group. OW-08 adds a "Whole group" view for the Group Head / Group Finance; other hotels' "Open hotel" is for those roles.
- Outputs and reports follow the project layout (one folder per code in `owner-app-and-multi-property/`), not the `print/` sub-folder of the prompt.
- GOP is shown for September (the last closed month) – the spec says "GOP MTD (after month close)".
- OW-02 / OW-03 tables use short change chips (the column header says "vs budget" / "vs STLY"); every chip has an arrow icon and a sign, never colour alone.
- OW-R04 shows on-the-books only (no "vs budget" – a forward month is naturally below its final budget).
- Sister hotel figures are computed in `ow_data.py` from stated occupancy / ADR / department shares (documented in docs/OW_DEMO_DATA.md); Kochi is read from the other kits so it equals AN-03, MS-05, RV-02, FN-01 / FN-09 and BQ-04.

## Design issues
- None open. `.ow-hero` and `.ow-route` added to the light-banner list of `css/aviv/theme.css` (section 6).

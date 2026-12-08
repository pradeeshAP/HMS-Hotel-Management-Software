# HKS final verification – Housekeeping Setup

**Date:** 2026-10-28 · **Status:** all 48 tracker rows are `Done` with evidence (`docs/HKS_BUILD_TRACKER.md`). This document is the final gate of the brief (Part I). Items that cannot be proven by a static prototype are listed under *Static equivalents* – nothing was dropped silently.

## 1. Counts (brief: 17 main screens, 9 sub-screens, 16 pop-ups, 3 processes, 3 outputs)
| Kind | Built | Verified |
|---|---|---|
| Main screens HKS-01 … HKS-17 | 17 | 17 |
| Sub-screens (tabs) HKS-04-1/2, HKS-07-1/2, HKS-08-1/2, HKS-09-1/2/3 | 9 | 9 |
| Pop-ups HKS-P01 … HKS-P16 | 16 (as about 440 individual forms: one per record) | 16 |
| Background processes HKS-X01 … X03 | 3 (static results) | 3 |
| Outputs HKS-O01 … O03 | 3 print pages | 3 |
Pages: 26 HTML files in `housekeeping-setup/` (25 screens + the static “Coming next” page). No JavaScript anywhere in them.

## 2. Checks run
| Check | Result |
|---|---|
| `python tools/hks/checks.py` (links + #fragments, no script / on*= / javascript:, tracker data-codes, identical sidebar, title / one h1 / labels) | **0 problems** – 3,712 local links, 26 pages, 6,837 form controls (`docs/checks/hks-last-check.md`) |
| `python tools/check-links.py` (whole project) | **0 broken** (226 pages) |
| `python tools/hks/docs_gen.py` (journeys F1–F3, navigation map, flow index, site map) | F1, F2, F3 ok |
| Horizontal overflow at 1280 and 1024 px, every page (iframe measurement) | none (all 25 pages × 2 widths) |
| Form rules in the browser pane (`checkValidity`, conditional fields, duplicate ids, labels) | done per screen – evidence in the tracker rows |
| Screenshots read (headless Chrome 1440 px) | every screen and the main pop-ups; HKS-01 also at 1024 px |

## 3. Workflows (Part F) – `docs/HKS_FLOW_INDEX.md`
F1 setting up before go-live – every screen reachable from HKS-01 and back; F2 change needing approval – Save → pending banner + toast + approvals (RS-20 until DA-03); F3 new checklist version – New version → Draft v3 → items → Activate (v2 Retired).

## 4. Documents (Part I)
`docs/HKS_NAVIGATION_MAP.md` (every link / button / pop-up trigger / submit per page, generated), `docs/HKS_FLOW_INDEX.md`, this file, the HKS block in `dev-tools/site-map/`, `docs/HKS_DEMO_DATA.md`, `docs/HKS_HANDOFF.md`.

## 5. Static equivalents (backend or JavaScript needed later – also in the tracker *Decisions*)
* Calculations (credits, workload, due dates, totals) are pre-computed and labelled “calculated”.
* Saving, validation of a whole row, uniqueness (codes, key numbers, section codes), “at least one” rules on checkbox groups, and required fields that depend on another field cannot be enforced by plain HTML – the backend must enforce them.
* Approvals: Save shows a pending-approval banner + toast; the approvals inbox is the existing RS-20 screen until DA-03 exists.
* Devices / files: Excel import and export, PDF labels, QR codes (sample patterns), floor-plan upload and placement, Test on a device are shown as pop-ups with a captured / completed state.
* Drag and drop: visible drag handle + a Re-order pop-up (HKS-13) and row / column boxes (HKS-16).
* Time controls use the browser's own control (AM / PM on some computers); hints say 24-hour.

## 5b. Open links (modules not built yet)
HK-16 Deep Cleaning, HR-02 Employee Master, Super Admin user management → static placeholder page; DA-03 → RS-20; LNS item master → demo item names. Listed in the tracker.

## 6. Honest limits
* Chrome control (`/chrome`) was not used; verification used the built-in browser pane and headless Chrome.
* Screens were reviewed visually at 1440 px (and HKS-01 at 1024 px); at 1280 / 1024 px only overflow was measured, not every layout by eye. Phone widths are not required for HKS.
* Lighthouse / WCAG tooling was not run; labels, headings, focus styles come from the shared design system.
* HKS-08 is ~1 MB (154 item pop-ups) and HKS-09 ~0.4 MB; loading is fast locally.
* Hotel naming: the GM approval PDFs say “The Fern Kochi”; the project keeps The Aviv Kochi (decision in the tracker).

## 7. Next
The Housekeeping module (HK, 23 main screens) from `docs/HK_BUILD_INSTRUCTIONS.md`; it needs `docs/HK_BUILD_TRACKER.md` (from its Part J), the Housekeeping sidebar group on every page, and its demo data (`docs/HK_DEMO_DATA.md`).

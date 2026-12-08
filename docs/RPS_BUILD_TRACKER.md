# RPS build tracker – Reputation Setup (HTML + CSS only)

> Brief: `docs/RPS_BUILD_INSTRUCTIONS.md` · Specification: `docs/RPS_SCREEN_SPEC.md` · Demo story: `docs/RPS_DEMO_DATA.md` · Navigation: `docs/RPS_NAVIGATION_MAP.md`.

**Last updated:** 2026-11-16 · **Counts:** 16 main screens · 6 drawers · 17 pop-ups · 3 background processes (static result states) · 2 outputs = **44 rows** (equal to the spec counts).

Evidence for every row: pages built with the kit `../live screens_ARCHIVE/rps-builders-2026-11-16/` (the HTML is the source of truth), `python tools/check-links.py` 0 broken, `python tools/check-anchors.py reputation-manager-setup` 0 bad, `python tools/dead-click-scan.py reputation-manager-setup` 0 findings, `node tools/modal-audit.mjs` (241 pop-ups) 0 faults, `node tools/design-audit.mjs` 0 faults, `node tools/overflow-audit.mjs` at 390 / 768 / 1440 px 0 problems, spec coverage `python coverage.py` 170 labels 0 missing.

| Code | Name | Type | File | Built | Fields complete | Buttons wired | Phone checked | Notes |
|---|---|---|---|---|---|---|---|---|
| RPS-01 | Reputation Setup Home | Main screen | reputation-manager-setup/rps-01-reputation-setup-home/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-02 | Review Sources & Connections | Main screen | reputation-manager-setup/rps-02-review-sources/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-03 | Scores & Reply Rules | Main screen | reputation-manager-setup/rps-03-scores-and-reply-rules/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-04 | Reply Templates | Main screen | reputation-manager-setup/rps-04-reply-templates/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-05 | AI Replies | Main screen | reputation-manager-setup/rps-05-ai-replies/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-06 | Departments & Topics | Main screen | reputation-manager-setup/rps-06-departments-and-topics/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-07 | Surveys (defaults and question bank) | Main screen | reputation-manager-setup/rps-07-surveys/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-08 | Review Invitations (defaults) | Main screen | reputation-manager-setup/rps-08-review-invitations/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-09 | Cases & Escalation | Main screen | reputation-manager-setup/rps-09-cases-and-escalation/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-10 | Compensation | Main screen | reputation-manager-setup/rps-10-compensation/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-11 | Alerts | Main screen | reputation-manager-setup/rps-11-alerts/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-12 | Competitors | Main screen | reputation-manager-setup/rps-12-competitors/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-13 | Reports & Distribution | Main screen | reputation-manager-setup/rps-13-reports-and-distribution/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-14 | Consent & Privacy | Main screen | reputation-manager-setup/rps-14-consent-and-privacy/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-15 | Mobile & Notifications | Main screen | reputation-manager-setup/rps-15-mobile-and-notifications/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-16 | Settings Audit | Main screen | reputation-manager-setup/rps-16-settings-audit/ | Yes | Yes | Yes | Yes | All fields, columns, buttons, seed rows of the spec; empty / error / no-access states (#empty, #error, #no-access); Last changed by line under each section |
| RPS-D01 | Connection Drawer | Drawer | reputation-manager-setup/rps-02-review-sources | Yes | Yes | Yes | Yes | #rps-d01-<site> (9 websites) |
| RPS-D02 | Topic Mapping Drawer | Drawer | reputation-manager-setup/rps-06-departments-and-topics | Yes | Yes | Yes | Yes | #rps-d02-1…30, #rps-d02-new |
| RPS-D03 | Template Editor Drawer | Drawer | reputation-manager-setup/rps-04-reply-templates | Yes | Yes | Yes | Yes | #rps-d03-t01…t10, #rps-d03-new |
| RPS-D04 | Alert Rule Editor Drawer | Drawer | reputation-manager-setup/rps-11-alerts | Yes | Yes | Yes | Yes | #rps-d04-1…6, #rps-d04-new |
| RPS-D05 | Audit Entry Drawer | Drawer | reputation-manager-setup/rps-16-settings-audit | Yes | Yes | Yes | Yes | #rps-d05-1…17 |
| RPS-D06 | Schedule Editor Drawer | Drawer | reputation-manager-setup/rps-13-reports-and-distribution | Yes | Yes | Yes | Yes | #rps-d06-1…4, #rps-d06-new |
| RPS-P01 | Connect Website Wizard | Pop-up | reputation-manager-setup/rps-02-review-sources | Yes | Yes | Yes | Yes | #rps-p01-1 … #rps-p01-5 (5 steps) |
| RPS-P02 | Disconnect Website | Pop-up | reputation-manager-setup/rps-02-review-sources | Yes | Yes | Yes | Yes | #rps-p02-<site> (9) |
| RPS-P03 | Re-sync / Backfill | Pop-up | reputation-manager-setup/rps-02-review-sources | Yes | Yes | Yes | Yes | #rps-p03-<site> (9) |
| RPS-P04 | Signature Form | Pop-up | reputation-manager-setup/rps-03-scores-and-reply-rules | Yes | Yes | Yes | Yes | #rps-p04-1…4, #rps-p04-new |
| RPS-P05 | Department Form | Pop-up | reputation-manager-setup/rps-06-departments-and-topics | Yes | Yes | Yes | Yes | #rps-p05-1…8, #rps-p05-new |
| RPS-P06 | Question Form | Pop-up | reputation-manager-setup/rps-07-surveys | Yes | Yes | Yes | Yes | #rps-p06-1…13, #rps-p06-new |
| RPS-P07 | Case Category Form | Pop-up | reputation-manager-setup/rps-09-cases-and-escalation | Yes | Yes | Yes | Yes | #rps-p07-1…8, #rps-p07-new |
| RPS-P08 | Compensation Type Form | Pop-up | reputation-manager-setup/rps-10-compensation | Yes | Yes | Yes | Yes | #rps-p08-1…5, #rps-p08-new |
| RPS-P09 | Competitor Form | Pop-up | reputation-manager-setup/rps-12-competitors | Yes | Yes | Yes | Yes | #rps-p09-1…4, #rps-p09-new |
| RPS-P10 | Import Setup Data | Pop-up | reputation-manager-setup/rps-01-reputation-setup-home · rps-04-reply-templates | Yes | Yes | Yes | Yes | #rps-p10, #rps-p10-validated |
| RPS-P11 | Send for GM Approval | Pop-up | reputation-manager-setup/rps-03 · rps-05 · rps-09 · rps-10 · rps-14 | Yes | Yes | Yes | Yes | #rps-p11 (change summary of that screen) |
| RPS-P12 | Confirm Deactivate / Delete | Pop-up | reputation-manager-setup/rps-04 · 06 · 10 · 11 · 12 · 13 | Yes | Yes | Yes | Yes | #rps-p12-<row> |
| RPS-P13 | Unsaved Changes | Pop-up | every form screen | Yes | Yes | Yes | Yes | #rps-p13 |
| RPS-P14 | Test / Preview Message | Pop-up | reputation-manager-setup/rps-05 · rps-07 · rps-08 | Yes | Yes | Yes | Yes | #rps-p14-ai, #rps-p14-survey, #rps-p14-invite |
| RPS-P15 | Placeholder Picker | Pop-up | reputation-manager-setup/rps-04-reply-templates | Yes | Yes | Yes | Yes | #rps-p15-t01…t10, #rps-p15-new |
| RPS-P16 | Translate Template | Pop-up | reputation-manager-setup/rps-04-reply-templates | Yes | Yes | Yes | Yes | #rps-p16-t01…t10, #rps-p16-new |
| RPS-P17 | Test Alert | Pop-up | reputation-manager-setup/rps-11-alerts · rps-15-mobile-and-notifications | Yes | Yes | Yes | Yes | #rps-p17-1…6, #rps-p17-new, #rps-p17-push |
| RPS-X01 | Setup validation | Process | reputation-manager-setup/rps-01-reputation-setup-home | Yes | Yes | Yes | Yes | #validated toast + readiness cards |
| RPS-X02 | Audit logger | Process | reputation-manager-setup/rps-16-settings-audit (and every “Last changed by” line) | Yes | Yes | Yes | Yes | audit lines, toasts |
| RPS-X03 | Approval request | Process | reputation-manager-setup/rps-03 … rps-14 | Yes | Yes | Yes | Yes | Pending GM approval banner (#pending), RPS-P11 |
| RPS-O01 | Settings audit report | Output | reputation-manager-setup/rps-o01-settings-audit-report | Yes | Yes | Yes | Yes | printable page |
| RPS-O02 | Import templates | Output | reputation-manager-setup/rps-o02-import-templates | Yes | Yes | Yes | Yes | 6 template sheets #templates … #reviews |

## Open links

- None: the links into the Reputation Manager open the built RPM pages (`reputation-manager/`).
- Folio reason codes SR-AMN, SR-FNB, SR-DSC, SR-LCO, SR-UPG, SR-OTH are proposed on RPS-10; add them to Front Desk Setup FDS-19 when RPM is connected.

## Decisions

- **Hotel name:** the GM approval document names the hotel “The Fern Kochi, Series by Marriott” (room types WGR / FCR / FCS / FPS); the project keeps **The Aviv Kochi** (GDLX 48 / PDLX 40 / DLXS 3 / PRMS 1), as in CLAUDE.md. Rules, limits and times of the PDF are used unchanged.
- **Business date:** the shell shows Thu 22 Oct 2026; demo dates are 8–22 Oct 2026 (the PDF is dated 16-11-2026).
- **Sidebar:** one item “Reputation Setup” in the Setup group on every page (like the other setup modules) plus a pill strip with the 16 screens on every RPS page (like BQS). The group of the RPM module (Overview, Reviews, Insights …) is added with RPM batch 1.
- **Staff names:** Vikram Nair (GM), Anita Menon (FOM), Rahul Varma (Duty Manager), Sunita Ranjan, Rajeev Krishnan, Farhan Ali, Sanal Raj, Anil Das, Rohit Das (admin) come from earlier demo data; **Neha Mathew** is the Guest Relations Manager (name to confirm); Deepak Chacko is the Recreation head (to confirm).
- **No JavaScript:** pop-ups and drawers are `:target` modals, the wizard (RPS-P01) is five states, language tabs are radio + `:has()`, column chooser and export are `<details>` menus, the pending-approval banner and empty / error / no-access states are `:target` states.
- **Save on approval screens** opens RPS-P11 (form action `#rps-p11`); Cancel opens RPS-P13 on every form screen.
- Translations of consent texts and the default invitation (Hindi, Malayalam) are proposals marked “to be checked by the hotel”.

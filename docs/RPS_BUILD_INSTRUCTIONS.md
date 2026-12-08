# Reputation Setup (RPS) – Build Instructions (HTML + CSS only, front-end prototype)

> Source: `docs/RPS_SCREEN_SPEC.md` (the checklist) · GM approval values: `docs/spec-text/rpm_gm.txt` · Tracker: `docs/RPS_BUILD_TRACKER.md` · Demo data: `docs/RPS_DEMO_DATA.md` · Navigation: `docs/RPS_NAVIGATION_MAP.md`.
> Built on 2026-11-16 the same way as the other `*-setup` modules (HKS, BQS …). Rules: `CLAUDE.md`, `docs/DESIGN_RULES_FROM_FEEDBACK.md`, `docs/DESIGN_SYSTEM_REFERENCE.md`.

**What it is:** every setting the hotel configures once for the Reputation Manager (RPM): review websites, score and reply rules, templates, AI replies, departments and topics, surveys, review invitations, cases and escalation, compensation, alerts, competitors, reports, consent and privacy, mobile and notifications, and the settings audit.
**Counts:** 16 main screens · 6 drawers · 17 pop-ups (the connect wizard has 5 steps as separate states) · 3 background processes (static result states) · 2 outputs.

## Screens and files

| Code | Screen | Folder |
|---|---|---|
| RPS-01 | Reputation Setup Home | `reputation-manager-setup/rps-01-reputation-setup-home/` |
| RPS-02 | Review Sources & Connections | `reputation-manager-setup/rps-02-review-sources/` |
| RPS-03 | Scores & Reply Rules | `reputation-manager-setup/rps-03-scores-and-reply-rules/` |
| RPS-04 | Reply Templates | `reputation-manager-setup/rps-04-reply-templates/` |
| RPS-05 | AI Replies | `reputation-manager-setup/rps-05-ai-replies/` |
| RPS-06 | Departments & Topics | `reputation-manager-setup/rps-06-departments-and-topics/` |
| RPS-07 | Surveys (defaults and question bank) | `reputation-manager-setup/rps-07-surveys/` |
| RPS-08 | Review Invitations (defaults) | `reputation-manager-setup/rps-08-review-invitations/` |
| RPS-09 | Cases & Escalation | `reputation-manager-setup/rps-09-cases-and-escalation/` |
| RPS-10 | Compensation | `reputation-manager-setup/rps-10-compensation/` |
| RPS-11 | Alerts | `reputation-manager-setup/rps-11-alerts/` |
| RPS-12 | Competitors | `reputation-manager-setup/rps-12-competitors/` |
| RPS-13 | Reports & Distribution | `reputation-manager-setup/rps-13-reports-and-distribution/` |
| RPS-14 | Consent & Privacy | `reputation-manager-setup/rps-14-consent-and-privacy/` |
| RPS-15 | Mobile & Notifications | `reputation-manager-setup/rps-15-mobile-and-notifications/` |
| RPS-16 | Settings Audit | `reputation-manager-setup/rps-16-settings-audit/` |
| RPS-O01 | Settings audit report | `reputation-manager-setup/rps-o01-settings-audit-report/` |
| RPS-O02 | Import templates | `reputation-manager-setup/rps-o02-import-templates/` |
| – | Reputation Manager (RPM) pages the links lead to | `reputation-manager/` (see RPM_BUILD_INSTRUCTIONS.md) |

Each folder holds `index.html` and `<folder>.css`; shared styles: `css/aviv/reputation.css` (module menu strip, last-changed line, tag list, language tabs, status states, list tools, source cards, wizard steps). RPS-01 also links `setup-home.css` and `choices.css` (the setup-home hero and cards of the other setup modules).

## Techniques (no JavaScript)

- Pop-ups and drawers are `:target` modals (`<div class="modal" id="rps-p10">`; drawers add `modal--drawer`); opened with `<a href="#id">`, closed with `href="#main"`. Several rows share one pattern with an id per row (`rps-d03-t01`, `rps-p12-d3` …).
- **Save** is a GET form. Screens whose settings need GM approval (RPS-03, 05, 09, 10, 14) submit to `#rps-p11` (RPS-P11, reason required) which submits to `#pending` (toast + “Pending GM approval” banner; old value stays, RPS-X03). Other screens submit to `#saved` (toast + audit line, RPS-X02). Cancel opens RPS-P13 (Save / Discard / Stay).
- Language tabs: radio + `:has()`. Column chooser and Excel / PDF export: `<details class="rps-menu">`. Empty, error and no-access states: `#empty`, `#error`, `#no-access` (`.rps-state`).
- Every list: search + Filter in the header, column chooser, sort by clicking a column title (`tools/add-table-sort.py`), Excel / PDF export, paging line, phone cards (`tools/add-mobile-cards.py`).
- Existing components only: `fd-form`, `fd-sec`, `field`, `sw`, `modal`, `fd-toast`, `fd-banner`, `pill`, `fds-card`, `sh__hero`, `helpbox`, `paper`.

## Sidebar

One item **Reputation Setup** (star icon) in the Setup group of every page (stamped into 1,710 pages, `js/core/nav.js` for the script screens) and a pill strip with the 16 screens on every RPS page. The RPM group (Overview, Reviews, Insights, Surveys, Service Recovery, Admin) is added with RPM batch 1.

## Placeholder → real module mapping

| Placeholder | Module | Real screen(s) | Folder | Used for |
|---|---|---|---|---|
| GP | Guest Profile | RS-18 Guest Profile | `reservation/rs-18-guest-profile/` | RPM-W01 tab, Match booking writes consent / link |
| RES | Reservations | RS-07 Reservation Details | `reservation/rs-07-reservation-details/` | RPM-W02 tab, booking match, room types |
| FD | Front Desk | FD-01 Front Desk Home, FD-07 In-house Guests, FD-02 Arrivals | `front-desk/fd-01-front-desk-home/, fd-07-in-house-guests/` | RPM-W03 in-house alerts panel, check-in / check-out events |
| HK | Housekeeping | HK-17 Housekeeping Requests, HK-06 Task Sheet Detail | `housekeeping/hk-17-housekeeping-requests/, hk-06-task-sheet-detail/` | RPM-W04 badge, RPM-P35 task type Housekeeping |
| MT | Engineering & Maintenance | MT-03 Work Order Detail (one page per WO), MT-04 Work Orders | `engineering-and-maintenance/mt-03-work-order-detail/, mt-04-work-orders/` | RPM-W04 badge, RPM-P35 task type Maintenance |
| FO | Folio / billing | FD-08 Guest Folio, FDS-19 Reason codes | `front-desk/fd-08-guest-folio/, front-desk-setup/fds-19-front-desk-reason-codes/` | RPM-W05 compensation line; folio reason codes SR-xx |
| CM | Channel manager / integrations | IN-01 Integration Catalogue, IN-02 Connection Setup | `integrations/in-01-integration-catalogue/` | Review websites relay (RPM-X01), connection errors |
| RM | Revenue Management | RV-01 Revenue Dashboard | `revenue-management/rv-01-revenue-dashboard/` | ADR / occupancy overlay on the trend chart, Owner pack |
| NT | Notifications | DAS-04 Alert Rules and Briefing | `dashboards-and-approvals-setup/das-04-alert-rules-and-briefing/` | Sender identities, alert channels |
| UA | Users & access | LG-02 Users, LG-04 Roles, LG-06 Limits by Role | `user-and-access-management/lg-02-users/` | Users with approve / reply / post right, lookups |
| DA | Dashboards & Approvals | DA-03 Approvals Inbox, DA-04 Approval Detail | `dashboards-and-approvals/da-03-approvals-inbox/` | GM approval (RPS-P11), compensation above limit (RPM-P34) |
| BI | Analytics & Reports | AN-01 Report Library | `analytics-and-reports/an-01-report-library/` | Report registry entry for RPM-R01 … R07 |
| WEB | External review website | – (opens the website in a new tab) | `external URL (Google, Booking.com …)` | Open original, Review on Google / Tripadvisor |

## Settings that need GM approval (BR)

Bad-review limit, reply time limits, approval rules, AI on / off, case time limits and escalation, compensation limits, consent texts and keep periods → fields carry a “Needs GM approval” chip; Save opens RPS-P11.

## Kit and checks

Page kit: `../live screens_ARCHIVE/rps-builders-2026-11-16/` (`rps_build.py`, `rps_lib.py`, `rps_data.py`, …). The HTML is the source of truth; never re-run the kit over pages edited by hand. After changes run: `python tools/check-links.py`, `python tools/check-anchors.py reputation-manager-setup`, `python tools/dead-click-scan.py reputation-manager-setup`, `node tools/modal-audit.mjs http://127.0.0.1:5533 1366x768 6 out.json /reputation-manager-setup/`, `node tools/design-audit.mjs …`, `node tools/overflow-audit.mjs …` (use PowerShell – Git Bash rewrites the `/prefix` argument).

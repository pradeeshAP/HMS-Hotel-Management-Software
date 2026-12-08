# Reputation Manager (RPM) – Build Instructions (HTML + CSS only, front-end prototype)

> Source: `docs/RPM_SCREEN_SPEC.md` (the checklist), PDFs RPM-01 / 02 / 03 in `docs/Reputational manager/` (text in `docs/spec-text/rpm_*.txt`) · Build prompts: `docs/RPM_BUILD_PROMPTS.md` · Tracker: `docs/RPM_BUILD_TRACKER.md` · Setup module (built first): `docs/RPS_BUILD_INSTRUCTIONS.md`.

**What it is:** the operational module for reviews and guest feedback: review inbox, review details with reply panel, approvals, insights, competitors, surveys and invitations, cases (service recovery), reports, guest-facing pages and phone screens. It only uses what RPS configured.
**Counts (spec):** 24 main screens · 46 sub-screens / widgets · 16 drawers · 38 pop-ups · 13 background processes · 12 outputs and reports.

## Screens and planned folders (`reputation-manager/…`)

| Code | Screen | Folder | Batch |
|---|---|---|---|
| RPM-01 | Reputation Dashboard | `reputation-manager/rpm-01-reputation-dashboard/` | 2 |
| RPM-02 | Review Inbox | `reputation-manager/rpm-02-review-inbox/` | 2 |
| RPM-03 | Review Details | `reputation-manager/rpm-03-review-details/` | 2 |
| RPM-04 | Approval Queue | `reputation-manager/rpm-04-approval-queue/` | 2 |
| RPM-06 | Insights | `reputation-manager/rpm-06-insights/` | 3 |
| RPM-07 | Competitors | `reputation-manager/rpm-07-competitors/` | 3 |
| RPM-08 | Surveys | `reputation-manager/rpm-08-surveys/` | 4 |
| RPM-09 | Survey Builder | `reputation-manager/rpm-09-survey-builder/` | 4 |
| RPM-10 | Survey Sending Rules | `reputation-manager/rpm-10-survey-sending-rules/` | 4 |
| RPM-11 | Survey Results | `reputation-manager/rpm-11-survey-results/` | 4 |
| RPM-12 | Review Invitations | `reputation-manager/rpm-12-review-invitations/` | 4 |
| RPM-13 | Cases | `reputation-manager/rpm-13-cases/` | 5 |
| RPM-15 | Reports | `reputation-manager/rpm-15-reports/` | 3 |
| RPM-17 | Report Preview | `reputation-manager/rpm-17-report-preview/` | 3 |
| RPM-18 | Guest Survey Page | `reputation-manager/rpm-18-guest-survey-page/` | 4 |
| RPM-19 | Survey Thank-you Page | `reputation-manager/rpm-19-survey-thank-you-page/` | 4 |
| RPM-20 | Link Expired / Already Answered Page | `reputation-manager/rpm-20-link-expired-page/` | 4 |
| RPM-21 | Unsubscribe & Consent Page | `reputation-manager/rpm-21-unsubscribe-and-consent-page/` | 4 |
| RPM-M01 | Mobile: Home Summary | `reputation-manager/rpm-m01-home-summary/` | 5 |
| RPM-M02 | Mobile: Alerts | `reputation-manager/rpm-m02-alerts/` | 5 |
| RPM-M03 | Mobile: Review & Quick Reply | `reputation-manager/rpm-m03-review-and-quick-reply/` | 5 |
| RPM-M04 | Mobile: Approve Reply | `reputation-manager/rpm-m04-approve-reply/` | 5 |
| RPM-M05 | Mobile: My Cases | `reputation-manager/rpm-m05-my-cases/` | 5 |
| RPM-M06 | Mobile: Case Detail | `reputation-manager/rpm-m06-case-detail/` | 5 |

Record pages: RPM-03 one page per demo review (`rv-0001.html` …), RPM-09 one per demo survey; tabs of RPM-02, 04, 06, 07, 08, 11, 12, 13, 15 are linked pages (`index.html` + `<tab>.html`) like HKS-04. Drawers (RPM-D) and pop-ups (RPM-P) are `:target` states of the screen that opens them (same technique as RPS). Background processes show their effects (statuses, timestamps, toasts, logs).

## Sidebar group “Reputation Manager” (added in batch 2)

Overview (RPM-01) · Reviews (RPM-02, RPM-04) · Insights (RPM-06, RPM-07, RPM-15) · Surveys (RPM-08, RPM-12) · Service Recovery (RPM-13) · Admin → Reputation Setup (RPS-01) and Alerts (RPS-11). `data-group="rpm"` is added to the Management tab (`js/theme/theme-studio.js` CATS) and to `js/core/nav.js`.

## Widgets in existing modules (edit those files carefully)

| Code | Widget | Place in |
|---|---|---|
| RPM-W01 | Reviews & Feedback tab | Guest profile screen (GP) |
| RPM-W02 | Reputation tab | Reservation detail screen (RES) |
| RPM-W03 | In-house alerts panel | Front Desk dashboard / in-house list (FD) |
| RPM-W04 | Guest complaint badge | HK task / MT work order screens |
| RPM-W05 | Compensation line | Folio / guest bill screen (FO) |

Existing screens to edit: `reservation/rs-18-guest-profile/` (RPM-W01), `reservation/rs-07-reservation-details/` (RPM-W02), `front-desk/fd-07-in-house-guests/` and `fd-01-front-desk-home/` (RPM-W03 + RPM-P45), `housekeeping/hk-06-task-sheet-detail/`, `housekeeping/hk-17-housekeeping-requests/` and `engineering-and-maintenance/mt-03-work-order-detail/` pages (RPM-W04), `front-desk/fd-08-guest-folio/` (RPM-W05). Update their trackers and navigation maps too.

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

## Rules for the build

HTML + CSS only; existing design system; every field, column, tab, drawer, pop-up, button and status of the spec; no dead ends (every button opens a real page, tab, drawer or pop-up state; `reputation-manager/coming-next/#RPM-nn` links of RPS are replaced by the real page with `data-leads-to="RPM-nn"`); responsive; business rules of the end of the spec visible (approval ≤ 2/5, manual Post, policy warning, no review gating, no reward wording, consent / Suppressed, Reply on website, escalation level, GM approval above compensation limits, deactivate-not-delete, toasts and “Last changed by”).
Demo story: `docs/RPM_DEMO_DATA.md` (dates 22 Sep – 22 Oct 2026, hotel The Aviv Kochi; ADR / occupancy of RV, bookings FKnnnnn of RS).

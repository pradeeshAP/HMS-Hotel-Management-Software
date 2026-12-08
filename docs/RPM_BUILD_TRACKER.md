# RPM build tracker – Reputation Manager (HTML + CSS only)

> Brief: `docs/RPM_BUILD_INSTRUCTIONS.md` · Specification: `docs/RPM_SCREEN_SPEC.md` · Setup module (done): `docs/RPS_BUILD_TRACKER.md` · Demo story: `docs/RPM_DEMO_DATA.md` · Navigation: `docs/RPM_NAVIGATION_MAP.md` · Workflows: `docs/RPM_FLOW_INDEX.md`.

**Last updated:** 2026-11-16 · **all rows built** (pages in `reputation-manager/`, widgets in the Reservation, Front Desk, Housekeeping and Engineering pages). Batch column = the build prompt of `docs/RPM_BUILD_PROMPTS.md` (2 = shell, dashboard, inbox, details, approvals · 3 = insights, competitors, reports · 4 = surveys, invitations, guest pages · 5 = cases, widgets, mobile · 0 = shown through other screens).

**Counts in this tracker:** Drawer: 16, Pop-up: 38, Main screen: 24, Sub-screen (tab / section): 41, Widget in another module: 5, Background process (result states): 13, Output / report: 12 · 149 rows. Spec counts: 24 main screens, 46 sub-screens / widgets, 16 drawers, 38 pop-ups, 13 processes, 12 outputs & reports.

| Code | Name | Type | File | Batch | Built | Fields complete | Buttons wired | Phone checked | Notes |
|---|---|---|---|---|---|---|---|---|---|
| RPM-D01 | Notifications Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P38 | My Notification Preferences | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P01 | Property Switcher | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P02 | Date Range Picker | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P03 | Global Search | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P43 | Confirm Delete / Deactivate | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P44 | Unsaved Changes | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-01 | Reputation Dashboard | Main screen | reputation-manager/rpm-01-reputation-dashboard/ | 2 | Yes | Yes | Yes | Yes |  |
| RPM-D02 | KPI Details Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P04 | Customize Dashboard | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P05 | Export Dashboard | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-02 | Review Inbox | Main screen | reputation-manager/rpm-02-review-inbox/ | 2 | Yes | Yes | Yes | Yes |  |
| RPM-D03 | Inbox Filters Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P06 | Save View | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-D04 | Review Quick View Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P07 | Bulk Assign / Tag | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P08 | Import Reviews (CSV) | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-03 | Review Details | Main screen | reputation-manager/rpm-03-review-details/ | 2 | Yes | Yes | Yes | Yes |  |
| RPM-D05 | Match Booking Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P09 | Template Picker | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P10 | AI Reply Options | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P11 | Policy Warning | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P12 | Send for Approval | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P13 | Confirm Post | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P14 | Reply on Website | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P15 | Create Case | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P16 | Cannot Reply | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P17 | Assign Review | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-04 | Approval Queue | Main screen | reputation-manager/rpm-04-approval-queue/ | 2 | Yes | Yes | Yes | Yes |  |
| RPM-D06 | Approval Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P18 | Reject Reply | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-P19 | Bulk Approve | Pop-up | state of the screen that opens it (#rpm-p..) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-06 | Insights | Main screen | reputation-manager/rpm-06-insights/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-D08 | Topic Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-D09 | Department Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-07 | Competitors | Main screen | reputation-manager/rpm-07-competitors/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-D10 | Competitor Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-08 | Surveys | Main screen | reputation-manager/rpm-08-surveys/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-P23 | Create Survey | Pop-up | state of the screen that opens it (#rpm-p..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-09 | Survey Builder | Main screen | reputation-manager/rpm-09-survey-builder/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-D11 | Add Question Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-D12 | Question Settings Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-P24 | Logic / Branching | Pop-up | state of the screen that opens it (#rpm-p..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-P25 | Survey Preview | Pop-up | state of the screen that opens it (#rpm-p..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-P26 | Test Send | Pop-up | state of the screen that opens it (#rpm-p..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-P27 | Publish Survey | Pop-up | state of the screen that opens it (#rpm-p..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-10 | Survey Sending Rules | Main screen | reputation-manager/rpm-10-survey-sending-rules/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-P28 | Rule Simulation | Pop-up | state of the screen that opens it (#rpm-p..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-11 | Survey Results | Main screen | reputation-manager/rpm-11-survey-results/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-D13 | Survey Response Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-P29 | Export Results | Pop-up | state of the screen that opens it (#rpm-p..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-12 | Review Invitations | Main screen | reputation-manager/rpm-12-review-invitations/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-D14 | Campaign Editor Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-P30 | Message Preview | Pop-up | state of the screen that opens it (#rpm-p..) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-13 | Cases | Main screen | reputation-manager/rpm-13-cases/ | 5 | Yes | Yes | Yes | Yes |  |
| RPM-D15 | Case Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-P31 | Assign Case | Pop-up | state of the screen that opens it (#rpm-p..) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-P32 | Escalate Case | Pop-up | state of the screen that opens it (#rpm-p..) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-P33 | Resolve Case | Pop-up | state of the screen that opens it (#rpm-p..) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-P34 | Add Compensation | Pop-up | state of the screen that opens it (#rpm-p..) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-P35 | Create PMS Task | Pop-up | state of the screen that opens it (#rpm-p..) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-P36 | Reopen Case | Pop-up | state of the screen that opens it (#rpm-p..) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-D16 | Case Filters Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-15 | Reports | Main screen | reputation-manager/rpm-15-reports/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-D18 | Run Report Drawer | Drawer | state of the screen that opens it (#rpm-d..) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-P39 | Schedule Report | Pop-up | state of the screen that opens it (#rpm-p..) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-17 | Report Preview | Main screen | reputation-manager/rpm-17-report-preview/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-18 | Guest Survey Page | Main screen | reputation-manager/rpm-18-guest-survey-page/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-19 | Survey Thank-you Page | Main screen | reputation-manager/rpm-19-survey-thank-you-page/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-20 | Link Expired / Already Answered Page | Main screen | reputation-manager/rpm-20-link-expired-page/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-21 | Unsubscribe & Consent Page | Main screen | reputation-manager/rpm-21-unsubscribe-and-consent-page/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-M01 | Mobile: Home Summary | Main screen | reputation-manager/rpm-m01-home-summary/ | 5 | Yes | Yes | Yes | Yes |  |
| RPM-M02 | Mobile: Alerts | Main screen | reputation-manager/rpm-m02-alerts/ | 5 | Yes | Yes | Yes | Yes |  |
| RPM-M03 | Mobile: Review & Quick Reply | Main screen | reputation-manager/rpm-m03-review-and-quick-reply/ | 5 | Yes | Yes | Yes | Yes |  |
| RPM-M04 | Mobile: Approve Reply | Main screen | reputation-manager/rpm-m04-approve-reply/ | 5 | Yes | Yes | Yes | Yes |  |
| RPM-M05 | Mobile: My Cases | Main screen | reputation-manager/rpm-m05-my-cases/ | 5 | Yes | Yes | Yes | Yes |  |
| RPM-M06 | Mobile: Case Detail | Main screen | reputation-manager/rpm-m06-case-detail/ | 5 | Yes | Yes | Yes | Yes |  |
| RPM-P45 | Quick Case | Pop-up | state of the screen that opens it (#rpm-p..) | 5 | Yes | Yes | Yes | Yes | FD-07 #rpm-p45 |
| RPM-01-1 | KPI cards section | Sub-screen (tab / section) | reputation-manager/rpm-01-reputation-dashboard/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-01-2 | Score trend & by-website section | Sub-screen (tab / section) | reputation-manager/rpm-01-reputation-dashboard/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-01-3 | Needs attention panel | Sub-screen (tab / section) | reputation-manager/rpm-01-reputation-dashboard/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-02-1 | All tab | Sub-screen (tab / section) | reputation-manager/rpm-02-review-inbox/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-02-2 | Needs reply tab | Sub-screen (tab / section) | reputation-manager/rpm-02-review-inbox/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-02-3 | My reviews tab | Sub-screen (tab / section) | reputation-manager/rpm-02-review-inbox/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-02-4 | Replied tab | Sub-screen (tab / section) | reputation-manager/rpm-02-review-inbox/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-02-5 | Closed tab | Sub-screen (tab / section) | reputation-manager/rpm-02-review-inbox/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-03-1 | Review tab | Sub-screen (tab / section) | reputation-manager/rpm-03-review-details/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-03-2 | Guest & Stay tab | Sub-screen (tab / section) | reputation-manager/rpm-03-review-details/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-03-3 | Reply panel | Sub-screen (tab / section) | reputation-manager/rpm-03-review-details/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-03-4 | History tab | Sub-screen (tab / section) | reputation-manager/rpm-03-review-details/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-03-5 | Notes tab | Sub-screen (tab / section) | reputation-manager/rpm-03-review-details/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-04-1 | Waiting tab | Sub-screen (tab / section) | reputation-manager/rpm-04-approval-queue/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-04-2 | Approved tab | Sub-screen (tab / section) | reputation-manager/rpm-04-approval-queue/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-04-3 | Rejected tab | Sub-screen (tab / section) | reputation-manager/rpm-04-approval-queue/ (tab page or section) | 2 | Yes | Yes | Yes | Yes |  |
| RPM-06-1 | Topics tab | Sub-screen (tab / section) | reputation-manager/rpm-06-insights/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-06-2 | Departments tab | Sub-screen (tab / section) | reputation-manager/rpm-06-insights/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-06-3 | Words tab | Sub-screen (tab / section) | reputation-manager/rpm-06-insights/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-06-4 | Trends tab | Sub-screen (tab / section) | reputation-manager/rpm-06-insights/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-07-1 | Ranking tab | Sub-screen (tab / section) | reputation-manager/rpm-07-competitors/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-07-2 | Trends tab | Sub-screen (tab / section) | reputation-manager/rpm-07-competitors/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-07-3 | Topic gaps tab | Sub-screen (tab / section) | reputation-manager/rpm-07-competitors/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-08-1 | Active tab | Sub-screen (tab / section) | reputation-manager/rpm-08-surveys/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-08-2 | Draft tab | Sub-screen (tab / section) | reputation-manager/rpm-08-surveys/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-08-3 | Archived tab | Sub-screen (tab / section) | reputation-manager/rpm-08-surveys/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-09-1 | Questions tab | Sub-screen (tab / section) | reputation-manager/rpm-09-survey-builder/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-09-2 | Design tab | Sub-screen (tab / section) | reputation-manager/rpm-09-survey-builder/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-09-3 | Languages tab | Sub-screen (tab / section) | reputation-manager/rpm-09-survey-builder/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-09-4 | Settings tab | Sub-screen (tab / section) | reputation-manager/rpm-09-survey-builder/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-11-1 | Summary tab | Sub-screen (tab / section) | reputation-manager/rpm-11-survey-results/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-11-2 | Questions tab | Sub-screen (tab / section) | reputation-manager/rpm-11-survey-results/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-11-3 | Responses tab | Sub-screen (tab / section) | reputation-manager/rpm-11-survey-results/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-12-1 | Campaigns tab | Sub-screen (tab / section) | reputation-manager/rpm-12-review-invitations/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-12-2 | Activity tab | Sub-screen (tab / section) | reputation-manager/rpm-12-review-invitations/ (tab page or section) | 4 | Yes | Yes | Yes | Yes |  |
| RPM-13-1 | Board view | Sub-screen (tab / section) | reputation-manager/rpm-13-cases/ (tab page or section) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-13-2 | List view | Sub-screen (tab / section) | reputation-manager/rpm-13-cases/ (tab page or section) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-13-3 | In-house guests tab | Sub-screen (tab / section) | reputation-manager/rpm-13-cases/ (tab page or section) | 5 | Yes | Yes | Yes | Yes |  |
| RPM-15-1 | Library tab | Sub-screen (tab / section) | reputation-manager/rpm-15-reports/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-15-2 | Scheduled tab | Sub-screen (tab / section) | reputation-manager/rpm-15-reports/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-15-3 | History tab | Sub-screen (tab / section) | reputation-manager/rpm-15-reports/ (tab page or section) | 3 | Yes | Yes | Yes | Yes |  |
| RPM-W01 | Reviews & Feedback tab | Widget in another module | Guest profile screen (GP) | 5 | Yes | Yes | Yes | Yes | tab on every guest profile of RS-18 (123) |
| RPM-W02 | Reputation tab | Widget in another module | Reservation detail screen (RES) | 5 | Yes | Yes | Yes | Yes | tab on every reservation of RS-07 (128) |
| RPM-W03 | In-house alerts panel | Widget in another module | Front Desk dashboard / in-house list (FD) | 5 | Yes | Yes | Yes | Yes | panel on FD-07 + RPM-P45 |
| RPM-W04 | Guest complaint badge | Widget in another module | HK task / MT work order screens | 5 | Yes | Yes | Yes | Yes | badge on WO-2232 / 2233 / 2234 and panel on HK-17 |
| RPM-W05 | Compensation line | Widget in another module | Folio / guest bill screen (FO) | 5 | Yes | Yes | Yes | Yes | panel on the folio FK10008 (FD-08) |
| RPM-X01 | Review sync (connectors) | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes | result: rows and last sync times (RPM-01 by website, RPS-02 cards) |
| RPM-X02 | Review processor | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X03 | Text analysis | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X04 | Reply publisher | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X05 | Survey & invitation scheduler | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X06 | Case engine & SLA timer | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X07 | Alert engine | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X08 | Daily score calculator | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X09 | Report generator | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X10 | Event bridge | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes | system note on RPM-01 |
| RPM-X11 | Audit logger | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X12 | Connection monitor | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-X13 | Consent & retention job | Background process (result states) | statuses, timestamps, toasts, logs on the screens that show them | 0 | Yes | Yes | Yes | Yes |  |
| RPM-O01 | Public reply | Output / report | reputation-manager/rpm-o01-public-reply/ | 5 | Yes | Yes | Yes | Yes |  |
| RPM-O02 | Survey message | Output / report | reputation-manager/rpm-o02-survey-message/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-O03 | Review invitation message | Output / report | reputation-manager/rpm-o03-review-invitation-message/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-O04 | Alert notification | Output / report | reputation-manager/rpm-o04-alert-notification/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-O05 | Guest follow-up message | Output / report | reputation-manager/rpm-o05-guest-follow-up-message/ | 4 | Yes | Yes | Yes | Yes |  |
| RPM-R01 | Monthly reputation report | Output / report | reputation-manager/rpm-r01-monthly-reputation-report/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-R02 | Department scorecard | Output / report | reputation-manager/rpm-r02-department-scorecard/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-R03 | Reply performance report | Output / report | reputation-manager/rpm-r03-reply-performance-report/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-R04 | Survey & NPS report | Output / report | reputation-manager/rpm-r04-survey-and-nps-report/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-R05 | Competitor report | Output / report | reputation-manager/rpm-r05-competitor-report/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-R06 | Owner pack | Output / report | reputation-manager/rpm-r06-owner-pack/ | 3 | Yes | Yes | Yes | Yes |  |
| RPM-R07 | Audit log export | Output / report | reputation-manager/rpm-r07-audit-log-export/ | 3 | Yes | Yes | Yes | Yes |  |

**Evidence (2026-11-16):** `python tools/check-links.py` 1870 pages 0 broken; `check-anchors.py reputation-manager` 0 bad; `dead-click-scan.py` 0 findings; `modal-audit.mjs` 2,467 pop-ups 0 faults; `overflow-audit.mjs` 124 pages at 390 / 768 / 1440 px 0 problems; `design-audit.mjs` 3 accepted notes; `flow-check.py docs/checks/rpm-flows.txt` 27 of 27 PASS; `doc-coverage.py` 149 of 149 codes found.

## Open links

- None: every RPS link into the Reputation Manager opens the built page.

## Decisions

- Drawers, pop-ups and tabs are `:target` states and radio tabs; the case drawer RPM-D15 is on every Cases page (12 states); review pages rv-0001 to rv-0060 carry the reply pop-ups P09 to P17 and D05.
- Widgets were added with rpm_widgets.py of the kit: RS-18 tab (123 guests), RS-07 tab (128 reservations), FD-07 panel and Quick Case, MT-03 and HK-17 badges, FD-08 compensation panel (a scheduled line; the balance is not changed).
- In-house demo cases use real in-house guests of FD-07 (Fatima Al 114, Kavita Siddharth 201, Aswathy Vijay 202, Isha Vihaan 113, Ajay Jatin 219).
- Folder for each screen: `reputation-manager/rpm-nn-name/` (record pages: RPM-03 one page per demo review `rv-nnnn.html`, RPM-09 one page per demo survey `s-<key>.html`); mobile screens `rpm-m01…m06`; outputs `rpm-o01…o05`; reports `rpm-r01…r07`.
- The placeholder → real module mapping is in `docs/RPM_BUILD_INSTRUCTIONS.md`.

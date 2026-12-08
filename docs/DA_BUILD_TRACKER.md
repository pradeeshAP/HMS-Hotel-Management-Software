# DA build tracker – Dashboards & Approvals Module

HTML + CSS only. Kit: `../live screens_ARCHIVE/da-builders-2026-11-03/` (da_data.py, make_module_kit.py → da_lib / da_ui, build_da1.py DA-01 … 09, build_da2.py outputs and reports, add_group.py, add_next.py). Styles `css/aviv/approvals.css` (+ hr.css, revenue.css).

| Code | Name | Kind | Page | Status | Evidence |
|---|---|---|---|---|---|
| DA-01 | My Dashboard | Main screen | dashboards-and-approvals/da-01-my-dashboard/ | Done | widgets of the Front Office Manager role (Anita Menon), period filter, Personalise (#personalised). 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-02 | GM Dashboard | Main screen | dashboards-and-approvals/da-02-gm-dashboard/ | Done | rooms, forward, revenue by department vs budget and last year, money, operations, people, approvals by module, alerts; → DA-03, DA-05. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-03 | Approvals Inbox | Main screen | dashboards-and-approvals/da-03-approvals-inbox/ | Done | 16 request cards in 4 views (waiting 5, escalated 1, delegated 2, decided 5), quick approve / reject, bulk approve. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-04 | Approval Detail | Main screen | dashboards-and-approvals/da-04-approval-detail/ | Done | a page per open request (ar-NNNN.html, 8 pages): summary, context, attachments, history, five decisions with toasts. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-05 | Alerts | Main screen | dashboards-and-approvals/da-05-alerts/ | Done | 12 alerts in New / Acknowledged / Resolved, Acknowledge, Assign follow-up, Open source. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-06 | KPI Scorecards | Main screen | dashboards-and-approvals/da-06-kpi-scorecards/ | Done | 13 KPIs target / actual / variance / trend, HOD comments on misses, Export. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-07 | Delegation | Main screen | dashboards-and-approvals/da-07-delegation/ | Done | delegate form (#saved), 4 delegations Active / Scheduled / Ended, End now. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-08 | Daily Management Briefing | Main screen | dashboards-and-approvals/da-08-daily-management-briefing/ | Done | 7 sections, recipients and time, Send now (#sent), Preview → DA-O01. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-09 | Approval Reports | Main screen | dashboards-and-approvals/da-09-approval-reports/ | Done | cards DA-R01 … R04. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-X01 | Approval router | Background process | DA-03 / DA-04 system notes | Done | routes by module rule, applies delegation. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-X02 | Escalation timer | Background process | DA-03 / DA-04 | Done | escalated rows AR-2026-0478 and AR-2026-0479. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-X03 | Alert engine | Background process | DA-05 | Done | alerts from the DAS rules. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-X04 | Dashboard aggregator | Background process | DA-01 / DA-02 / DA-06 | Done | refresh every 5 minutes. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-X05 | Briefing sender | Background process | DA-08 | Done | 08:00 daily. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-O01 | Management briefing | Output | dashboards-and-approvals/da-o01-management-briefing/ | Done | email of 08:00. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-R01 | Approval register | Report | dashboards-and-approvals/da-r01-approval-register/ | Done | all requests of the month. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-R02 | Approval turnaround | Report | dashboards-and-approvals/da-r02-approval-turnaround/ | Done | by approver and level. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-R03 | Overrides and exceptions | Report | dashboards-and-approvals/da-r03-overrides-and-exceptions/ | Done | by approver. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |
| DA-R04 | Alerts summary | Report | dashboards-and-approvals/da-r04-alerts-summary/ | Done | by type and resolution time. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 13 / 13 PASS (docs/checks/da-flows.txt), overflow audit 360 – 1920 px 0 problems, theme audit 0 problems |

## Open links
Module buttons that should create approval requests (RS-20, PR-04, FN-06 …) keep their own screens; their requests appear in the inbox by description. RS-20 and PR-04 data are the same requests (FK10115, FK10062, FK10015, PR-2026-00412, PR-2026-00416).

## Decisions
- The signed-in user of the prototype is Anita Menon (Front Office Manager): the inbox shows her waiting (5), escalated (1), delegated (2) and decided (5) requests; the GM dashboard counts all 14 pending requests by module.
- Decisions are five buttons (Approve, Approve with change, Send back, Reject, Ask a question) – the comment is required for all but Approve (native validation; Approve is a formnovalidate button).
- Approval statuses Waiting, Escalated, Sent back, Approved, Rejected and Cancelled all appear in the demo data.
- Budget and last-year figures on the GM dashboard come from the model of RV (budget to be replaced by MIS & Budgeting).

## Design issues
None open.

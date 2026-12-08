# LG build tracker – User & Access Management Module

HTML + CSS only. Kit `../live screens_ARCHIVE/lg-builders-2026-11-03/` (lg_data.py – users from hr_data, owners from ows_data, limits from da_data, logs from an_calc; lg_lib.py shell (quotes every attribute); lg_ui.py; build_lg1.py LG-01 … 03, build_lg2.py LG-04 … 07, build_lg3.py LG-08 … 11, build_lg4.py outputs; add_links.py reverse links; add_next.py coming-next anchors AD-01, AD-08, IN-01, SY-01; add_group.py + lg_group.json). Styles `css/aviv/access.css` (+ owner.css). **After any rebuild run `python tools/add-table-sort.py user-and-access-management/<page>/index.html` for LG-02, 04, 08, 09, 11** (importing build_lg3 rebuilds its pages too).

Common evidence (2026-11-03): links 0 broken (1,650 pages), anchors 0 bad, flows 19 / 19 PASS (docs/checks/lg-flows.txt), overflow audit 360 · 390 · 768 · 1024 · 1280 · 1440 · 1920 · 2560 px 0 problems (176 page-sizes incl. sample user and role pages), theme audits pages / menus / bar (1025 – 1950 px every 5 px) / studio 0 problems, after-states checked in the browser, screenshots 1440 read.

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LG-01 | Super Admin Home | Main screen | user-and-access-management/lg-01-super-admin-home/ | Done | cards LG / AD / IN / SY with health (locked 2, failed today 1, integrations 1 with errors, backup 02:00 OK, licence to 31-03-2027), needs-attention list, 23 setup-module tiles, Go-live checklist → AD-08 (coming next). Common evidence |
| LG-02 | Users | Main screen | user-and-access-management/lg-02-users/ | Done | 180 accounts (169 Active, 2 Locked, 7 Inactive, 2 Pending activation) with roles, properties, last login, login method; status views, header filters (status, role, property, department), sortable; Edit → LG-03, Reset → LG-P01, Deactivate → confirm → row Inactive + toast, Bulk import → toast. Checked in the browser |
| LG-P01 | Reset Credentials | Pop-up | lg-02-users/#r-<user> | Done | what (password / PIN / OTP device / unlock), reason (required), identity checked (required) → #reset-done; shows the chosen user |
| LG-03 | User Form | Main screen | user-and-access-management/lg-03-user-form/ (new user from HR) + u-<user>.html (180 pages) | Done | user ID, name, employee (type-ahead, required for staff), type, email, mobile, properties, default property, department, roles (high-risk marked), language, time zone, valid from / to, login methods, status; conflict, high-risk and no-HR banners; Save → LG-02 (#created / #saved) or DA-03 for high-risk roles; Send activation; Effective permissions. Common evidence |
| LG-P02 | Effective Permissions | Pop-up | lg-03-user-form/u-<user>.html#lg-p02 | Done | modules × actions × scope × masks with source role, limits of the roles with links to the owning setup; Export → toast |
| LG-04 | Roles | Main screen | user-and-access-management/lg-04-roles/ | Done | 30 roles (26 templates + 4 custom) with description, template, users, high-risk, last changed; Permissions → LG-05; Users → panel; New role (copy from template) → LG-05 new role page + LG-04 #added row. Checked in the browser |
| LG-05 | Permission Matrix | Main screen | user-and-access-management/lg-05-permission-matrix/ + r-<role>.html (31 pages) | Done | module tree from the project's 488 screens, 7 action columns, scope per screen, field masks per module, high-risk cells outlined, changed cells highlighted until saved (CSS :default), Compare with a related role, Save (high-risk → GM). Checked in the browser |
| LG-06 | Limits by Role | Main screen | user-and-access-management/lg-06-limits-by-role/ | Done | 22 limits (DAS-01 approval types) × 11 approver roles + owner limit (OWS-03), Defined in → owning setup screen; Save → GM approval toast |
| LG-07 | Login Policy | Main screen | user-and-access-management/lg-07-login-policy/ | Done | password rules (10 / mix / no reuse 5 / 90 days or none with MFA), two-factor (managers + remote), SSO None, lockout 5 / 15 min, idle 20 min (POS / KDS exempt), dormant 60 days, login hours by role, network restriction. Common evidence |
| LG-08 | Devices | Main screen | user-and-access-management/lg-08-devices/ | Done | 37 devices (PCs, POS, KDS, tablets, phones, biometric, owner phones) – Active / Pending approval / Offline / Blocked; Approve → Active; Block / wipe (confirm) → Blocked. Checked in the browser |
| LG-09 | Active Sessions | Main screen | user-and-access-management/lg-09-active-sessions/ | Done | 16 signed-in users (names, devices and IPs as in the AN audit trail), 4 device sessions, remote vendor session flagged; Force log-out with required reason → row struck + toast |
| LG-10 | Access Review | Main screen | user-and-access-management/lg-10-access-review/ | Done | Q2 2026-27, reviewer Lakshmi Iyer, GM sign-off (required), 6 conflict rules, 22 findings (conflicts, no HR record, leavers, temporary, high-risk, dormant, owner) with keep / change / remove, 158 users without findings; Complete review → #done, report → LG-O02 |
| LG-11 | Login & Activity History | Main screen | user-and-access-management/lg-11-login-and-activity-history/ | Done | tabs login history, failed logins, permission changes, user activity (from the AN-08 audit trail); filters; Export toast; reports → LG-R01 |
| LG-X01 | Authorisation service | Background process | system notes LG-01, 03, 04, 05, 06 | Done | every screen and action checked against role, scope, masks, limits |
| LG-X02 | Login and MFA service | Background process | system notes LG-02, 07, 08, 09, 11 | Done | lockout, OTP, device check, session control |
| LG-X03 | HR sync | Background process | LG-02 / LG-03 notes, Arun George request, leavers Inactive | Done | joiner 22-10 09:05, exit 30-09 18:00 |
| LG-X04 | Dormant account check | Background process | LG-02 / 07 / 10 notes, Parvathy Das locked | Done | 02:30 nightly, 60 days |
| LG-X05 | Conflict checker | Background process | LG-03 banners, LG-04 / 10 notes | Done | R1 – R4 found |
| LG-O01 | User access report | Output / report | user-and-access-management/lg-o01-user-access-report/ | Done | active users with roles, properties, modules and actions; signatures |
| LG-O02 | Access review sign-off | Output / report | user-and-access-management/lg-o02-access-review-sign-off/ | Done | findings and decisions, rules, sign-off block |
| LG-R01 | Users and roles | Output / report | user-and-access-management/lg-r01-users-and-roles/ | Done | roles × users, status totals |
| LG-R02 | Login history and failures | Output / report | user-and-access-management/lg-r02-login-history-and-failures/ | Done | sign-ins and failures |
| LG-R03 | Permission change history | Output / report | user-and-access-management/lg-r03-permission-change-history/ | Done | 7 changes with old → new and approver |
| LG-R04 | Dormant and temporary accounts | Output / report | user-and-access-management/lg-r04-dormant-and-temporary-accounts/ | Done | locked, pending, temporary |
| LG-R05 | Segregation-of-duties conflicts | Output / report | user-and-access-management/lg-r05-segregation-of-duties-conflicts/ | Done | 4 conflicts with action and status |

## Open links
- AD-01 Property Administration, AD-08 Go-live Checklist, IN-01 Integrations, SY-01 System & Audit → `housekeeping-setup/coming-next/` until prompts 45 – 47 are built (relink then).

## Pending workflows
- None. F1 (HR-04 → LG-X03 → LG-03 → DA-03 → LG-08), F2 (exit → deactivate → sessions), F3 (LG-10 → LG-O02) click through.

## Decisions
- Users are generated from the HR master: employees whose jobs never use the system (security guards, kitchen stewards, bell boys, valet runners, housemen, PA attendants, therapists) have no login. Six people used across modules (Arjun Das, Rahul Varma, George Mathew, Sneha Joseph, Sneha Thomas, Anjali Varma) have no HR record – shown as an access-review finding rather than invented employee numbers.
- Owner and group users of OWS-02 are LG users of type Owner; an owner-app suspension (OWS) is separate from the LG status.
- LG-05 lists the module's screens only for modules the role can use; other modules show one row of module-level boxes ("tick to give access").
- Changed-cell highlighting uses the CSS `:default` state (no script).
- Outputs follow the project layout (one folder per code), not the `print/` sub-folder of the prompt.
- Horizontal menu: the User & Access group sits in the existing Tools tab, renamed **Admin**; "Food & Beverage" tab shortened to **F&B** and three bar breakpoints moved (1270 / 1510 / 1685 px) so 9 tabs fit at every width (the Management tab added earlier had made the bar too tight). tools/theme-audit.mjs studio now expects 9 tabs.
- Earlier OWS demo names that clashed with HR staff were renamed (Group CFO Harish Shenoy, owner Mathew Kurian, administrator Rohit Das).

## Design issues
- None open.

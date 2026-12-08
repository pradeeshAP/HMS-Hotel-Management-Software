# OWS build tracker – Owner App & Multi-property Setup

HTML + CSS only. Kit `../live screens_ARCHIVE/ows-builders-2026-11-03/` (ows_data.py records, ows_lib.py / ows_ui.py shell and helpers from the MSS kit, build_ows.py pages, shots.sh). Styles `css/aviv/owner.css` (shared with OW). Demo story `docs/OWS_DEMO_DATA.md`.

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| OWS-01 | Property Groups | Main screen | owner-app-and-multi-property-setup/ows-01-property-groups/ | Done | 5 properties from Super Admin, 8 groups as a group × hotel matrix (name, type, parent, hotels, status incl. Inactive G-08), hierarchy map; Add group → #added (G-09 row + map card), Save → #saved, Cancel. 2026-11-03: links 0 broken, anchors 0 bad, flows 12/12 PASS (docs/checks/ows-flows.txt), overflow audit 360 – 2560 px 0 problems, console clean, screenshots 1440 / 360 read |
| OWS-02 | Owner & Group Users | Main screen | owner-app-and-multi-property-setup/ows-02-owner-and-group-users/ | Done | 10 user cards (5 owners, 2 group heads, 3 group finance; 8 Active, 2 Suspended), role, properties / groups, device display, views by role / suspended; Suspend / Reactivate per user → status swap + toast; Add user (type-ahead Super Admin users) → #added card. Same checks as OWS-01 |
| OWS-03 | Owner Approvals & Alerts | Main screen | owner-app-and-multi-property-setup/ows-03-owner-approvals-and-alerts/ | Done | route example PR-2026-00412 ₹6,85,000 (DA-03), 10 approval types after the GM (Always / Above amount / Never, GM approval values ₹5,00,000 / ₹1,00,000 / budget always), 10 owner alerts, daily summary 08:00 (required), weekly summary, quiet hours; Add approval → #added, Add alert → #added2. Same checks |
| OWS-04 | App Content & Branding | Main screen | owner-app-and-multi-property-setup/ows-04-app-content-and-branding/ | Done | 11 KPI tiles with order + shown (default 7 of the spec, Kochi 21 Oct figures from AN-03 / FN-01), phone preview in the saved order, pack visibility (4, all on), branding (app name, logo file, colours, light theme); Add tile → #added (row + preview tile). Same checks |
| OWS-05 | Sharing & Consolidation | Main screen | owner-app-and-multi-property-setup/ows-05-sharing-and-consolidation/ | Done | guest profiles Off with BR-01 privacy rule (switching on shows the notice and locks Save until confirmed – checked in the browser), company accounts and blacklist On, rates overview; currency INR, financial year (ACS-04), elimination; include properties 4 of 5 (240 rooms); Add sharing rule → #added. Same checks |
| OWS-X01 | Setup audit logger | Background process | "System – setup audit logger" panel on OWS-01 … 05 | Done | last 3 changes with user, time and old → new on every screen; Save toast names OWS-X01 |

## Open links
- Super Admin (prompt 45 AD) owns properties and users – shown here as read-only data, no link yet.
- Owner App module (prompt 43 OW) – to be linked from OWS when built.

## Pending workflows
- F1 step 3 "the owner installs the app and registers the phone" – belongs to OW (prompt 43).

## Decisions
- The project is one live hotel; the group adds four sister properties (ZMN, ZAL, ZCB, ZTV) with group-level data only. Names fixed in `docs/OWS_DEMO_DATA.md` for OW and AD.
- Properties multi-select on OWS-01 is a group × hotel checkbox matrix; on OWS-02 a "Change access" panel per user.
- OWS-03 adds weekly summary and quiet hours beside the daily summary time (spec field kept, default 08:00). Owner approvals never auto-approve; reminder after the response time.
- OWS-05 adds "Rates overview (read only)" – named in the module purpose ("rates overview") but not in the field table. BR-01 without JavaScript: the confirmation is not `required` (a hidden required box would block every save); instead Save is locked by CSS until it is ticked.
- "Add" on OWS-05 adds a sharing rule (data + group).

## Design issues
- None open.

# Reputation Manager (RPM) + Reputation Setup (RPS) – Claude Code build prompts (HTML + CSS)

## Before you start (one-time, by you)

1. Copy these files into the project's `docs/` folder (`D:\PMS (OR) HMS\live screens\docs\`):
   - `RPM_SCREEN_SPEC.md` – every RPM screen, tab, drawer, pop-up, field, button and target
   - `RPS_SCREEN_SPEC.md` – the new setup module (RPS), written because there were no setup documents
   - `RPM-01_Reputation_Manager_Functional_Specification.pdf`, `RPM-02_Reputation_Manager_Screen_Inventory_and_Flows.pdf`, `RPM-03_Reputation_Manager_GM_Approval.pdf`
2. Open Claude Code in `D:\PMS (OR) HMS\live screens`.
3. Paste the prompts **one at a time, in order**. Wait for each to finish and check its tracker before the next.
4. If a prompt stops halfway (context limit), paste the **Continue prompt** at the end of this file.

---

## PROMPT 0 – Read, plan and write the build documents (no screens yet)

```
We are adding two new modules to this hotel PMS prototype: RPS – Reputation Setup (setup module) and RPM – Reputation Manager (operational module). Build them in HTML and CSS only, exactly like the existing modules.

STEP 1 – Read before doing anything:
- CLAUDE.md (all of it – it is the project's rules) and README.md
- docs/DESIGN_SYSTEM_REFERENCE.md, docs/DESIGN_RULES_FROM_FEEDBACK.md, docs/ALIGNMENT.md, docs/DATA_MODEL.md, docs/API_CONTRACT.md
- docs/flow-audit/DEAD_ENDS.md and the latest docs/CHANGE_ROUND_*.md files (they contain rules learned from feedback)
- The build docs of one setup module and its operational module as the pattern: docs/HKS_* and docs/HK_* (or the closest *_BUILD_INSTRUCTIONS.md, *_BUILD_TRACKER.md, *_DEMO_DATA.md, *_NAVIGATION_MAP.md, *_FLOW_INDEX.md, *_FINAL_VERIFICATION.md)
- The prompts in PMS_Claude_Code_Build_Prompts/ (to see how earlier modules were requested)
- 2 finished screens of housekeeping-setup/ and 3 of housekeeping/ (list, detail/record page, dashboard) incl. their CSS, plus css/, common/, js/config.js and assets/icons/sprite.svg – learn the shell, sidebar, header, page heading, cards, tables, filters, tabs, drawers, pop-ups, toasts, empty states, status chips, form layouts, mobile cards, output (-o) and report (-r) pages
- docs/RPM_SCREEN_SPEC.md, docs/RPS_SCREEN_SPEC.md and the three RPM PDFs in docs/

STEP 2 – Map placeholders to real modules. The specs use placeholder module codes GP (guest profile), RES (reservations), FD (front desk), HK, MT (engineering & maintenance), FO (folio / billing), CM (channel manager / integrations), RM (revenue management), NT (notifications), UA (user & access management), DA (dashboards & approvals), BI (analytics & reports). Find the real module codes, folders and exact screen files for: guest profile, reservation detail, front-desk in-house / dashboard, HK task, MT work order, folio, approvals inbox, notification settings, users & roles, revenue dashboard, integrations. Write this mapping table.

STEP 3 – Write these docs, following the exact format of the existing module docs:
- docs/RPS_BUILD_INSTRUCTIONS.md and docs/RPM_BUILD_INSTRUCTIONS.md – screen list with folder/file names (reputation-manager-setup/rps-01-…/index.html + rps-01-….css, reputation-manager/rpm-01-…/index.html + css, record pages like the project's other per-record pages, -o and -r pages for outputs and reports), the shell/sidebar entries, which shared CSS each page includes, how tabs / drawers / pop-ups will be built (copy the mechanism the existing modules use – do not invent a new one), the placeholder→real module mapping, and the list of existing screens that must be edited to add RPM-W01…W05 widgets and links.
- docs/RPS_BUILD_TRACKER.md and docs/RPM_BUILD_TRACKER.md – one row per screen, tab, drawer, pop-up, output and report from the two spec files, with columns: code, name, type, file, built, fields complete, buttons wired, phone checked, notes. Count must equal the spec counts.
- docs/RPS_DEMO_DATA.md and docs/RPM_DEMO_DATA.md – realistic data for The Fern Kochi, Series by Marriott (92 rooms: WGR 48, FCR 40, FCS 3, FPS 1), reusing staff and guest names already used in other *_DEMO_DATA.md files. Include: about 60 reviews across Google, Booking.com, Expedia, Tripadvisor, Agoda, MakeMyTrip, Goibibo (mix of 1–5 stars, English plus a few Hindi / Malayalam, some matched to bookings, every review and reply status represented), 12 cases in every status and priority, 3 surveys with responses and NPS, 2 invitation campaigns, 4 competitors named "Competitor 1–4 (to confirm)", alert rules, templates, departments and topics as in RPS_SCREEN_SPEC.md, dates around November 2026.
- docs/RPS_NAVIGATION_MAP.md and docs/RPM_NAVIGATION_MAP.md – every link and button → target file, including links into and out of other modules.
- docs/RPM_FLOW_INDEX.md – every workflow from RPM_SCREEN_SPEC.md ("Workflows that must be clickable end to end") as a numbered click path with file names.

Rules for the whole job:
- HTML and CSS only. Do not add new JavaScript files or new inline scripts. Use only the shared files every existing page already includes, in the same way. Interactive states (tabs, drawers, pop-ups, filters, steps of a wizard, success states) must be built with the same technique the existing modules use; where something cannot be shown without JS, build it as its own state page (e.g. …/index.html#p15 or a separate state file) like existing modules do.
- Use the existing design system only: existing CSS variables, classes, components, icons from assets/icons/sprite.svg, fonts in assets/fonts, illustrations in assets/illustrations. Add module CSS only for layout that does not exist yet, using the existing tokens – no new colours, fonts, shadows or radii.
- Nothing from the spec files may be left out: every field (with its type, required marker, default value, help text for rules), every column, every tab, every drawer, every pop-up, every button, every status chip, every empty / error / no-access state, and every target link.
- No dead ends: every button and link opens a real page, tab, drawer or pop-up state; every drawer and pop-up has a working close / cancel back to its screen; every record in a list opens its record page; breadcrumbs work; nothing uses href="#" or a missing file.
- Responsive like the rest of the project (laptop, tablet, phone, mobile cards for lists).
- Do not build anything yet. When the docs are written, show me the mapping table and the counts, then stop.
```

---

## PROMPT 1 – Build the setup module RPS (Reputation Setup)

```
Build the RPS – Reputation Setup module now, from docs/RPS_SCREEN_SPEC.md, docs/RPS_BUILD_INSTRUCTIONS.md, docs/RPS_DEMO_DATA.md and docs/RPS_NAVIGATION_MAP.md. Follow CLAUDE.md, docs/DESIGN_SYSTEM_REFERENCE.md and docs/DESIGN_RULES_FROM_FEEDBACK.md and copy the patterns of housekeeping-setup/.

Build all 16 screens RPS-01 to RPS-16, all 6 drawers RPS-D01 to D06, all 17 pop-ups RPS-P01 to P17 (the connect wizard RPS-P01 has all 5 steps as separate states), and outputs RPS-O01 (settings audit report page) and RPS-O02 (import template preview page).

For every screen:
- the module sidebar group "Reputation Setup" with the 16 menu items in the spec order, current item highlighted; add the group to the main sidebar / setup index exactly where other setup modules are listed
- page heading, breadcrumb, and every section, field, column, default value and seed row in the spec, filled with the demo data
- required markers, help text for each validation rule, "Last changed by … on …", "To confirm" chips on values marked (to confirm), "Pending GM approval" banner state on the screens whose settings need approval
- every button wired to its target in the spec; every drawer / pop-up with all fields and Save / Cancel / Close that return to the screen
- the go-live readiness panel and validation result state on RPS-01 with a link to each problem
- empty, error and no-access states the way other setup modules show them

Then add a "Reputation Setup" link in the RPM sidebar position (it will be built next) and in any global settings / setup hub page the project has.

Update docs/RPS_BUILD_TRACKER.md row by row as you finish. At the end, run the project's link and dead-click checks (see tools/ and CLAUDE.md – e.g. check-links.py, dead-click-scan.py, flow-deadends.py, modal-audit.mjs) on reputation-manager-setup/ and fix everything they report. Show me the tracker totals.
```

---

## PROMPT 2 – RPM batch 1: shell, dashboard, review inbox, review details, approvals

```
Build the first batch of RPM – Reputation Manager from docs/RPM_SCREEN_SPEC.md (that file is the checklist), docs/RPM_BUILD_INSTRUCTIONS.md, docs/RPM_DEMO_DATA.md and docs/RPM_NAVIGATION_MAP.md. Same rules as before: HTML and CSS only, existing design system, nothing missing, no dead ends.

Build:
1. The module shell: sidebar group "Reputation Manager" with Overview (RPM-01), Reviews (RPM-02, RPM-04), Insights (RPM-06, RPM-07, RPM-15), Surveys (RPM-08, RPM-12), Service Recovery (RPM-13), and Admin → Reputation Setup (RPS-01) and Alerts (RPS-11). Add the group to the main sidebar / home the same way other modules are added.
2. Global elements: property switcher RPM-P01, period picker RPM-P02, global search RPM-P03 (with a results state), notifications drawer RPM-D01 (alerts of every type linking to the right review / approval / case), My notification preferences RPM-P38, confirm RPM-P43, unsaved changes RPM-P44 – reuse the project's existing header components if they already exist.
3. RPM-01 Reputation Dashboard with all KPI cards, trend and by-website section, Needs attention panel, top topics, competitor rank, KPI details drawer RPM-D02 (one state per KPI), Customize RPM-P04, Export RPM-P05; connection-error banner linking to RPS-02.
4. RPM-02 Review Inbox with tabs RPM-02-1…5 (each tab a real state with correct rows and counts), all columns, search, saved views, filters drawer RPM-D03, Save view RPM-P06, bulk bar and Bulk assign / tag RPM-P07, Import reviews RPM-P08 (upload, mapping, preview states), quick view drawer RPM-D04.
5. RPM-03 Review Details as one record page per demo review (like the project's other per-record pages), with header, tabs RPM-03-1 Review, -2 Guest & Stay, -4 History, -5 Notes, reply panel RPM-03-3, and all pop-ups/drawers: Template picker P09, AI reply options P10, Policy warning P11, Send for approval P12, Confirm post P13, Reply on website P14 (for Tripadvisor / Agoda / MakeMyTrip / Goibibo reviews), Create case P15, Cannot reply P16, Assign P17, Match booking drawer D05. Show the reply status banners: Waiting approval, Waiting for website, Live, Rejected (with reason and Edit), Failed (with Retry), Marked as replied. Translate toggle shows the translated text for Hindi / Malayalam reviews.
6. RPM-04 Approval Queue with tabs Waiting / Approved / Rejected, approval drawer RPM-D06, Reject reply P18, Bulk approve P19.

Every review row opens its own RPM-03 page; every case link opens the case drawer state (RPM-D15 will be built in batch 4 – create its file now with the header and link it, then finish it in batch 4). Update the tracker and run the dead-click and link checks on what you built.
```

---

## PROMPT 3 – RPM batch 2: insights, competitors, reports

```
Continue RPM from docs/RPM_SCREEN_SPEC.md. Build:
1. RPM-06 Insights with filters and tabs RPM-06-1 Topics, -2 Departments, -3 Words, -4 Trends; Topic drawer RPM-D08 (one state per demo topic, sentences link to their RPM-03 pages); Department drawer RPM-D09 (links to RPM-13 filtered); "Edit mapping" links to RPS-06.
2. RPM-07 Competitors with tabs Ranking, Trends, Topic gaps; Competitor drawer RPM-D10; Add / edit competitor and Remove link to the RPS-12 screen and its pop-up RPS-P09 / RPS-P12.
3. RPM-15 Reports with tabs Library, Scheduled, History; Run report drawer RPM-D18; Schedule report RPM-P39; RPM-17 Report Preview; Delete schedule uses RPM-P43.
4. The seven report pages RPM-R01 Monthly reputation report, R02 Department scorecard, R03 Reply performance, R04 Survey & NPS, R05 Competitor report, R06 Owner pack (score next to ADR / RevPAR), R07 Audit log export – printable pages in the same style as the project's existing -r report pages, filled with demo data.
Charts must use the project's existing chart styling (check how other dashboards and report pages draw charts – CSS / SVG). Update the tracker and run the checks.
```

---

## PROMPT 4 – RPM batch 3: surveys, invitations and guest pages

```
Continue RPM from docs/RPM_SCREEN_SPEC.md. Build:
1. RPM-08 Surveys with tabs Active / Draft / Archived; Create survey RPM-P23; pause / archive confirm.
2. RPM-09 Survey Builder (one page per demo survey) with tabs Questions, Design, Languages, Settings; Add question drawer RPM-D11 (all question types); Question settings drawer RPM-D12; Logic / branching RPM-P24; Preview RPM-P25 (phone and desktop states); Test send RPM-P26; Publish RPM-P27 (checklist incl. failed-checklist state); unsaved changes guard.
3. RPM-10 Survey Sending Rules with every field (trigger, send after, window, channel order, sender, room types, sources, minimum nights, exclusions, frequency, consent) and Rule simulation RPM-P28.
4. RPM-11 Survey Results with tabs Summary, Questions, Responses; Response drawer RPM-D13 with Create case RPM-P15 and link to the guest profile; Export RPM-P29.
5. RPM-12 Review Invitations with tabs Campaigns / Activity; Campaign editor drawer RPM-D14; Message preview RPM-P30 (email, WhatsApp, SMS states); pause / activate confirm.
6. Guest-facing pages (public, no PMS sidebar, hotel branding, phone-first): RPM-18 Guest Survey Page (all question types, progress bar, language switch, consent checkbox, validation error state), RPM-19 Thank-you page with "Review us on Google / Tripadvisor" buttons shown to every guest, RPM-20 Link expired / already answered (two states), RPM-21 Unsubscribe & consent page with saved state.
7. Output pages RPM-O02 Survey message, RPM-O03 Review invitation message, RPM-O04 Alert notification examples, RPM-O05 Guest follow-up message – email, WhatsApp and SMS previews like the project's other -o pages; links inside them open RPM-18 / RPM-19 / RPM-21.
No screen may send review invitations only to high scorers. Update the tracker and run the checks.
```

---

## PROMPT 5 – RPM batch 4: cases, widgets in other modules, mobile

```
Continue RPM from docs/RPM_SCREEN_SPEC.md. Build:
1. RPM-13 Cases with Board view RPM-13-1, List view RPM-13-2, tabs All / My cases / Overdue / In-house RPM-13-3, filters drawer RPM-D16, Create case RPM-P15.
2. RPM-D15 Case drawer – one state per demo case – with header (number, status, priority, time left, escalation level, assignee), tabs Details, Activity, Linked task, Compensation, and pop-ups Assign RPM-P31, Escalate RPM-P32, Resolve RPM-P33 (with guest message option), Add compensation RPM-P34 (show "Needs GM approval" state above the role limit, linking to the real approvals inbox), Create PMS task RPM-P35 (HK or MT), Reopen RPM-P36. The origin link opens the review (RPM-03) or survey response (RPM-D13).
3. Widgets inside existing modules (edit those existing files carefully, keep their design, update their trackers / navigation maps too):
   - RPM-W01 "Reviews & Feedback" tab on the guest profile screen
   - RPM-W02 "Reputation" tab on the reservation detail screen
   - RPM-W03 "In-house alerts" panel on the front-desk dashboard / in-house list, with Quick case RPM-P45
   - RPM-W04 "Guest complaint" badge on the linked HK task and MT work order pages (use the same task numbers as the RPM demo cases)
   - RPM-W05 compensation line with case link on the folio page of the guest who received compensation
   Every widget link opens the right RPM page or case drawer, and RPM pages link back to these screens (guest profile, reservation, HK task, MT work order, folio).
4. Mobile screens RPM-M01 Home summary, M02 Alerts, M03 Review & quick reply, M04 Approve reply, M05 My cases, M06 Case detail (with Add photo and Resolve), built like the project's existing phone screens (for example the housekeeping or engineering phone pages), linked from a push-notification example.
Update both trackers and the navigation maps, then run the checks across the edited modules too.
```

---

## PROMPT 6 – Connect everything and remove dead ends

```
Now connect RPS and RPM to the whole project and prove there are no dead ends.
1. Follow every click path in docs/RPM_FLOW_INDEX.md from the first page to the last, file by file, and fix any break.
2. Check every row of docs/RPM_NAVIGATION_MAP.md and docs/RPS_NAVIGATION_MAP.md: each source has the link, each target exists and shows the right state.
3. Add the module to every hub / index / sitemap / search / menu page the project keeps (README module list, root index, setup index, any progress or build-progress page – run tools/build-progress.py or nav-map.py if CLAUDE.md says so).
4. Run every audit the project normally runs (as listed in CLAUDE.md / docs/checks/): link check, anchor check, dead-click scan, flow dead-ends, modal audit, tab audit, filter-bar audit, overflow / layout audit, contrast and dark-theme scans, phone audits and screenshots. Fix every issue in RPS and RPM and in the widgets you added.
5. Add rows for RPS and RPM to docs/checks/journeys.md and docs/flow-audit (fields-reputation-manager-setup.md like the other fields-*.md files).
Show me the list of problems found and fixed.
```

---

## PROMPT 7 – Field-by-field coverage check and final verification

```
Do a strict coverage check against the specs – nothing may be missing.
1. Go through docs/RPS_SCREEN_SPEC.md and docs/RPM_SCREEN_SPEC.md section by section. For every screen, tab, drawer, pop-up, field, column, button, status name, seed row and target, find it in the HTML. Write the result to docs/RPS_FINAL_VERIFICATION.md and docs/RPM_FINAL_VERIFICATION.md in the same format as the other *_FINAL_VERIFICATION.md files: item, file, found yes/no, note. Build anything missing, then re-check until every row is "yes".
2. Check the business rules listed at the end of RPM_SCREEN_SPEC.md are visible in the UI (approval on ≤ 2/5, manual Post for AI drafts, policy warning, review invitations to every guest, no reward wording, consent / suppressed states, "Reply on website" for non-API sites, escalation level, GM approval above compensation limits, deactivate-not-delete, toasts and "last changed by").
3. Check the counts: screens, tabs, drawers, pop-ups, outputs and reports equal the spec counts.
4. Check every page on phone, tablet and laptop widths as the project's phone/layout tools do.
5. Update both trackers to 100%, add the module to docs/BUILD_LOG.md and BUILD_TRACKER.md like earlier modules, and commit with a message in the same style as earlier commits, e.g. "Reputation Setup (RPS): … " and "Reputation Manager (RPM): … ".
Report the final counts and any item you could not build and why.
```

---

## CONTINUE PROMPT (use whenever a prompt stops halfway)

```
Continue the current RPS / RPM build exactly where you stopped. Read docs/RPS_BUILD_TRACKER.md and docs/RPM_BUILD_TRACKER.md, find the rows not yet complete for the current batch, re-read the matching sections of docs/RPS_SCREEN_SPEC.md / docs/RPM_SCREEN_SPEC.md, and finish them with the same rules (HTML + CSS only, existing design system, every field, no dead ends). Update the tracker and run the link / dead-click checks on what you built.
```

## FIX PROMPT (use after you review screens)

```
Change round for RPS / RPM. Apply these changes: <list your changes>. Record them in a new docs/CHANGE_ROUND_<date>.md like the earlier change rounds, update the specs (docs/RPM_SCREEN_SPEC.md / docs/RPS_SCREEN_SPEC.md), trackers and navigation maps, then run the link, dead-click and phone checks again.
```

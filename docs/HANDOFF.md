# HANDOFF – read this first when you (a new Claude session or account) take over

> **2026-11-04 – change round finished (read `CHANGE_ROUND_2026-11-04.md`):** new RS-25, RS-26, RS-27, in-house extension on RS-08, day-wise rates on RS-11.

> **2026-10-28 – project restructured (read `CODE_AUDIT.md`).** Every screen now has its own folder (`reservation/rs-05-new-reservation/index.html` + `rs-05-new-reservation.css`), shared styles are only in `css/aviv/`, and the pages are edited by hand. The Python generators, the Node stamper, `static-src/` and the screenshot folder were retired to `../live screens_ARCHIVE/`. Anywhere below that mentions `docs/tools/…`, `rebuild-*.sh`, `stamp-static-pages.mjs`, `css/pages/…`, `css/aviv/screens/…` or flat file names such as `reservation/rs-05-new-reservation.html` describes the **old** workflow – use the folder layout in `README.md` instead.

> **2026-10-26 – the Front Desk build has started.** For Front Desk Setup (FDS), Front Desk (FD) and CM-03…06 read **`docs/FD_HANDOFF.md`** first (it has its own tracker `docs/FD_BUILD_TRACKER.md`). This file still describes the Reservation / Reservation Setup build and the shared tooling.

You are continuing a **frontend-only hotel PMS** for **The Aviv Kochi** (plain HTML / CSS / JavaScript, mock data in the browser, no frameworks, no npm, no backend). Another Claude session built everything so far. This file tells you exactly where things stand and how to carry on **without missing anything**.

> **Last updated:** 2026-10-22 · **Status line (keep this one line current):**
> `Stages 00–03 DONE (JavaScript) · RSS-01 DONE (JS) · EVERY other screen RSS-02 … RSS-26 and RS-01 … RS-23 (with all sub-screens, pop-ups, outputs) DONE as STATIC HTML+CSS · processes (…-X…) Deferred – needs backend · RS-09 redesigned 2026-10-26 (docs/RS09_ROOM_ASSIGNMENT_REVIEW.md) · NEXT: review pass with the user, then Stage 11/12 closing documents (see §9)`

> ## ⚠ READ THIS BEFORE ANYTHING ELSE – build mode changed (user decision, 2026-10-22)
> **What is already built (everything with JavaScript) stays as it is – do not rewrite it.**
> **Every screen not yet built (RSS-03 onwards, all RS-xx, remaining CM) is built with HTML and CSS ONLY – no JavaScript, no mock service, no scenario, no unit tests, no API-contract rows.**
> The full recipe, the native replacements for JS behaviour (tabs, pop-ups, switches) and the stamping helper are in **`docs/STATIC_SCREENS.md`** – it **replaces §5 and the Stage 04 recipe below for all remaining screens**. Sections 5, 8 and 9 below describe the old JavaScript way and now apply only to the screens already built.

---

## 1. Read in this order (about 10 minutes)
1. `docs/HANDOFF.md` (this file), then **`docs/STATIC_SCREENS.md`** (how every remaining screen is built – HTML + CSS only).
2. `CLAUDE.md` – project rules (stack, design rules, coding conventions, domain quick reference).
3. `docs/BUILD_TRACKER.md` – **single source of truth**: one row per code (278), evidence per stage, *Open links*, *Pending workflows*, *Decisions*. Continue from the first row that is not `Done`.
4. `docs/BUILD_INSTRUCTIONS.md` – the full build brief (Parts A–G). Part A = how to work; Part E/F list every screen card (purpose, opened from, leads to, data flow, sub-screens, pop-ups, outputs). **Re-read the card of a screen before building it.**
5. `docs/DATA_MODEL.md` – collections, money / date conventions, inventory, GST and rate rules.
6. `docs/BUILD_LOG.md` (what each stage built) and `docs/API_CONTRACT.md` (every service function as an endpoint – **add rows for every new service function**).

**The four source PDFs named in the brief (`Screen_Inventory_and_Flows.pdf`, `Reservation_Module_Functional_Specification.pdf`, `Reservation_Setup_GM_Approval.pdf`, `Reservation_Module_GM_Approval.pdf`) were never supplied** – the build so far follows the brief only. If they appear in `docs/`, read them and note any differences under *Decisions* in the tracker (documents win over the brief).

## 2. How to run and verify
- App is served at **http://localhost:5500** (the user's VS Code Live Server, "Go Live"). If nothing is serving that port, start a **no-cache** static server for this folder on 5500 (a tiny Python `http.server` subclass sending `Cache-Control: no-store`; the plain one caches ES modules and shows stale code).
- **Tests:** `/dev-tools/tests/` (in-browser runner; results also in `<pre id="results">`). Headless:
  `chrome --headless=new --disable-gpu --virtual-time-budget=120000 --dump-dom http://localhost:5500/tests.html` → read `<pre id="results">`. Add `--force-prefers-reduced-motion` for the reduced-motion test. Current: **272 tests, all passing** (headless); `data-running` on `<body>` shows which test a hung run stopped at.
- **Screen verification harness:** `/dev-tools/verify/?all=1` (or `?screen=RS-05`, `?stage=04`). It opens each *built* screen in an iframe, checks `data-code` of every sub-screen / pop-up / output, `data-opens` triggers, `data-leads-to` links, runs the screen's scenario, checks accessibility (names, labels, landmarks, heading order, **contrast of rendered text**) and demands a clean console. Results JSON in `<pre id="results">`.
- **Screenshots:** headless `--screenshot=<absolute path> --window-size=1280,860` (the in-app browser pane is tiny). Crop tall pages with Pillow. Pages need a session: use a temporary `_shot.html` that writes `sessionStorage["avivpms.session"]` and redirects (**delete it afterwards**).
- **Real key presses** are possible in the browser pane (`computer` key / type). Always pass `tabId` and make sure the localhost tab is fronted (`tabs_select`) – a hook may open extra `file://` tabs that steal focus and slow timers.
- Page URL switches (not saved): `?theme=dark|light`, `?density=compact`, `?mockDelay=0` (no simulated latency – automated checks use it).
- Lighthouse is not available; accessibility is covered by `js/verify/a11y.js`. The user should still run Lighthouse once on key pages.

## 3. Demo sign-in (demo only – no real security)
Password **`Aviv@2026`**, one-time code **`123456`**, PIN **`2026`** (PIN users: Rahul Varma, Thomas Kurian). Users (all `@avivkochi.example`): Vikram Nair (General Manager), Meera Pillai (Front Office Manager), **Anita Menon (Reservation Manager – default demo user)**, Rahul Varma / Sneha Joseph / Thomas Kurian (Reservation Agents), Arjun Das (Revenue Manager), Farah Khan (Sales Manager), George Mathew (Accounts), System Admin (Admin). Login page: `/common/cm-01-login/`. Developer panel `/dev-tools/dev-panel/` (Admin / GM only): reset or rebuild demo data, business date, **try other roles**, short idle timeout, backup / restore, escalate approvals, run simulated processes, event log, *Check data*.

## 4. What exists (map of the code)
```
index.html → redirects to login or home      login.html (CM-01)       welcome.html (SYS-00 proof page)
design.html (component gallery)   coming-next.html (placeholder for unbuilt screens)   dev.html   tests.html   verify.html
common/cm-02-search/ (CM-02)
css/   tokens.css base.css layout.css components.css print.css  pages/<name>.css
js/core/        shell.js (sidebar, top bar, palette, help, notifications, guard, idle) · screens.js (registry of 50 screens) · permissions.js · auth.js (session)
                store.js (localStorage DB) · events.js · format.js (money = integer paise, ISO dates) · dom.js (h()) · prefs.js · router.js · idle.js · palette.js · shortcuts.js · fuzzy.js · processes.js · random.js
js/components/  button fields combobox datepicker display nav dialog toast overlay menu table calendar-grid charts icons …
                request-approval (CM-P04) unsaved (CM-P05) session-warning (CM-P06) confirm (CM-P07) export-options (CM-P08) property-switcher (CM-P09) audit-timeline
js/domain/      schemas.js (70 collections) models.js (GENERATED types) validators.js fieldrules.js schema.js · gst.js rates.js pricing.js inventory.js · approvals.js search.js diff.js password.js · integrity.js
js/services/    index.js (mock/http switch) · mock/{system,auth,audit,approvals,notifications,search,backup,processes,write,util}.js · http/ (empty stub for the real API)
js/data/        seed.js + seed/{masters,people,guests,bookings,extras,helpers}.js  (deterministic demo data: buildSeed(date))
js/pages/       one script per page · js/verify/ (registry.js all 278 codes, harness.js, a11y.js, built.js, scenarios/<code>.js) · js/test/*.test.js
assets/         fonts (Fraunces, Inter .woff2) icons/sprite.svg illustrations/
```

### Stage status
| Stage | Content | Status |
|---|---|---|
| 00 | Project setup, tests, verify harness, dev panel | Done |
| 01 | Aviv Luxe design system, ~40 components, app shell, command palette, design.html | Done (Lighthouse not run) |
| 02 | Data model (70 collections), validators, GST / rate / price / inventory engines, full demo data (245 bookings, 92 rooms …), integrity checker | Done |
| 03 | Login CM-01 (+CM-P01, CM-P02), Global Search CM-02, shared pop-ups CM-P03–P09, processes CM-X01–X03, roles & permissions, approvals engine, audit service, notifications, idle timeout, backup | **Done** (tracker, API contract and log tidy-up finished) |
| 04 | Reservation Setup (RSS-01 … RSS-26) | **In progress** – RSS-01 done (JS); RSS-02 done (static HTML/CSS); **next RSS-03, all static** |
| 05–09 | Rate & availability engine + dashboard / enquiries / search; New Reservation; booking lifecycle; groups / waitlist / room calendar; guests / accounts / approvals screen / reports / channel queue | not started |
| 10–12 | Simulated background events + API contract; delight & polish; final testing + coverage report + `FINAL_VERIFICATION.md` | not started |

## 5. The screen build recipe – JAVASCRIPT screens only (RSS-01, CM-01, CM-02 and the shell). For every NEW screen use `docs/STATIC_SCREENS.md` instead.
1. Read the screen's card in `BUILD_INSTRUCTIONS.md` and list every field, button, rule, message. Write a short plan under the screen's row in `BUILD_TRACKER.md`.
2. Create `<folder>/<code>-<name>.html` (file name is in `js/verify/registry.js`; `reservation/`, `setup/`, `common/`). Copy the skeleton of `coming-next.html` / `common/cm-02-search/`: `<body data-screen="CODE"><main data-code="CODE"></main><script type="module" src="/js/pages/<file>.js">`, link the shared CSS + `css/pages/<file>.css`, `<link rel="icon">`, `boot.js` first.
3. Page script: `const { main } = await bootPage();` (this wraps the page in the shell, redirects signed-out visitors, enforces `<CODE>.view`). Build the DOM with `h()` / components. Set `document.body.dataset.ready = "1"` at the end. Use `pageHeader({ title, description, code })`.
4. **Every sub-screen, pop-up and output of the card needs an element with `data-code="<CODE>"`** (pop-ups: `<dialog data-code>` opened by a `[data-opens="<CODE>"]` button via `initDeclarativeDialogs()`, or created by `openDialog({code})` after an action – then the screen's scenario must open it). Links to other screens: `<a href={screenUrl("RS-07", {id})} data-leads-to="RS-07">`; unbuilt targets automatically go to the placeholder – add `data-placeholder`.
5. **Data only through services**: add/extend a module in `js/services/mock/` (+ export in `mock/index.js`, `services/index.js`, `http/index.js` stub). **All writes use `js/services/mock/write.js`** (`createRecord / updateRecord / deleteRecord / deactivateRecord`): permission check → schema validation → store → audit entry (old → new) → event. Business rules live in `js/domain/` (pure functions + tests), never in page scripts. Money in integer paise; dates `YYYY-MM-DD`; "today" is `businessDate()`, never the computer date.
6. Permissions: `data-permission="RS-05.create"` on buttons / links (disabled with a reason, or `data-permission-mode="hide"`); `can(key)` in code; actions above a user's limit → `guardLimit({type, value, ...})` (opens CM-P04). Lists use `dataTable()` (export goes through CM-P08). Forms: `field()` + controls, inline messages in plain English, `trackUnsaved()` (CM-P05), toasts with Undo for reversible actions, `confirmAction()` (CM-P07) for destructive ones.
7. Register the screen: add its code to **`BUILT` in `js/core/screens.js`** AND to **`BUILT` (and `SCENARIOS`) in `js/verify/built.js`**; write `js/verify/scenarios/<CODE>.js` (fill → click → read through services → check dependent pages). Processes (`…-X…`): `registerProcess(code, {...})` in a mock service module, list in `PROCESSES_BUILT`.
8. Add unit tests (`js/test/*.test.js`, import them in `js/test/index.js`), add API rows to `docs/API_CONTRACT.md`, run `tests.html` and `verify.html?screen=CODE` **and** `verify.html?all=1` (regression), check light + dark, Comfortable + Compact, 1280 and 1024 px, keyboard only, console clean.
9. Record evidence in `BUILD_TRACKER.md` (set the row and its sub-items to `Done` only with evidence), update `BUILD_LOG.md`, and **update the status line at the top of this file**. Give the user a 3–5 line progress note. Stage gates: Part A5 of the brief.

## 6. Conventions that bite if you forget them
- No frameworks / CDN / npm / build step. ES modules, `// @ts-check` + JSDoc in every file. `textContent`, never `innerHTML` for data (the one exception is static developer-written SVG).
- `models.js` is **generated** from `schemas.js`; when a schema changes, regenerate (a small Node script that imports `schemas.js` and writes the `@typedef`s – see git-less history in BUILD_LOG; recreate it if missing) – a test fails when types and schemas disagree.
- Store schema version is in `js/config.js` (`SCHEMA_VERSION`, now 3); bump it when seed / shape changes and extend `store.migrate()`.
- Seed is deterministic; hand-checked numbers in tests use business date **2026-10-22**. After seed changes run the integrity check (`dev.html → Check data`, or tests) – it must report 0 problems.
- `button()` ignores clicks while its async handler is running (double-click protection): tests must `await wait(10)` between two clicks on the same button.
- In `openDialog`, an action with `value: null` really resolves `null` (use `Object.hasOwn`); actions without `value` resolve their label.
- Page tests / verification need a signed-in session: use `useTestSession()` (`js/verify/harness.js`) or `setSession({...})`; never write to the real database from tests – use `store._useKeyForTests("avivpms.testN")` + `_dropForTests()` (see `isolated()` in `stage03.test.js`).
- Weekend nights for pricing are **Friday + Saturday** (`reservationParameters.weekendDays`); calendar widgets highlight Saturday + Sunday (visual only).
- GST slab is chosen by the price actually charged per room per night (≤ ₹7,500 → 5 %, above → 18 %).

## 7. Tooling gotchas (save yourself an hour)
- In Bash heredocs **never write `'''` or tricky backslash escapes** (the shell rejects the command / Python mangles `\]`). Write helper scripts with the Write tool and run them; edit regexes with the Edit tool.
- `node --check` only checks ESM when the file is copied to `.mjs`. A Node script can import `js/data/seed.js` and `js/domain/integrity.js` directly to test the seed without a browser.
- A stale browser cache shows old code: restart the static server with no-cache headers.
- Headless Chrome run with `--virtual-time-budget` can hang when a test waits on something that needs real time; look at `data-running`.
- localStorage is ~5 MB: live DB ≈ 1.5 MB; the daily backup is gzip + base64 (small). Do not store extra full copies.

## 8. Stage 03 – what is done and what is left
**Done and verified:** sign-in (email + password → OTP / PIN → session, remember device, lock after 5 wrong passwords, forgot / reset password, caps-lock warning, "next" redirect), sessions with role permission patterns, `data-permission`, sign-in guard and access-denied view in the shell, sidebar filtered by permission, idle timeout with CM-P06 warning, audit write path (`write.js`) and `audit` service + History timeline component, approvals engine (limits chain Agent → Manager → Front Office Manager → GM, request / decide / escalate, handlers registry), role-targeted notifications and badge counts, global search (CM-02), CM-P03–P09, backup (daily, gzip), processes CM-X01–X03, dev panel (role switch, idle test, backup, escalate), `docs/DATA_MODEL.md` additions pending (see below).
**Test evidence:** `tests.html` 257 passed (headless); `verify.html?all=1`: SYS-00, CM-01 passed; CM-02 passed after the heading-level fix (re-run to confirm); real key presses in Chrome signed in as Anita Menon (wrong code → right code → redirect to `?next=`).

**Also verified in the browser (2026-10-22, signed in as GM on `/dev-tools/dev-panel/`):** CM-X01 (session service), CM-X02 (permission check: 136 allowed, 50 screens visible) and CM-X03 (backup: 7,587 records, 1,542 KB) all ran from "Run now" and wrote to the event log; "Escalate overdue approvals" moved 3 requests; integrity check reported 0 issues; console clean.

**Stage 03 tidy-up – all finished on 2026-10-22 (kept for reference):**
- [x] Mark the Stage 03 rows `Done` in `BUILD_TRACKER.md` (CM-01, CM-P01, CM-P02, CM-02, CM-P03–P09, CM-X01–X03) and write the *Stage 03 evidence* block, *Open links* (login → RS-01 placeholder, CM-02 → RS-07 / RS-18 / FD-07 placeholders, notifications → RS-20 / RS-23 / RS-06) and *Pending workflows* (Approval workflow needs RS-20 / RS-20a; New staff member needs RSS-24 / RSS-25).
- [x] Add Stage 03 service rows to `docs/API_CONTRACT.md` (auth, audit, approvals, search, backup, notifications changes) and a `BUILD_LOG.md` entry.
- [x] Re-run `tests.html` (headless **and** in the fronted browser pane) and `verify.html?all=1`; delete `_shot.html` if it still exists.
- [x] Update the dev panel subtitle text ("Admin only (enforced once sign-in is built…)") – it is now enforced.

## 9. Next: Stage 04 – Reservation Setup (RSS) – built as STATIC HTML/CSS from RSS-02 on
**Static pages built:** RSS-02 … RSS-26 (`setup/rss-NN-*.html`, sources `docs/static-src/rss-NN.body.html`). The shell on static pages is plain HTML (sidebar `<details>`, no scripts); static look/behaviour classes live in `css/static.css`. Static pages have no sign-in guard, no live data and no theme / density switch – by design.
**Status (2026-10-22): every screen in the tracker is built.** Stage 04 (RSS) and Stages 05–09 (RS) are static pages in `setup/` and `reservation/` (sources in `docs/static-src/`). Stage 10 outputs RS-O10 / RS-O11 are tabs on the RS-11 page. Tracker has 0 `Not started` rows: 234 `Done (static)` / JS `Done`, the rest `Deferred – needs backend`.
**2026-10-22 review pass done:** premium restyle, data-driven pages from the seed, per-record views, flow links – see `docs/STATIC_SCREENS.md` §4b. Regenerate everything with `sh docs/tools/generators/run-all.sh` (needs Node + Python; edits to generated bodies are overwritten).
**What is left:** (1) a visual review with the user (the static pages were checked in the narrow browser pane and by a link / `data-code` script, not at 1280 px in every case); (2) light, 1024 px and keyboard checks of a sample; (3) `docs/FINAL_VERIFICATION.md` (what is done, what is static, what the backend must supply – reuse the *Deferred* rows and the process tables of BUILD_INSTRUCTIONS Part E); (4) the user may ask for any screen to be made richer (still HTML + CSS only). Static pages: no sign-in, no live data, light theme only; RS pages link to `/common/coming-next/?code=FD-…` for Front Desk screens as the brief requires. Processes (`RSS-X01…X08`, `RS-X…`) have no page: mark them `Deferred – needs backend` in the tracker (the pure rules already in `js/domain/` for RSS-X01 stay).
The text below is the original JavaScript plan for Stage 04 – read it for the *content* of each screen (order, data, data flow), but build with the static recipe.

(Original JS notes:)
**RSS-01 is built** (`setup/rss-01-setup-home-checklist/`, `js/pages/rss-01-setup-home.js`, rules in `js/domain/setup-checks.js`, service `js/services/mock/setup.js`). Its pattern is the template for the rest: a pure rule module in `js/domain/`, a mock service function, a page, a scenario, tests, tracker + API contract rows. **When you build a setup screen, add its collection's friendly name to `SETUP_ENTITIES` in `setup.js` if missing (already lists every setup collection) and make sure RSS-01's card for it still reads correctly.** Remaining RSS-01 checks not yet done: light-theme screenshot, Compact density, 1024 px, keyboard-only walk-through.
**Gotcha:** mock services must NOT import `js/core/context.js` (it imports `services/index.js` → circular top-level await → page hangs on "Running…"). Read the business date with `store.getMeta("businessDate")`.

Read `BUILD_INSTRUCTIONS.md` Stage 04 (lines ≈ 420–911). Order: RSS-01 Setup Home (checklist) → RSS-02 Hotel Details → RSS-03 Room Types (+RSS-03a) → RSS-04 Rooms (+04a, P01–P03) → RSS-05 Meal Plans → RSS-06 Taxes (+06a, P25) → RSS-07 Rate Plans (+07a–e, P05) → RSS-08 Rate Calendar (the star screen: `calendarGrid`, bulk update P06, copy P07, preview P08) → RSS-09 … RSS-26, shared RSS-P26 Deactivate Confirm, processes RSS-X01–X08. The data, schemas and engines (`rates.js` = RSS-X01 logic) already exist; setup screens read / write the setup collections through a new `setup` service using `write.js`. Every setup change is audited and (for rates / restrictions / inventory) logs a simulated channel push to `channelSyncLogs`. Deactivate instead of delete once an item is used. Unbuilt targets show the "Coming next" placeholder – list them under *Open links*.

## 9b. Static-page tooling notes (2026-10-26)
- Rebuild everything with **`sh docs/tools/rebuild-static.sh`** (it prints `!!! a generator failed` if any generator breaks – a silent failure leaves stale pages). Hand-edited: `docs/static-src/rss-02.body.html` only. `css/pages/*.css` written by `g9.py` are created once and then kept (edit the CSS file directly).
- Field blocks added later live in `docs/tools/generators/rs05_parts.py`, `rs05_extra.py` (New Reservation), `setup_extra.py` (setup forms; wrappers attached in g6a / g6b / g6c) and `postfix.py` (singular / plural wording).
- Bash gotcha: in a Bash heredoc, a Python string written as `"\n"` can arrive as a real newline and break a generator; edit generator files with the Edit tool.
- Full change list and the hotelier-problem research: `docs/HOTELIER_PROBLEMS_AND_CHANGES.md`.

- RS-09 is generated by `g3c.py` + `rs09.css` (not `g3.py`); check it with `python docs/tools/verify-rs09.py`.

## 10. Working agreements with the user
- The user wants the build **one screen at a time, fully verified, evidence recorded** – never mark `Done` without checking in the browser / harness. Honesty rules: Part A6 of the brief.
- Ask before anything outward-facing; this is a local project, so mostly just build. Keep progress notes short and plain (the user is not a developer by trade).
- Use the task-list tool for multi-step work and call the wrap-up tool at the end of each turn (the desktop app expects it).
- When a requirement is unclear or documents disagree: pick the option closest to the documents, record it under *Decisions* in the tracker, and tell the user in the next progress note.

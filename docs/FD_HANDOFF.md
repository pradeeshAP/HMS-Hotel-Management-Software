# FD HANDOFF – continue the Front Desk build (new Claude session or account: read this first)

> **2026-10-28 – project restructured (read `CODE_AUDIT.md`).** Every screen now has its own folder (`reservation/rs-05-new-reservation/index.html` + `rs-05-new-reservation.css`), shared styles are only in `css/aviv/`, and the pages are edited by hand. The Python generators, the Node stamper, `static-src/` and the screenshot folder were retired to `../live screens_ARCHIVE/`. Anywhere below that mentions `docs/tools/…`, `rebuild-*.sh`, `stamp-static-pages.mjs`, `css/pages/…`, `css/aviv/screens/…` or flat file names such as `reservation/rs-05-new-reservation.html` describes the **old** workflow – use the folder layout in `README.md` instead.

You are continuing the **Front Desk Setup (FDS), Front Desk (FD) and common (CM-03…06) screens** of the Aviv PMS (The Aviv Kochi) – **HTML + CSS only, no JavaScript**. The Reservation and Reservation Setup screens already exist (see `docs/HANDOFF.md`). Nothing may be skipped: the tracker lists every screen, sub-screen, pop-up, output and process.

> **Status line (auto-updated by `python docs/tools/fd/tracker.py sync` after every screen):**
> <!--STATUS-->2026-10-27 · 346 of 346 tracker rows Done · 71 of 71 main screens Done · NEXT: all main screens done – Parts G / H / I (flows, design audit, deliverables)<!--/STATUS-->

> **⚠ ACTIVE WORK – visual rework (2026-10-27 onwards): read `docs/REWORK.md` first.** It holds the audit of all screens, the premium "command card" pattern, the list of broken screens (Room Board, Lockers, Loyalty Desk …) and what is done / next.

## 1. Read in this order
1. This file → `CLAUDE.md` (project rules, "Front Desk build" section) → `docs/DESIGN_RULES_FROM_FEEDBACK.md` (the user's corrections – they override the brief) → `docs/FD_BUILD_TRACKER.md` (single source of truth: continue from the first row that is not `Done`; also *Open links*, *Pending workflows*, *Decisions*, *Design issues*).
2. The brief: `docs/FD_BUILD_INSTRUCTIONS.md` (Part A how to work, B HTML+CSS techniques, C navigation fix, D FDS cards, E FD cards, F common, G flows, H design audit, I deliverables, J tracker list). **Re-read a screen's card before building it.**
3. The specification text: `docs/spec-text/fd_functional_spec.txt`. Print one screen's section with `python docs/tools/fd/spec.py FD-08` (or `--find "text"`). GM documents: `docs/spec-text/fd_gm_approval.txt`, `fds_gm_approval.txt` (the hotel's rules and limits – times, slabs, float ₹5,000, refund limits, numbering). The originals are the PDFs in `docs/`.
4. `docs/DESIGN_SYSTEM_REFERENCE.md` (tokens, classes, markup patterns) and `docs/FD_DEMO_DATA.md` (the one demo story – every screen must use these exact records).

## 2. How to run, build and verify
- The site is served at **http://localhost:5500** (user's VS Code Live Server). If nothing answers, start a no-cache static server on 5500 for this folder (Python `http.server` subclass sending `Cache-Control: no-store`).
- **Rebuild all FD pages:** `sh docs/tools/fd/rebuild-fd.sh` (runs the generators listed in `docs/tools/fd/generators.txt`, rewrites `js/core/screens-fd.js`, stamps every page, formats CSS). One generator only: `sh docs/tools/fd/rebuild-fd.sh g_fds01`. **Edit the generators (`docs/tools/fd/g_*.py`, `fd_lib.py`, `fd_data.py`, `fds_data.py`), never the generated `front-desk*/…html`.** Add every new generator to `generators.txt`.
- **Static checks:** `python docs/tools/fd/check.py` (links + fragments, no script / on* / javascript:, data-code of every Done tracker row, identical sidebar, title / h1 / labels / alt, list of open links); `--all` includes the Reservation pages. Output: `docs/checks/last-check.md`.
- **Screenshots (headless Chrome):** `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu --hide-scrollbars --window-size=1440,900 --virtual-time-budget=4000 --screenshot="D:\…\shots\name.png" "http://localhost:5500/front-desk/fd-01-front-desk-home.html#hash"` – then Read the PNG. Also 1280 and 1024 wide for a sample / at stage gates. `shots/` is a scratch folder, not part of the app.
- **Browser pane:** `mcp__Claude_Browser__navigate` + `read_console_messages` (must be empty) + clicking real links / submitting forms. The pane is narrow (≈ 800 px): the sidebar collapses there.
- **Tracker helper:** `python docs/tools/fd/tracker.py set FDS-02 Done "evidence" --children` · `python docs/tools/fd/tracker.py summary`.
- Tooling gotchas: in Bash heredocs avoid `'''` and `\n` inside Python strings (edit generator files with the Edit tool); Python scripts need `sys.stdout.reconfigure(encoding="utf-8")` on Windows; `sh` = Git Bash (`C:\Program Files\Git\bin\sh.exe`).

## 3. How the pages are produced (architecture)
```
docs/tools/fd/registry.py   cards from FD_BUILD_INSTRUCTIONS.md + the page plan (own-file pages: tab pages, wizard steps, print outputs) → js/core/screens-fd.js (FD_SCREENS, FD_BUILT), docs/tools/fd/pages.json, cards.json
docs/tools/fd/fd_lib.py     helpers: wr(code,html) P(code) L() ic() pl() toast() ltabs() lsteps() ff() sheet() confirm() tbl() setup_list() …
docs/tools/fd/fds_data.py   Front Desk Setup facts (FDS-01 cards, counts, warnings) – setup screens must match it
docs/tools/fd/g_*.py        one generator per screen group → docs/static-src/<code>.body.html  (lower-case code, e.g. fds-01.body.html, fd-03-2.body.html)
docs/tools/stamp-static-pages.mjs   wraps each body in the shell (sidebar from js/core/nav.js, top bar with popovers, breadcrumb, help box) → front-desk-setup/, front-desk/, common/
css/aviv/*.css              AVIV ONE design system (2026-10-27) – the ONLY CSS of every static page in docs/tools/aviv-pages.txt; put visual changes here
css/fd.css                  (legacy) shared FD components (toast, linked tabs, wizard steps, KPI, forms, paper/print); css/pages/<file>.css only when a page needs its own rules
js/core/nav.js              THE sidebar (entry screens only) + PARENT map + NEW_MENU – used by the stamper and by js/core/shell.js (the 3 JavaScript pages)
```
- A link to a page that is not built yet is written by `P()` as `/common/coming-next/?code=FD-08&frag=…`; **the stamper re-points it to the real page automatically once that page's body exists** (so earlier pages never need editing). `check.py` lists what is still open.
- Pop-ups / sheets = `:target` modals (`sheet()`), closed with `href="#main"`; success toasts = `toast("done", …)` shown when the page is opened as `page.html#done`; filters = GET forms; per-record variants (`<span class="va" id="FK10006">` + `:target`, see `lib.variants`) for pages that show one record out of many.
- Old pages (RS-xx, RSS-xx) are generated by `docs/tools/generators/` (do not edit the HTML; their bodies are re-stamped with the new sidebar by `node docs/tools/stamp-static-pages.mjs`).

## 4. The loop for each screen (brief A3 + A5)
1. `python docs/tools/fd/spec.py <CODE>` + the card in the brief → list every field / displayed item / option / rule. 2. Write / extend the generator (data from `fd_data.py` / `fds_data.py`; keep numbers identical across screens). 3. `sh docs/tools/fd/rebuild-fd.sh`. 4. Screenshot (Read it), click the links and forms in the browser pane, console clean, `check.py` clean. 5. Re-run `check.py` (regression), set tracker rows to `Done` with evidence (`tracker.py set … --children`), add *Open links* / *Decisions*, update the status line above and `docs/FD_BUILD_TRACKER.md` "Last updated". 6. Tell the user in 3–5 plain lines. Then the next screen.

## 5. Decisions already taken (details in the tracker)
- Sidebar = entry screens only (brief C1) via `js/core/nav.js`; the active group is listed first; popover menus for + New, notifications, property, user.
- Hotel naming: the GM PDFs say "The Fern Kochi, Series by Marriott" – the project keeps **The Aviv Kochi** (Aviv Club instead of Bonvoy); invoice numbers use the PDF format `FKC-INV-2026-27-000001`.
- Late check-out slab 16:00–18:00 (75 %) is an assumption ("to confirm with the hotel"); the PDF only gives "till 4 pm half day, after 6 pm full night".
- Demo story: business date Thu 22 Oct 2026; Front Desk data is derived from the same seed as the Reservation screens (18 arrivals, 48 in-house, 8 departures).

## 6. Walkthrough, flows and checks
- `docs/WALKTHROUGH.md` – every screen with story, screen flow, workflow, action flow, data flow (generated: `python docs/tools/fd/walkthrough.py`; stories are in `docs/tools/fd/walkthrough_data.py`). `docs/FLOW_INDEX.md`, `docs/NAVIGATION_MAP.md`, `docs/SCREEN_COVERAGE.md`, `site-map.html`; journeys: `node docs/tools/fd/journeys.mjs`.

## 7. Status of the whole build
See `python docs/tools/fd/tracker.py summary` (346 rows) and the *Open links* section of the tracker.

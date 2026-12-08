# HKS / HK HANDOFF – continue the Housekeeping build (new Claude session or account: read this first)

The user (not a developer by trade) asked on 2026-10-28 for the **Housekeeping Setup (HKS)** and then the **Housekeeping module (HK)** to be built **screen by screen, without asking after every screen**, and for the `.md` files to be kept up to date after every screen so another Claude account can carry on from exactly where this one stopped. **Nothing may be skipped.**

> **Status line (update after every screen):**
> <!--STATUS-->2026-10-29 · 01 HKS, 02 HK, 04 LAS finished (03 HM skipped by the user) · NEXT: prompt 05 LA Laundry Module – start at section 6 of this file<!--/STATUS-->

## 1. Read in this order
1. This file → `CLAUDE.md` (project rules; HTML + CSS only, no JavaScript for new screens) → `docs/DESIGN_RULES_FROM_FEEDBACK.md` (the user's design corrections – they override the brief).
2. `docs/HKS_BUILD_TRACKER.md` – **single source of truth**: one row per code; continue from the first row that is not `Done`. Also *Open links*, *Pending workflows*, *Decisions*, *Design issues*.
3. `docs/HKS_BUILD_INSTRUCTIONS.md` – the brief (Parts A–J, every screen card). **Re-read a screen's card before building it.** Specification text: `docs/spec-text/hks_functional_spec.txt` (also `hks_inventory.txt`, `hks_gm_approval.txt`); the HK module: `hk_*.txt` and `docs/HK_BUILD_INSTRUCTIONS.md` (no HK tracker yet – create `docs/HK_BUILD_TRACKER.md` from its Part J when HKS is finished).
4. `docs/HKS_DEMO_DATA.md` – the one demo story (names, counts, numbers). **Every screen must use these exact records**; extend the file when a screen needs more.

## 2. How the pages are made (important – read before building)

> **Changed 2026-10-28 (code audit):** the builder scripts below are retired and archived in `../live screens_ARCHIVE/hk-builders/`. Pages are edited by hand; shared styles are in `css/aviv/housekeeping.css`; run `python tools/check-links.py` and `python tools/check-housekeeping.py`. The rest of this section is history.
* One folder per screen: `housekeeping-setup/hks-NN-name/index.html` + `hks-NN-name.css` (+ `<tab>.html` for linked tabs). Pages are plain HTML + CSS, no `<script>`.
* The shared shell (sidebar, top bar, breadcrumb, closing tags) is copied from the FDS-01 page by **`tools/hks/hks_lib.py`**. Each finished screen has its builder script in **`tools/hks/builders/build_hksNN.py`** – open the one of the most similar screen (list + pop-ups: `build_hks03.py`; tabs: `build_hks04.py`; form with approval: `build_hks02.py`; matrix: `build_hks05.py`; list + calculations: `build_hks06.py`) and copy it as the starting point. Running a builder **overwrites** its page – never run it over a page that was edited by hand.
* Form / page helpers for new builders are in `tools/hks/forms.py` (`from forms import *`: `f_number`, `f_toggle`, `f_select`, `f_radio`, `f_multi`, `f_text`, `f_time`, `section`, `page_header`, `help_box`, `form_foot`, `hfilter`, `toast`, `COMMON_CSS`). Helpers in `hks_lib.py`: `shell()`, `write_page()`, `href(code)` (real page if built, else the static placeholder), `ext(code)` (other module's screen → placeholder), `ic(name)` (icon), `pager(total, uid)` (rows-per-page pager). Unbuilt targets link to `/housekeeping-setup/coming-next/#CODE` (static page; add other-module codes to `EXTERNAL` in `hks_lib.py` and re-run `builders/build_next.py`).
* After building a screen run **`python tools/hks/relink.py`** – it re-points links in earlier pages from the placeholder to the new real page. Then `python tools/check-links.py` (must say `0 broken`; it scans `housekeeping-setup/` too).
* Patterns to reuse (all CSS-only): `:target` pop-ups (`modal`, `modal--lg`, `modal--full`, `modal--sm`), saved-row highlight + toast (`tr#saved-x:target` + `body:has(#saved-x:target) #t-x`), pending-approval banner (`body:has(#pending:target)`), conditional fields with `:has()`, linked tabs (`ltabs`), header search + filter (`hctl`/`hfilter`), pager (`pg`), live counter with CSS counters (HKS-03 room picker).
* Sidebar: HKS pages all highlight "Housekeeping Setup" (Setup group). When the HK module starts, add a **Housekeeping group** to the sidebar of every page (same approach as the HKS item: insert after an existing item in all `*.html` + `js/core/nav.js`) – see the HK brief Part C1.

## 3. How to run and verify
* Server: `preview_start aviv-static` (`.claude/launch.json`, port 5500) or any static server on 5500. Page: `http://localhost:5500/housekeeping-setup/<folder>/`.
* Screenshots: headless Chrome `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu --hide-scrollbars --window-size=1440,900 --virtual-time-budget=4000 --screenshot=<abs path> "<url>#state"` then Read the PNG (a tall page needs a taller window; `#target` anchors make headless shift the picture – a screenshot artefact only). Add `?v=N` to avoid cache.
* Browser pane (`mcp__Claude_Browser__*`): `javascript_tool` to check `form.checkValidity()`, conditional fields, duplicate ids, `document.scripts.length` (must be 0), one `<h1>`, every input labelled. Style changes made by script need a second query to read back.
* Gate per screen (brief A5): completeness vs the spec (every field, column, button, rule), every link target opens, forms blocked when invalid and landing on the right after-state (toast + highlighted row), data equals `HKS_DEMO_DATA.md`, screenshots read, console clean, `check-links` clean.

## 4. The loop for each screen (do this without asking the user)
1. Read the card in `HKS_BUILD_INSTRUCTIONS.md` + the section in `spec-text/hks_functional_spec.txt`.
2. Write `tools/hks/builders/build_hksNN.py` (copy a similar one), run it, `relink.py`, `check-links.py`.
3. Screenshot (Read it), test forms / conditionals in the browser pane, fix.
4. Update: **tracker rows** (`Done` + evidence, *Open links*, *Decisions*), **`HKS_DEMO_DATA.md`** (new facts), the **status line above**, and `memory` if something non-obvious was learned. Save the builder in `tools/hks/builders/`.
5. Give the user 3–5 plain lines, then go straight on to the next screen.
* If usage is about to run out: finish or note the half-done screen in the tracker (status `Building`, say what is missing), update the status line above, and stop. The next session continues from the first row that is not `Done`.

## 5. Decisions already taken (details in the tracker)
* Hotel naming: PDFs say "The Fern Kochi" (WGR / FCR / FCS / FPS); the project keeps **The Aviv Kochi** (GDR 48, PDR 40, DLS 3, PRS 1), Aviv Club.
* Demo story: Executive Housekeeper **Sunita Rao**; approver Rooms Division Manager **Meera Pillai**; business date **Thu 22 Oct 2026**; 7 cross-floor sections S1–S7 (89 of 92 rooms, suites 515/516/517 unassigned); 26 HK staff; HKS-01 = 7 Complete / 4 Warning / 1 Missing.
* Static equivalents: credits / totals are pre-computed and marked "calculated"; actions that need approval show a "Pending approval" banner + toast; other modules' screens (HR-02, DA-03 → RS-20, HK-16, Super Admin users) open the static placeholder or the existing approvals screen.
* Forms are `:target` sheets/pop-ups; Save lands on `page#saved-x` / `#added` with a toast and the changed row highlighted; Cancel = `#main`.

## 6. HK module (Housekeeping, 23 main screens) – how to continue
* Tracker `docs/HK_BUILD_TRACKER.md` (80 rows), brief `docs/HK_BUILD_INSTRUCTIONS.md`, demo data `docs/HK_DEMO_DATA.md`, spec text `docs/spec-text/hk_*.txt` (`hk_functional_spec.txt`, `hk_inventory.txt`, `hk_gm_approval.txt`).
* Helpers in `tools/hks/hks_lib.py`: `hk_shell(code, title, body, css, crumbs, nav)`, `hk_write(code, html, css)`, `HK_FOLDERS`, `HK_TITLES`, `hk_href(code)`. Builders go in `tools/hks/builders/build_hkNN.py` (`from hks_lib import *`, `from forms import *`; form helpers are the same as for HKS).
* Every HK screen already exists as a stub (`builders/build_hk_stubs.py`, marker `hk-coming-stub`); building a screen overwrites its stub. After building run `python tools/check-links.py` and `python tools/hks/checks.py` (its tracker parsing covers HKS rows; extend it to HK rows when HK is further along).
* Room data: `tools/hks/hk_rooms.json` (92 rooms, from FD-06). Use it for the board, dashboard, lists and counts.
* Sidebar: the Housekeeping group is already on every page. `hk_shell` opens it and highlights the item given in `nav=`; screens that are not in the sidebar highlight their parent (HK-03 → HK-02, HK-05 / 06 / 07 → HK-04, HK-09 → HK-08, HK-13 / 14 / 23 → HK-12, HK-20 → HK-21, HK-22 → HK-19).
* Build order = the tracker order (HK-01 first). Use the same loop as section 4 and keep the status line at the top current.

# Code audit and restructuring – 2026-10-28

Scope: the whole project folder (HTML, CSS, JavaScript, tooling, docs). Goal: code that reads like it was written by a
professional developer, a clear folder per screen (HTML + CSS), and nothing in the way of the next person who opens it.

**Rule followed throughout: no screen may look or behave differently afterwards.** Every change below was checked against
that rule (evidence in section 4).

---

## 1. What the project is (measured)

| | |
|---|---|
| Screens | 199 pages in 153 screen folders (main screens, tabs / steps, printable outputs) + the entry `index.html` |
| Stylesheets | 7 shared design-system files in `css/aviv/` (≈ 320 KB: `aviv`, one per module, `legacy`, `print`) + one stylesheet per screen |
| JavaScript | 108 files, 17.3 k lines – used by 10 pages only (login, search, setup home, placeholder, dev tools); every other screen is HTML + CSS |
| Tests | 272 in-browser tests (`/dev-tools/tests/`) + a screen verification harness (`/dev-tools/verify/?all=1`) |
| Git | **none** – the folder is not a repository |

## 2. Findings and what was done

Status: **Fixed** = done in this pass · **Open** = deliberately not changed, reason given.

### Structure

| # | Finding | Status |
|---|---|---|
| S1 | Pages sat flat in module folders (`reservation/rs-05-new-reservation.html`) while their CSS lived in two unrelated folders (`css/pages/` 101 files, `css/aviv/screens/` 30 files), split over two files per screen with no rule about which to edit. | **Fixed** – one folder per screen: `index.html` + `<screen>.css` (+ `<tab>.html` / `<tab>.css` for tabs and steps). The two stray stylesheet folders no longer exist. Merged in the original cascade order, so every page receives exactly the CSS it had. |
| S2 | Nine HTML pages in the project root mixed product screens (login) with developer tools. | **Fixed** – login → `common/cm-01-login/`, placeholder → `common/coming-next/`, developer pages → `dev-tools/`. Only `index.html` stays in the root. |
| S3 | 460 MB of scratch in the project: `shots/` (6,158 files incl. Chrome profile caches), two stray `shots$1.png` / `shots$n.png`. | **Fixed** – moved to `../live screens_ARCHIVE/`. |
| S4 | The pages were **machine output**: 135 Python generators + a Node "stamper" in `docs/tools/` and 37 MB of body fragments in `docs/static-src/` (a second copy of every page's content). Editing a page by hand risked being overwritten by the next rebuild. | **Fixed** – pipeline retired and moved to `../live screens_ARCHIVE/legacy-pipeline/`. The HTML in the screen folders is now the single source of truth. `CLAUDE.md`, `README.md` and the hand-over docs say so. |
| S5 | Unused `partials/` folder, `regen.sh`, `alignment.md` in the root. | **Fixed** – archived / moved to `docs/ALIGNMENT.md`. |
| S6 | Page scripts for the JavaScript screens were in `js/pages/`, away from their page. | **Fixed** – each script now sits in its screen folder (`cm-02-search.js`, `rss-01-setup-home-checklist.js` …); imports became absolute (`/js/core/…`). `js/pages/index.js` stays (root `index.html`). |
| S7 | Orphan stylesheet `fd-o15-transport-tour-booking-slip.css`: its name did not match the page (`…-slip`), so it was never linked and its record-switching rules (`#TB-…:target`) never applied. | **Fixed** – linked from the screen's own stylesheet. Default view is unchanged (pixel-identical); the record variants can now switch. |
| S8 | Test files named after build stages (`stage01.test.js` …). | **Fixed** – `ui-logic`, `data-model`, `common-services`, `setup-checks`. |

### HTML

| # | Finding | Status |
|---|---|---|
| H1 | 12,388 lines longer than 400 characters; the longest were 184,100 and 94,934 characters (a whole page body on one line). | **Fixed** – long lines are broken where the browser measured the boxes as block-level, so the break cannot change rendering. Now 459 lines > 400 characters, longest 836. The rest are inline text runs that cannot be broken without changing spacing. Cost: +16 MB of indentation across the project. |
| H2 | No comments at all in 189 pages. | **Fixed** – five landmark comments per page (sidebar, top bar, page header, screen content, help box). |
| H3 | Mixed line endings (125 CSS, 19 Markdown, 10 HTML, 9 JS files used CRLF; the rest LF). | **Fixed** – everything is LF; `.editorconfig` added. |
| H4 | Inconsistent indentation in ~15 hand-written pages (`<head>` at column 0, others at 2). | Open – cosmetic, would touch every line of those pages. |
| H5 | Duplicate `id` values in 7 pages (e.g. `FD-08-1` repeated 51× in the guest folio, `ar-adv` 17× in RS-05, `w1` 42× in check-out settlement). Duplicate ids are invalid HTML and make `:target` anchors ambiguous. | **Open** – the ids drive CSS-only pop-ups and tabs; renaming needs a per-screen change and a visual check each. |
| H6 | 18 pages above 1 MB (guest folio 8.8 MB, room assignment 8.0 MB, new reservation 5.9 MB). Cause: markup repeated per field – the CSS-only date picker is copied into every date input (the month list alone 442× in RS-05), 106 k `<input>` and 16 k `<select>` elements in total. | **Open – largest remaining win.** A native `<input type="date">`, or one shared calendar, would cut most of the weight. It is a design decision (the current picker was asked for), so not changed. |
| H7 | Sidebar and top bar (≈ 25 KB) are copied into 189 pages. Plain HTML has no includes, so the copy is inherent; changing the navigation means editing every page. | **Open** – needs a small sync script (the retired stamper did this) or a decision to allow an include mechanism. |
| H8 | 8,949 `href="#"` links. | Not a defect – the CSS-only pop-up pattern closes with `<a href="#">` (documented in `docs/STATIC_SCREENS.md`). |
| H9 | 6,171 inline `style="…"` attributes. | Open – not reviewed one by one. |

### CSS

| # | Finding | Status |
|---|---|---|
| C1 | 64 stylesheets were empty or a single line; 47 main screens had no stylesheet at all, so there was nowhere obvious to put screen-specific rules. | **Fixed** – every main screen now has `<screen>.css` (47 contain one comment line: "no screen-specific rules, uses the shared styles"). |
| C2 | Comments that belonged in a chat log, not in code: "(user 2026-10-27 – rows felt squeezed)", "stamper adds …", "the generator does not write this file". | **Fixed** – ~40 comments reworded to say what the rule is for. |
| C3 | Very large files: `aviv.css` 147 KB, `fd.css` 129 KB, `rs-09-room-assignment.css` ≈ 13 k lines (a rule per room). | Open – split `aviv.css` / `fd.css` by component when next touched; RS-09's per-room rules should become attribute-driven. |
| C4 | 32 `!important`. | Open – low; none audited. |

### JavaScript

| # | Finding | Status |
|---|---|---|
| J1 | Healthy: 0 `console.log`, 0 TODO / FIXME, 4 `innerHTML` (all static SVG), `// @ts-check` on 107 of 108 files (the classic `boot.js` is exempt on purpose), no unreachable modules (the 4 scenario files are loaded dynamically by the harness). | No change needed. |
| J2 | 15 of the 272 tests failed. Five colour-contrast tests fetched `/css/tokens.css` (gone since the move to `css/aviv/`); ten page checks reported real contrast problems (notification badge white on gold 3.14 : 1; `<code>` and table-sort text 4.44 : 1; tab counters 4.06 : 1). The search page also still marked every Front Desk result as a placeholder. | **Fixed (2026-10-28, second pass)** – the token tests now read `css/aviv/aviv.css` (single light theme, 4 tests replace the old 5); badge uses `--br-700` (6.1 : 1); `code` / sort buttons use `--ink-2`; tab counters are a light pill; `--st-tentative` darkened `#a06f14` → `#946510` (4.39 → 5.0 : 1; a barely visible change to the amber "Tentative" colour); CM-02 uses `isBuilt()` instead of a hard-coded `FD-` check, and its verification scenario was updated to match. |
| J3 | 1.1 MB of JavaScript (mock database, services, seed data, schemas, harness) exists for 10 pages; 189 screens do not use it. | Open – decide whether the mock-service layer stays as the future API contract's reference or is retired. |

### Docs and process

| # | Finding | Status |
|---|---|---|
| D1 | `docs/` held 324 files / 60 MB, including the generator source, 189 body fragments and logs. | **Fixed** – now 38 files / 20 MB. |
| D2 | Hand-over docs (`HANDOFF`, `FD_HANDOFF`, `STATIC_SCREENS`, `REWORK`, `ALIGNMENT`) still describe the generator workflow. | **Fixed (banner)** – each starts with a notice that the workflow is retired and points to `README.md`. Their bodies were not rewritten; every file path they contain was updated to the new layout. |
| D3 | No version control. A restructuring this size had no undo. | **Open – recommended:** `git init` now, so the next change has one. |

## 3. New layout

See `README.md` for the tree. In short:

```
reservation/rs-05-new-reservation/
├─ index.html
└─ rs-05-new-reservation.css

front-desk/fd-03-check-in/
├─ index.html                  step 1
├─ fd-03-check-in.css
├─ step-2-id-documents.html    + step-2-id-documents.css
└─ …                           steps 3–7
```

* Screen URL = folder URL (`/front-desk/fd-03-check-in/`); tabs and steps are files inside it.
* All 135,000+ links, stylesheet and script references (`href`, `src`, `action`) were rewritten; the registry
  (`js/core/screens*.js`), the tests and the harness use the new URLs.
* Tab / step file names drop the parent's name: `fd-03-check-in-step-2-id-documents.html` → `fd-03-check-in/step-2-id-documents.html`.

### Adding a screen now

1. Copy the folder of a similar screen, rename it `<code>-<title>`, edit `index.html` and the `.css`.
2. Add an entry to `js/core/screens.js` (or `screens-fd.js`) so the palette and breadcrumbs know it.
3. Add its link to the sidebar block of the pages that should show it.
4. Run `python tools/check-links.py`.

## 4. Evidence that nothing changed visually or functionally

| Check | Result |
|---|---|
| Every `href` / `src` / `action` in all pages resolves to a file (`tools/check-links.py`) | 101,383 references, **0 broken** (the old layout: same method, 3 false positives from `data-action`, none real) |
| CSS per page, before vs after the move | identical for all 199 pages except the 47 one-line stub files and the deliberately linked orphan (S7) |
| Layout of every element on every page, measured in headless Chrome (computed `display` + box of each of up to 105,000 elements per page), before vs after line-breaking, comments and clean-up | **194 / 199 identical**; the 5 others are the JavaScript pages whose DOM depends on a login redirect timing – they were never reformatted |
| Pixel comparison, old vs new, RS-06 and FD-O15 at 1280 px | identical |
| In-browser test suite | after the restructure: 272 tests, 257 pass, the same 15 failures as before. After the J2 fixes: **271 tests, 271 pass** |
| Screen verification harness | after the restructure: 1 pass / 3 fail, same as before. After the J2 fixes: **4 pass / 0 fail** |

## 5. Where everything is

| What | Where |
|---|---|
| Pre-restructure copy of the whole project (without `shots/`) | `D:\PMS (OR) HMS\live screens_BACKUP_2026-10-28\` |
| Retired generators, `static-src/`, screenshots, stray files | `D:\PMS (OR) HMS\live screens_ARCHIVE\` |

Both can be deleted once you are satisfied; nothing in the project refers to them.

## 6. Suggested next steps (in value order)

1. `git init` and commit this state.
2. Decide on the date picker (H6) – the single biggest cut in page weight.
3. Give the sidebar a sync script, or accept per-page edits (H7).
4. Fix duplicate ids (H5) screen by screen.
5. Split `aviv.css` and `fd.css` by component (C3).

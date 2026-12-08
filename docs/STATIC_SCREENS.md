# STATIC SCREENS – HTML + CSS only (no JavaScript)

> **2026-10-28 – project restructured (read `CODE_AUDIT.md`).** Every screen now has its own folder (`reservation/rs-05-new-reservation/index.html` + `rs-05-new-reservation.css`), shared styles are only in `css/aviv/`, and the pages are edited by hand. The Python generators, the Node stamper, `static-src/` and the screenshot folder were retired to `../live screens_ARCHIVE/`. Anywhere below that mentions `docs/tools/…`, `rebuild-*.sh`, `stamp-static-pages.mjs`, `css/pages/…`, `css/aviv/screens/…` or flat file names such as `reservation/rs-05-new-reservation.html` describes the **old** workflow – use the folder layout in `README.md` instead.

> **Decision by the user, 2026-10-22:** everything already built stays exactly as it is (it uses JavaScript). **Every screen that is not built yet is built with HTML and CSS only – no JavaScript, no mock service, no localStorage.** This overrides the "plain JS / mock service layer / verify harness" steps of the screen recipe in `HANDOFF.md §5` and `CLAUDE.md` for all remaining screens. It does not change the look, the screen codes, the file names, or the rule "build every sub-screen, pop-up and output".

## 1. What "static screen" means
- A static screen shows the **layout, fields, sample data (Aviv Kochi numbers), states and messages** of the screen card, exactly as it will look when connected. Nothing is saved; buttons that would save/delete simply stay on the page (or jump to the next screen).
- **No `<script>` tag at all** on a static page. No `boot.js`, no `shell.js`, no module. No `js/pages/<code>.js`, no `js/verify/scenarios/<code>.js`, no `js/test/` tests, no service function and no `docs/API_CONTRACT.md` row (the screen has no data calls). The static page only needs to be rendered and checked by eye.
- Sample data is written straight into the HTML, using the real Aviv Kochi values from `CLAUDE.md` (room types and counts, ₹ with Indian grouping, GST slabs, policies, business date **Thu 22 Oct 2026**). Money is shown as ₹1,23,456.
- The existing JavaScript screens (CM-01, CM-02, RSS-01, the shell on those pages, `design.html`, `dev.html`, `tests.html`, `verify.html`) are **not touched and not rewritten**. Their tests and the harness keep passing. Static screens are **not** added to `js/verify/built.js` and have no scenario.
- When a backend team connects the real API they will replace the sample rows and wire the forms; keeping the codes, file names, `data-code` markers and field names (`name="…"`) in place makes that possible.

## 2. Native replacements for what JavaScript used to do
| Need | Do this (HTML/CSS only) |
|---|---|
| Sidebar, top bar, breadcrumb, help | Stamped around every page by `docs/tools/stamp-static-pages.mjs` (see §3). Sidebar groups are `<details>`. Help = `<details class="helpbox">` listing screen code, purpose, opened-from, leads-to. |
| Tabs (RSS-15, RSS-18, RSS-23 …) | Radio-input tabs: `.stabs` (see `css/static.css`; up to 10 tabs). Each tab / sub-screen section gets `data-code="RSS-15-1"` etc. |
| Pop-ups (RSS-P01 …) | `<div class="modal" id="RSS-P04" data-code="RSS-P04" role="dialog" aria-modal="true" aria-labelledby="…">`; open with `<a href="#RSS-P04">`, close with `<a href="#">`. Add `modal--sm` / `modal--lg` / `modal--drawer` (side panel). |
| Sub-screens that are a form on its own (RSS-03a, RSS-12a …) | Either a `modal--drawer` panel inside the parent's file (preferred, keeps one file per main screen) or – if the card says it is a full page – its own page whose file name is in `js/core/screens.js` / `js/verify/registry.js`. Mark with `data-code`. |
| Switch / toggle | `<label class="sw"><input type="checkbox" role="switch">…<span class="sw__track"></span>…</label>` |
| Checkbox / radio | Native inputs; the `check` classes of `components.css` can wrap them. |
| Table (list screens) | `<div class="s-scroll"><table class="dt__table">…</table></div>` with a `.s-toolbar` above (search box, filter `<select>`s, buttons) and `.s-pager` below – all inert. Status = `<span class="pill pill--ready">` with an icon **and** a label. |
| Validation | Native attributes (`required`, `pattern`, `type=email`, `min`, `max`) and a visible hint (`.field__hint`) plus one example error (`.field__error`) where the card lists a message. |
| Calendar grids (RSS-08, RS-17) | CSS grid with the existing `.cg__*` classes, cells written in the HTML. Colour levels with `.lvl-0 … .lvl-4`. |
| Toasts, undo, loading, empty states | Show the empty state as its own block (`.s-empty`) next to the filled one only if the card demands it; otherwise skip. Never fake a toast. |
| Print / reports (outputs RSS-O…) | A printable block (`<section data-code="RSS-O02">`) styled for `css/print.css`; a `Print` link may use `<a href="#RSS-O02">` to its preview modal. |
| Dark theme, Compact density | Not available on static pages (they need JS to set `data-theme` / `data-density`). Light theme, Comfortable only. |

## 3. How to add a static screen (the recipe – replaces `HANDOFF.md §5`)
1. Re-read the screen's card in `docs/BUILD_INSTRUCTIONS.md` (fields, buttons, rules, messages, sub-screens, pop-ups, outputs, "opened from" / "leads to").
2. Write **`docs/static-src/<code>.body.html`** (lower-case code, e.g. `rss-03.body.html`): only the page content – the header is generated from `js/core/screens.js`. Optional header buttons go in `<!--actions--> … <!--/actions-->` at the top. Use `/setup/…` `/reservation/…` absolute links for screens that exist and `/common/coming-next/?code=XXX` for ones that do not yet. Put every sub-screen, pop-up and output of the card inside this file with its `data-code`.
3. Run **`node docs/tools/stamp-static-pages.mjs`** from the project folder. It (re)writes every static page named in `js/core/screens.js`, re-links the sidebar of all pages (a screen with a body file or an existing page file becomes a live link) and creates an empty `css/pages/<file>.css` for page-specific styles (put any extra CSS there; reuse `css/static.css` and `css/components.css` first).
   *(The helper is an authoring convenience only, written for Node, not part of the app and not needed to run it. If Node is unavailable, copy `setup/rss-02-hotel-details/` and edit it by hand – the shell markup is plain HTML.)*
4. Add the code to the **`STATIC` array in `js/core/screens.js`** (one line) so the JavaScript pages (setup checklist cards, palette, placeholders) link to the real page instead of "Coming next".
5. Open it in the browser at `http://localhost:5500/<path>` – check: looks right at 1280 px and 1024 px, tab order and focus ring, every `data-code` from the card is present, every link goes somewhere (no dead `#` except the pop-up close), text contrast, no console errors (there is no JS, so only missing files show up). Light theme only.
6. In `docs/BUILD_TRACKER.md` set the row(s) to `Done (static)` with evidence "static HTML/CSS, checked in browser <date>". Add a line to `docs/BUILD_LOG.md` and update the status line at the top of `docs/HANDOFF.md`.

### Page skeleton (what the helper produces – for hand-editing)
`<body data-screen="CODE" data-static="1">` · skip link · `div.app` → `aside.sidebar` + `div.app__body` → `header.topbar` + `main.app__content[data-code]` (page-header, content, `details.helpbox`). Stylesheets: `tokens`, `base`, `layout`, `components`, `static`, the page's own CSS, `print` (print only).

## 4. Rules that still apply
- Design: Aviv Luxe (palette, Fraunces + Inter, 8 px grid, radii, soft shadows, gold focus ring, status colour + icon + label). Plain-English labels and hints. Accessible: a `<label>` for every control, headings in order, `aria-label` on icon-only links, 44 px targets, AA contrast.
- No frameworks, libraries, CDN links, images from the web. Fonts and icons come from `assets/` (sprite via `<svg><use href="/assets/icons/sprite.svg#name"/></svg>`).
- Scope: Reservation Setup (RSS), Reservation (RS) and Common (CM) only. Front Desk links show a muted "Front Desk – coming in the next phase" note.
- Business facts come from `CLAUDE.md` / `docs/DATA_MODEL.md`; nothing invented that contradicts them. Card/PDF disagreements: follow the document and note it under *Decisions* in the tracker.
- Work order stays the tracker's order: RSS-03 → RSS-26, then Stage 05 onward (RS screens), then CM leftovers. Processes (`…-X…`) and background jobs have no screen: record them in the tracker as `Deferred – needs backend` (their rules are in the cards for the backend team).

## 4b. Premium review pass and data-driven pages (2026-10-22, after user review)
User review asked for: tab/step highlighting, no description under page titles, slim filter bar on top (never a left filter column), one input border only, dashboard buttons inside the greeting card, a creative premium Room Assignment screen, data that is *mapped correctly* (each Open / View shows that record), and flows that match `docs/Screen_Inventory_and_Flows.pdf`. What changed:
- **Look (css/static.css, "Luxe polish" block):** green filled tab for the selected tab / step (gold letter on RS-05 steps), pill tab bar, slim `.s-toolbar` filter bar, refined tables (sticky header, zebra, nowrap codes, tall tables scroll), cards with gold title bar, premium buttons. Page-title descriptions are gone (stamper + `pageHeader()` in JS). Input focus = one border (`components.css`, `layout.css`). `<!--noheader-->` lets a page drop its title row (RS-01).
- **Data-driven pages:** every Reservation and Setup page body is now generated from the demo seed (`js/data/seed.js`) by the scripts in **`docs/tools/generators/`** (`sh docs/tools/generators/run-all.sh` = dump seed → regenerate bodies → fix links → stamp). Lists show real records; **each row opens its own record** through per-record pop-ups (`id="RSS-03a-GDR"`) or per-record variants (`<span class="va" id="FK10037">` + `:target`, e.g. `rs-07-reservation-details.html#FK10037`, `rs-18-guest-profile.html#GP-0100`). Variant ids exist only for bookings shown in lists (`SELECTED` in lib.py); links to other records are removed by `fixlinks.py`.
- **Flows:** every "Leads to" of the PDF main-screen table is linked (checked by a script), and Setup breadcrumbs link to Setup Home.
- RS-09 Room Assignment was redesigned as an "assignment studio" (dark booking band, floor wings of room tiles with status edge, gold best-match rooms, ranked suggestions).
- To change content, edit the generator (or the body file by hand once you stop using the generators – do not mix, the generators overwrite `docs/static-src/rs*-*.body.html` except `rss-02`).

## 4c. Second review pass (typography, full-screen sheets, room board)
- **Fonts:** headings Libre Baskerville, text and numbers Manrope (files in `assets/fonts/`, lining numerals, no condensed look). Fraunces/Inter files remain but are no longer first in the stacks.
- **Full-screen sheets:** every form that used to be an off-canvas panel, and every pop-up with tabs or a long form, is now a full-screen sheet (`modal--full`, opened with the same `#id`, "← Back" returns). Small confirmations stay as pop-ups. `lib.modal()` decides automatically (drawer, tabs, or body > 5,200 characters).
- **Filters in the page header:** `lib.toolbar()` output is lifted by the stamper into the title row, right after the screen-code chip; it is hidden while a single record variant is open.
- **Sidebar:** compact, scrollbar hidden, and the module of the current screen is listed first, so the active item is always visible without scrolling.
- RSS-02 now has owner details and latitude / longitude; RSS-04 has a floor number field; RSS-12 policies are timeline cards; RS-17 is a floor-by-floor room board (floor tabs, Jump to room chips, daily free-room strip, initials on bars).
- `sh docs/tools/shot.sh <path#hash> <name> <height>` takes a 1360-px screenshot (set `SHOT_DIR`).

## 4d. Third review pass
- Full-screen sheets now sit **inside the app shell** (sidebar and top bar stay visible); heading font is Marcellus (body and numbers Manrope).
- Dropdowns use the customizable `<select>` (`appearance: base-select`) in Chrome / Edge for a styled list with hover, check mark and shadow; other browsers keep the styled closed select.
- Filters are a full-width strip inside the page header. Short lists (room types, meal plans, tax slabs, advance policies, pricing rules) are card grids (`.ent-card`, g7.py). Reservation Reports is a tile library with one full-screen viewer per report (g8.py).
- **Code format:** the stamper pretty-prints every page (one block element per line, indented); `docs/tools/format-css.py` formats every stylesheet (one declaration per line). Every screen has its own `.html` and `css/pages/<same-name>.css` (g9.py writes the page rules for the setup screens). Shared design-system rules live in `css/static.css`.

## 4e. RS-09 Room Assignment redesign (2026-10-26)
RS-09 is generated by `docs/tools/generators/g3c.py` (styles in `docs/tools/generators/rs09.css`, copied into `css/pages/rs-09-room-assignment.css`). Radio inputs + `:has()` carry the selected room into the summary bar, review, upgrade and result sheets; sheets live inside their booking section and "Back" returns to `#<booking>`. Per-record pop-ups now stay on their record on every variant page (`css/static.css`). Details, rules and flow audit: `docs/RS09_ROOM_ASSIGNMENT_REVIEW.md`; check with `python docs/tools/verify-rs09.py`.

## 4f. List header system (2026-10-26)
One rhythm for every list screen, defined in the last blocks of `css/static.css`: the **filter strip** is always its own full-width row under the title (the "inline" variant is gone from the stamper); controls and strip buttons are 40 px high, row buttons 30 px; secondary header actions (Save view, Export) sit in the title row beside the primary button, not inside the filter strip; **bulk actions** are a slim strip under the tab bar (`tabs(..., extra=...)` in `lib.py` → `.stabs__extra`, `.s-bulk`); **read-only figures** (RS-17 / RS-21 stat rows) are one card with dividers, never pills (pills look like buttons and tabs); first filter options say what they mean ("All statuses").

**Filter fields v3 (same day):** the filter strip has no card around it – search / select / button are separate white controls with a visible outline (`#A39B88`, about 2.8 : 1) on the page background; the same outline colour is used for all form inputs, checkboxes and switches. RS-17 has one filter row (search, days, Jump to room, Move example); RS-21 has the search on the tab row (`tabs(..., extra_end=True)`).

## 5. Status of the HTML/CSS-only build
See the status line in `docs/HANDOFF.md` and the `Done (static)` rows in `docs/BUILD_TRACKER.md`. Static pages built so far: **RS-01 … RS-23 – all of Reservation (Stages 05–09), plus RSS-02 … RSS-26 – all of Reservation Setup** (hotel, rooms, rates, policies, sources and channels, add-ons, lists, templates, numbering, payments, users, approval limits, pricing rules, with their side panels, pop-ups and the room-list export preview). Good patterns to copy: `rss-07.body.html` (pop-up with radio tabs for sub-screens), `rss-08.body.html` (calendar grid; it was generated by a throw-away script – hand-edit the HTML afterwards), `rss-04.body.html` (list + filters + side panel + several pop-ups), `rss-06.body.html` (form panel that leads to a confirm pop-up). Reservation pages (`rs-01` … `rs-23`) were generated with small throw-away Python scripts (not kept) – hand-edit the HTML or the `docs/static-src/*.body.html` files from now on; the same sample booking **FK01934 · Ms Priya Nambiar · 24 – 26 Oct 2026 · GDR · ₹22,110.84** is used across RS-02 … RS-17 so the screens tell one story. Body shorthands: `{{icon:name}}`, `{{pill:ready:check-circle:Label}}`, `{{x}}`.

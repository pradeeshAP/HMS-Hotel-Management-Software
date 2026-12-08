# Phone and tablet layout (user request 2026-11-02)

The user asked for every module and screen to work on phones and tablets **without any change to the laptop view**.

## How it is built

- **One stylesheet:** `css/aviv/responsive.css`, linked on every page **after** the screen stylesheet (and before `print.css`).
- **Laptop view untouched:** every layout rule in it sits inside `@media (max-width: 1024px)` or `(max-width: 760px)` / `(max-width: 420px)`. The only rule outside a media query hides the new menu elements, which do not exist in the old pages. Checked by pixel-comparing 42 screens at 1440 / 1280 / 1100 px before and after: identical (the only difference is the animated "LIVE" dot on HK-01, which differs between any two captures).
- **Breakpoints:**
  | Width | Device | What changes |
  |---|---|---|
  | ≥ 1025 px | laptop / desktop | nothing (existing 1100–1440 px rules of `aviv.css` still apply as before) |
  | ≤ 1024 px | tablet | sidebar becomes a slide-in menu (☰ in the top bar); wide tables scroll inside their card or paper; nothing may push the page sideways (`.app__body { overflow-x: clip }`) |
  | ≤ 760 px | phone | compact top bar (menu, business date, New, bell, user); pop-ups span the screen; page splits stack to one column; figure strips and tiles two per row; filter fields two per row; compact sticky save bar |
  | ≤ 420 px | small phone | date chip without its icon |

## The menu (HTML + CSS only)

`tools/add-responsive.py` adds to every static page (idempotent – run it again after adding pages):

```html
<div class="app">
  <input class="navtoggle" type="checkbox" id="nav-toggle" aria-label="Menu">      <!-- the switch -->
  <aside class="sidebar"> … <label class="sidebar__close" for="nav-toggle">✕</label> … </aside>
  <label class="nav-scrim" for="nav-toggle"></label>                               <!-- tap outside closes -->
  <div class="app__body"><header class="topbar"><label class="topbar__menu" for="nav-toggle">☰</label> …
```

and the `<link rel="stylesheet" href="/css/aviv/responsive.css">`. The JavaScript pages (CM-02, RSS-01, dev tools) get the same menu from `js/core/shell.js`: below 1025 px the sidebar starts closed, the top-bar menu button opens it and the backdrop closes it (`body[data-sidebar="expanded"]`).

## Adding a new screen

1. Build the page as usual (copy an existing page – the menu markup comes with it), or run `python tools/add-responsive.py` afterwards.
2. If the screen CSS adds a multi-column grid (`grid-template-columns` with 3+ columns, or a fixed track of 150 px+), add the selector to the matching list in `responsive.css` (one column / two per row), or give it its own `@media (max-width: 760px)` rule in the screen CSS.
3. Wide tables: put them in `.s-scroll` (or straight inside a card – they then scroll by themselves on tablet and phone).
4. Check at 390 px (phone), 768 px and 1024 px (tablet).

## Verification (2026-11-02)

Headless Chrome over all 573 pages at 390, 768 and 1024 px: no page scrolls sideways and no content is cut at the screen edge; wide content (tape charts, availability chart, wide listing tables, public-area timeline, allocation board, printable outputs) scrolls sideways inside its own box. Laptop: 42 screens at 1440, 1280, 1100 and 1025 px pixel-identical to the previous commit. `/dev-tools/tests/`: 271 / 271 pass. `tools/check-links.py`: 0 broken.

## Audit 2026-11-02 (after the Aviv rename and the Purchase module)

`tools/overflow-audit.mjs` (headless Chrome) checked 683 pages at 360, 820, 1024, 1280 and 1366 px (text beyond the right edge) and 613 pages at 360 – 2560 px (page width). Fixed: Minibar MB-04 side column at 1280 – 1366 px, hidden labels inside scrolling tables widening the page (`.s-scroll { position: relative }`), tile and sub-line texts on 360 px phones (`responsive.css`, ≤ 420 px). The Purchase pages were checked at 360, 390, 768, 1024, 1280, 1366, 1920 and 2560 px: 0 problems. Remaining reports are clipped / ellipsis texts and scroll strips (tape chart, jump chips) that do not widen the page.

## Mobile round 2026-11-03 (the user's responsive test sheet, 54 items)

Phone only (≤ 760 px) – the laptop view is unchanged (every new rule is inside a phone media query; the only rule outside one hides the new "More details" switch). All rules are at the end of `css/aviv/responsive.css` under "Phone round 2026-11-03", plus small phone blocks in `rs-20-approvals.css` and `fd-18-cashier-shift.css`.

| Pattern | What a phone shows now |
|---|---|
| **Tables → cards** | `tools/add-mobile-cards.py` marks every table (6,607 tables on 1,503 pages). On a phone each row is a card: heading (first cell with text), status chip above it, tick box in the corner, every value with its column name, buttons as the card footer. Tables with many columns show the key fields first and a **More details ▾** switch for the rest. Group rows become headings; empty cells are left out. Nothing scrolls sideways. Run `python tools/add-mobile-cards.py` after adding pages (after `add-table-sort.py`); `--refresh` rebuilds a page. |
| Label / value tables | (no header row) label above value, two pairs per row. |
| **Page top section** | One grid on every screen: title + screen code · search + Filter · the page buttons sharing the width · the opened filter panel. |
| Filter panel | Each filter is a small box: name on top, choice under it, two per row; Clear / Apply as two equal buttons. |
| Tabs, views, section strips | Even grid of tiles (label left, count right); four tabs = 2 × 2. Step bars: a row of numbered dots, the current step expanded with its name. |
| Pager | Page buttons only (no "Showing 1–10 of 92", no rows-per-page). |
| Greeting / heroes / tiles | Icon beside the greeting; hero figures two per row; stat tiles two per row with the figure across the tile. |
| Room board, in-house chips | Status chips two per row; floors and types as compact segmented rows. |
| Printed documents on screen | Hotel block and title stacked and left-aligned; no "Ctrl+P" hint. |
| Kanban boards | Columns stacked (MT-02, HK-04, LA-04). |

Still scrolling sideways inside their own frame (time charts – a day or a month across the screen, kept on purpose): RS-04 availability chart, RS-17 tape chart, RSS-08 rate calendar, FD-06 registration timeline, HK-15 public-area timeline, BQ-03 venue diary.

Checks: `node tools/phone-audit.mjs http://127.0.0.1:5501 390x844 8 > docs/checks/phone-audit.json` (every page at 390 px: page width, sideways-scrolling boxes, tables still shown as tables).

## Phone round 2 (2026-11-04) – header, icon-only buttons, no stacked text

Phones only (≤ 760 px); every new rule is at the end of `css/aviv/responsive.css` inside `@media (max-width: 760px)`. The laptop and tablet views are untouched.

| Pattern | What a phone shows now |
|---|---|
| **Breadcrumb** | One "‹ Parent" link (the full trail stays on the laptop). |
| **Title** | Smaller; a long title is split by `tools/add-title-split.py` into a short name and a quiet detail line (`.pt-more`): "Statement of Account" / "Kerala Tourism Development Corp.". Same words, same look on the laptop. |
| **Filter** | The funnel icon only (a dot shows when a filter is set). Search is the magnifier icon. |
| **Icon-only buttons** | Secondary header buttons whose icon says it all – download, upload, print, refresh, edit, view, history, delete – are 42 px icon squares on the line of search / filter (`tools/add-header-icons.py` adds `ph-ic` / `ph-icons`; run it after adding pages). The main button and buttons with no clear icon keep their words. |
| **Cards** | `tools/add-mobile-cards.py` also marks `data-w` (long value: whole card width) and `data-w2` (two places in a four-per-row matrix); text fields, long list entries and long names take the full width; cells with only a dash are left out; card cells always wrap their words (no nowrap overflow). |
| **Pop-ups** | `← Back` and the close cross share the first line; label / value rows are stacked; save bars are buttons only. |
| **Pager** | First page, the current page with its neighbours, last page. |
| **Tiles / lists** | Dashboard tiles with a side icon put the icon on top; report rows (RS-21, BQ-09) are cards; setup section links are even tiles; lists on dashboards are one column. |

Checks (all run against `python -m http.server 5501`):
- `node tools/phone-flaws.mjs http://127.0.0.1:5501 390x844 6 > <file>.json` – every page, with every `<details>` open and the first eight pop-ups of each page: stacked / narrow / broken words, clipped text, off-screen boxes, cut fields, overlaps. Then `python tools/flaw-summary.py <file>.json`. (The `gap` and `overlap` kinds are noisy – ignore them unless named.)
- `node tools/phone-shots.mjs http://127.0.0.1:5501 <outdir> <list.txt> [height] [y0] [width]` + `python tools/montage.py <outdir> 4` – phone screenshots joined into contact sheets (lists from `tools/phone-pick.py` and `tools/phone-pick-modals.py`).
- After adding pages run in this order: `tools/add-table-sort.py`, `tools/add-mobile-cards.py`, `tools/add-title-split.py`, `tools/add-header-icons.py`.

## Phone round 3 (2026-11-04) – no blank space: fields sized to their content, one-line headers, short button words

Phones only (≤ 760 px); all rules are at the end of `css/aviv/responsive.css` ("Phone round 3 2026-11-04" and the blocks after it). The laptop and tablet views are untouched (the only rule outside a phone query hides the new dropdown helper `.dd-m`).

| Pattern | What a phone shows now |
|---|---|
| **Header** | The screen code moves up beside the "‹ Parent" link, the title has the whole width; search, Filter and the page buttons share one line when they fit (otherwise the buttons take the next line). Back buttons that repeat the breadcrumb (`pb-back`, `.fd-back`) are hidden. |
| **Report pages** (`.paper-bar`) | No back button; Period / Module fields side by side, then Run and Export sharing a line; a report with only Export gets a small icon square on the Filter's line. |
| **Fields** | `tools/add-field-pack.py` marks each `.field` with `data-fw="x"` (very short – number, code, short choice: three per row) or `data-fw="s"` (a date, a time, a short choice: two per row); the rest keep the whole width. The row grows to the full width, so nothing is left blank. Works in forms, pop-ups and off-canvas panels. Re-run it after adding fields. |
| **Card lists** | Footers: small buttons on the left, "More details" on the same line; buttons inside a labelled value wrap instead of running off the card; fields in cards (e.g. MTS-09) sit side by side (the sr-only label no longer makes a cell "long"). |
| **Pop-up footers** | Buttons share the line and grow to the width; `tools/add-phone-labels.py` wraps removable words (`ph-x`): "Guest profile / Open booking" shows as "Profile / Booking", so "Profile · Modify · Booking · Close" is one row. The full words stay on the laptop; the button keeps an `aria-label`. |
| **Room board (FD-06)** | Status chips are a dot + short code + count (All, VC, VD, OC, DUE, ARR, OOO), four per row; floors read 5th … 1st. |
| **Chip rails** | `tools/add-phone-dropdowns.py` adds a dropdown (HTML popover) in front of a rail of "what to show" chips with 4 or more links (HKS-O02 sheet picker …); the chips stay on the laptop. |
| **Small cards** | A card with a heading and a few chips (HK-03 "Flags") puts the chips on the heading line. |

Order of the marking tools after adding pages: `add-table-sort.py` → `add-mobile-cards.py` → `add-title-split.py` → `add-header-icons.py` → `add-field-pack.py` → `add-phone-labels.py` → `add-phone-dropdowns.py`.

## Phone round 4 (2026-11-04, user's 11 screenshots)
Rules at the end of `css/aviv/responsive.css`; the tile tabs and room chip are in `css/aviv/refresh.css`.
- **Cards are centred.** Rows are flex, so a value alone on its line takes the whole line. Group headings stay left. Sortable tables need `table.srt:where(...) > tbody > tr` to beat their grid rule without outweighing rows hidden by filters.
- **Card footer:** small buttons, "More details" on the same line.
- **Header on one line:** with two or more buttons, secondary buttons with an icon show the icon only, word buttons tighten, and a long main button wraps its words. Search and filter are 42 px icons. Screens with several word-only buttons can still take two lines (RS-04).
- **Tabs are separate tiles, no grey tray, on laptop and phone** (`.hv`, `.pq-tabs`, `.stabs`, `.ltabs`; step bars and audit tabs excluded). Three tabs share a row on phones; an odd last tab spans the row.
- **Option groups:** two or three `.fd-multi` choices share one row.
- **Check:** `node tools/phone-round4-audit.mjs http://127.0.0.1:5510 390x844 8 > docs/checks/phone-round4.json`.
- **Browsers cache the CSS hard.** Press Ctrl+F5 after a change; a plain reload may keep the old stylesheet.

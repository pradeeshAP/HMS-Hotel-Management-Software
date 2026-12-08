# SAMPLE_DESIGN.md – Sample Designs hand-off (read this first)

> **New session or new account:** read this whole file, then `docs/SD_BUILD_TRACKER.md` (status table), look at the reference images in `docs/sample-design-images/`, and continue from the first item in **section 7 (Next steps)** that is not done. Update this file and the tracker after every layout.

Project: Aviv PMS (The Aviv Kochi) – static frontend, HTML + CSS only. See `CLAUDE.md` for the general project rules.

---

## 1. What the user asked for (all requests, in order)

1. **A "Sample Designs" menu** in the side menu. Under it, design studies of the **Enquiry Entry** form (RS-02, `reservation/rs-02-enquiry-entry/`). The user will show them to a senior, pick the ones they like, and later use the chosen designs on other screens. More sample designs will be added to this menu later.
2. **7 layouts** taken from the user's screenshots (`docs/sample-design-images/1.webp … 7.webp`): Side menu, Step wizard, Accordion, Section rows, Hero header, Section blocks, Compact desk. (A "Split view" layout appeared in the screenshots' switcher but no image was given for it – it was not built.)
3. For each layout, **several different designs**. The **models / layout stay the same** as the screenshot, but the design must not copy it. **No two designs may look alike** – arrangement of fields, text, structure, colour, shape all different. Nothing may look old, basic or vintage. **Modern, premium, creative, innovative.**
4. **HTML + CSS only** (no JavaScript).
5. **Fonts must not be changed.** Use only the project fonts: `var(--font-display)` (Poppins) for headings and `var(--font-ui)` (Manrope) for text. (The first versions used Fraunces / Baskerville / Inter – the user rejected that.)
6. **SD-13 "Ledger" was rejected** (image `docs/sample-design-images/8.webp` – paper / book contents look). Replaced by **"Pulse"** (tinted menu with progress track, filled fields, room cards with availability meters).
7. **Menu must be visible** – the user could not see it. Fixed: "Sample Designs" is now the **first group of the side menu on every page** (right under Home Launcher) and has its own **"Sample Designs" tab in the top (horizontal) menu**.
8. **16 or more new layouts**, completely different from the 7 given layouts, each with designs completely different from everything already built. Modern, premium, creative, innovative.
9. **Every layout has 6 designs** (the original 7 layouts and every new layout).
10. **Design 6 of every layout = label and field on the same row** (like the user's image: "First name *" on the left and its input on the right, in one row), **structured properly, no large blank / empty space**, and still a completely different look per layout. Modern, premium, innovative.
11. **SD-42 "Preferences" had too much blank space** (label at the far left, field at the far right of a very wide row). Reworked: compact cards, label right beside the field, three answers per line. Use that idea (short label column + field next to it, several pairs per line) – never one pair stretched across the whole width.
12. **"No need these to be very big"** – the user pointed at four designs whose parts are too large:
    - **SD-53 Brochure** – the hero (welcome text + painted harbour scene) is too tall.
    - **SD-55 Search Hero** – the dark hero with the booking-engine bar is too tall.
    - **SD-55 Search Hero** – the room result cards (picture, name, price, Select button) are too tall.
    - **SD-52 Boarding Pass** – the pass at the top is too big.
    → Make heroes, passes and result cards **compact** (smaller height, smaller type, less padding) in these designs, and **do not make such parts big in any new design**.
13. **SD-62 "Monochrome" rejected (user 2026-11-25)** – "looks very old and basic, completely different, premium and modern". Replaced by **SD-62 "Glass"**: frosted-glass blocks on a soft colour wash, dark quote tile, numbered gradient rings, pill buttons, two equal-height columns (guest / stay / follow-up left; quote / rooms / notes right). Do not build ink-outline / square-corner looks again.
14. **Stop and hand over** – (superseded: the user later said *"no need to stop and ask for permission, complete the work without stopping"* – the whole list was then built, see section 5.)
15. **Round 2 feedback (2026-11-25):**
    - SD-65 Folders: the tab spacing was wrong (tab overlapped the block above) → fixed (50 px gap, clean tabs).
    - SD-55 Search Hero: blank space under the room results → rooms moved **down** under a 3-column form; columns balanced.
    - **SD-45 Margin Notes, SD-64 Day & Night, SD-23 Conversation, SD-24 Live Receipt** looked "not good" → replaced completely by **Split Cards, Pastel, Stage, Dock**.
    - Always: *no empty / blank space; move parts, change the arrangement until there is none.*

### Standing rules that follow from the feedback
- No large blank / empty space anywhere; no oversized heroes or cards.
- Every design different from every other one.
- Only project fonts. Brand colours only through tokens (`var(--em-600)`, `var(--em-800)`, `var(--gold)`, `var(--deep)`, `rgb(var(--gold-rgb) / …)`); status colours may be literal.
- Same fields, rules and demo data as RS-02 on every design (see section 4).
- HTML + CSS only: steps / tabs with hidden radio buttons + `:has()`, folding sections with `<details name="…">`, pop-ups with `:target` (`#flow-done`).

---

## 2. Reference images (`docs/sample-design-images/`)
| File | What it shows |
|---|---|
| `1.webp` | Layout **Side menu** (user's original RS-02 design 2) |
| `2.webp` | Layout **Step wizard** (design 3) |
| `3.webp` | Layout **Accordion** (design 4) |
| `4.webp` | Layout **Section rows** (design 5) |
| `5.webp` | Layout **Hero header** (design 6) |
| `6.webp` | Layout **Section blocks** (design 7) |
| `7.webp` | Layout **Compact desk** (design 8) |
| `8.webp` | Rejected SD-13 "Ledger" – do not build anything like it |

Images the user sent later were not saved as files; they are described in section 1: the SD-42 screenshot with too much blank space (item 11), the one-row "First name * [ e.g. Rahul ]" example for design 6 (item 10), and the four "too big" screenshots of SD-53, SD-55 (hero and room cards) and SD-52 (item 12).

---

## 3. How it is built
- **Kit (Python, writes the pages):** `../live screens_ARCHIVE/sd-builders-2026-11-25/`
  - `sd_common.py` – field definitions `F`, sections `SECTIONS`, rooms `ROOMS`, helpers `fld()`, `seg()`, `fields(keys, p, …)`, `rooms()`, `rooms_table()`, `save()`, `ready()`, `summary()`, `radios()`, `show()` (radio-tab CSS), `BREAKDOWN`.
  - `l1.py … l6.py` – one file per layout; each has `DESIGNS = [dict(n, slug, name, blurb, thumb, html=fn, css=str), …]`. `sd13_pulse.py` holds SD-13.
  - `build_sd.py` – builds every page from the RS-02 page shell (sidebar, top bar), the layout/design switcher, the gallery `SD-00`, and strips any non-project font (`fonts_off`). Missing `lN.py` files are skipped.
  - `sd_menu.py` – writes the "Sample Designs" group as the first sidebar group on every page of the project (re-run after adding a layout; it replaces the old group).
  - Run: `cd "../live screens_ARCHIVE/sd-builders-2026-11-25"` → `python build_sd.py` → `python sd_menu.py`.
- **Pages:** `sample-designs/sd-00-gallery/` and `sample-designs/sd-<L><n>-<layout>-<design>/index.html` + its own `.css`. Codes: `SD-<L><n>` (layout 1–9 → SD-11 … SD-96; layout 10+ → SD-101 …). The form carries `class="sd sd-<L><n>"`; all design CSS is scoped to `.sd-<L><n>`; input ids use prefix `d<L><n>-`.
- **Shared CSS:** `css/aviv/sample-designs.css` – base fields (`.sd-f`, `.sd-l`, `.sd-h`, `.sd-e`), segmented choices (`.sd-seg`), grid (`.sd-grid` with `--cols`), buttons (`.sd-btn`), rooms (`.sd-room`, `.sd-table`), readiness badge (`.sd-ready`), switcher (`.sdx`), gallery (`.sdg`), and **`.sd-inline`** (label beside field, label column width `--sd-lw`) for design 6.
- **Top menu tab:** `js/theme/theme-studio.js`, `CATS` entry `{ id: "sd", label: "Sample Designs", groups: ["sd"] }`.
- **Preview:** `.claude/launch.json` → `aviv-fast` (port 5533) → `http://localhost:5533/sample-designs/sd-00-gallery/`. Check at 1440 × 900.

---

## 4. The form (same on every design)
Guest: Title, First name*, Last name*, Phone / WhatsApp*, Email, Country, Language, Preferred contact.
Stay: Arrival*, Departure*, Rooms required (1–5; 6+ = group, RS-14), Enquiry type, Adults, Children (11 and under), Child ages, Budget per night (₹), Room type wanted, Meal plan, Source, Assigned to.
Follow-up: Stage (read-only, Open), Follow up on, Quote valid until, Hold rooms while the guest decides.
Notes. Availability & price: GDLX 8 left ₹10,382.82 · PDLX 9 ₹10,972.82 · DLXS 1 ₹18,878.82 · PRMS 1 ₹31,150.82 (24 – 25 Nov, 1 night, 2 adults, CP, incl. GST); Open full search → RS-04, Add to waitlist → RS-16.
Actions: Back to list → RS-03, Save enquiry / Send quote / Mark lost → `#flow-done`.

---

## 5. What exists now (138 designs + gallery)
23 layouts x 6 designs = **138 pages** `sample-designs/sd-<L><n>-<layout>-<design>/`. Layouts 1-6 and SD-74 ... 76 are the round-1 designs (with the fixes of 2026-11-25). **SD-71, 72, 73 and every design of layouts 8-23 were rebuilt twice on 2026-11-25** (user: "very basic, just a line design – make it premium, modern, creative"):

- **Round 2** gave every design its own structure (not just a skin) – see the names below.
- **Round 3 (premium layer)** `prem.py` + `fx.py` in the kit: each design sits on a mesh-gradient stage in its accent colour (emerald, ivory-gold, sky, lilac, teal, slate; dark designs keep their dark stage); bordered boxes and the sections listed in `prem_groups.json` become raised white cards (glass cards on dark); heavy black rules become fading gold rules; fields are white with a crisp 1 px ring and a gold focus ring (floating labels, placeholder hidden until focus); buttons, chips and room cards are gradient / ringed.
- **No shadows (user 2026-11-25 "remove shadows")** – `strip_shadows()` removes every blurred shadow, hard offset shadow, drop-shadow and glow from all 138 designs and from `css/aviv/sample-designs.css`; only crisp rings (blur 0) and inset lines remain. Do not add shadows back.
- Floating-label designs never show label and placeholder together (auto rule in `build_sd.py`).

| # | Layout | Designs (1 - 6) |
|---|---|---|
| 1 - 6 | Side menu, Step wizard, Accordion, Section rows, Hero header, Section blocks | round-1 sets (see git history / pages); design 6 of each is the inline-label one |
| 7 | Compact desk | **Hairline Desk, Ticket Rail, Figures & Leaders** (new) - Spreadsheet - Command Bar - Data Sheet |
| 8 | Split preview | Letterhead - Handset - Proposal Sheet - Receipt Tape - Tabbed Documents - Card Wallet |
| 9 | Columns | Numeral Columns - Night Board - Newspaper - Sideways Folio - Quote Spine - Index Columns |
| 10 | Top tabs | Index Tabs - Node Timeline - Folder Tabs - Summary Cards - Night Capsule - Breadcrumb Tabs |
| 11 | Slide-over drawer | Right Sheet with Jump Links - Bottom Sheet - Top Drop-down - Floating Panel - Dark Accordion Sheet - Inline Narrow Sheet |
| 12 | Dialog | Notched Classic - Frosted with Quote Pill - Line-art Rail - Command Palette - Dark Takeover - Two-card Inline |
| 13 | Master - detail | Contacts - Three-pane Mail - Master Above Detail - Date Timeline - Night List - Chip Strip |
| 14 | Hub | Hub and Spoke - Stat Tiles - Arc of Satellites - Cockpit - Zig-zag Spine - Compass Inline |
| 15 | Conversation thread | WhatsApp Column - Email Strip - Call Log - Night Chat - Ticket Desk - Compact Transcript |
| 16 | Calendar first | Wall Calendar - Day Ribbon - Heat Map - Rooms by Days - Night Calendar - Agenda Inline |
| 17 | Inspector | Design Tool - Blueprint Spec - Floating Inspector - Property Table - Minimap & Cards - Properties List |
| 18 | Spotlight | Big Bar - Dark Palette - Paste & Parse - Big Counters - Recent Guests - Command Inline |
| 19 | Carousel | Peek & Rail - Full-width Slides - Film Strip - Tile Shelf - Gradient-border Cards - Slim Inline Cards |
| 20 | Book spread | Atlas - Passport - Tasting Menu - Gilt Folio - Magazine Cover - Ruled Notebook |
| 21 | Focus panels | Giant Numerals - Snap Pages - Lit Nav - Glass Focus - Node Rail - Compact Strips |
| 22 | Outline | Clause Document - Docs Index - Checklist Cards - Nested Boxes - Mind Map - Inline Outline |
| 23 | Mosaic grid | Hairline Sheet - Bento Groups - Dark Display - Masonry Cards - Pill Cloud - Inline Cells |

**Round 4 (user 2026-11-25, 20 screenshots – "old and basic, rework completely, new layouts, no colours already used, no deep fills, premium and very modern").** Twenty designs were replaced with new structures, a new light pastel kit (`fx3.py`: hues coral / rose / peach / fuchsia / citrus / tangerine / cherry / apricot / blush, white ringed fields, gradient price text and icon bubbles, no dark fills, no shadows) and are built from `r4a.py … r4d.py` (they override the older `l*.py` designs through `R4` in `build_sd.py`; `premiumize` is skipped for them). New names (folder slug changed for these):

| Code | New design |
|---|---|
| SD-91 / 92 / 93 / 94 / 95 | Staggered Panels · Frosted Quartet (was the "big gaps" Night Board) · Marker Magazine · Swipe Conveyor · Glow Axis |
| SD-102 / 103 / 104 / 105 / 106 | Progress Track · Colour Tab Cards · Bento Header · Frosted Dock · Giant Words |
| SD-112 / 114 | Peek Sheet · Poster Split |
| SD-131 / 132 / 133 / 134 / 135 | Story Avatars · Folder Chips Pane · Day Strip · Kanban Lanes · Phone Panel |
| SD-141 / 142 / 143 | Orbit Hero · Progress Cards · Dial and Masonry |

Scan of the 20 at 1440 px: no horizontal scroll, no shadows, no clipped text, no cut selects, screenshots reviewed. SD-106 has a short Guest tab (some space under the fields, by design: "Next up" row). Not tested at 1024 px or on a phone. The sidebar was refreshed with `sd_menu.py` (1964 pages).

**Theme colours only (user 2026-11-25: "no need these colours, theme related colours only").** Every design's colours now come from the project theme: `themeify.py` in the kit rewrites any off-theme colour (pink, coral, orange, citrus, blue, violet, plum ink) in all 138 designs into mixes of `var(--em-*)` (emerald), `var(--br-*)` (brass / gold) and `var(--deep)`, so the designs follow the Theme Studio. Only neutrals, the theme greens / golds and status colours (required star, error, warning, occupied) stay literal. It runs inside `build_sd.py` on every design's CSS and inline styles; never put new literal accent colours in a design - use the tokens.

**Checked 2026-11-25** (in-browser scan of all 138 pages at 1440 px): no horizontal scroll, no label/placeholder overlap, no cut-off select text, no shadows. Not tested at 1024 px or on a phone. Remaining blank areas flagged by the scan are sticky side panels, dotted canvases and the sideways-scroll designs (intended).

## 6. Kit (../live screens_ARCHIVE/sd-builders-2026-11-25/)
`build_sd.py` (pages, switcher, gallery; applies `premiumize` + `strip_shadows`), `sd_menu.py` (two sidebar groups on every page, about 2 000 pages), `fx.py` (premium field styles, room renderers), `fx3.py` + `r4a.py … r4d.py` (round 4 pastel kit and the 20 redesigns), `prem.py` + `prem_groups.json` (premium layer and card groups), `parts.py`, `skins.py` (round 1-2 helper, no longer used by layouts 8+), `l1.py ... l23.py`. `fx_round2_lines.py` is the old hairline toolkit (kept for reference only). **Editing tip:** heredoc code with backslash-n inside Python strings gets mangled by the shell tool - write such strings with chr(92) or edit the file directly.

## 7. Next steps (if the user asks for more)
1. Show the gallery (`/sample-designs/sd-00-gallery/`) and take picks / rejections; rework rejected ones completely.
2. Optional: check 1024 px and phone width.
3. Nothing is committed - commit only when the user asks.

---

## 8. Tabs (user 2026-12-04) – Sample Designs → Tabs

**Request:** split the Sample Designs menu into a sub-section **Enquiry** (all designs above) and a new sub-section **Tabs**: many tab-bar designs (more than 40), each in different layouts / templates, every one shown in **two models – few tabs (3, like the user's image of RS-20 "Pending for me · My requests · Approval history") and many tabs (6 and more)** on real screens of the project; no two designs alike; premium and modern; research modern software and online sources first.

**Menu:** one sidebar group "Sample Designs" with two nested sub-sections (`<details class="nav__nest" data-group="sd-enq|sd-tabs">`, markup in kit `sd_nav.py`). Top menu: the Sample Designs tab shows Enquiry and Tabs as two columns.

**What was built:** 48 designs `sample-designs/sdt-NN-<slug>/` + gallery `sdt-00-tab-gallery/` (each card previews the real tab bar). Every design page shows three project screens:
- RS-20 Approvals – **3 tabs** (few-tab model)
- RS-06 Reservations – **6 tabs** (many-tab model)
- RS-07 Reservation FK10006 – **11 tabs** in four groups (many-tab model, the hardest case)

Each design solves "many tabs" its own way: sideways scroll with fading edge, two-row wrap, grid of six, a More menu, an "All tabs" launcher grid, a vertical rail with group headings, shrink-to-fit browser tabs, icon-only tabs that expand when open, etc. Template list: see `docs/SD_BUILD_TRACKER.md` ("Tabs").

**How it works (HTML + CSS only):** every tab is a hidden radio + `<label class="tx__tab">` (arrow keys move between tabs); the open page is shown by `.tx:has(.tx__r[value="k"]:checked) .tx__panel[data-k="k"]`; `--i` (open index), `--n` (tab count), `--k` (tab index) and `--v` / `--f` (share of the total) drive sliding indicators, tints and meters. Base: `css/aviv/sample-tabs.css`; design CSS scoped `.sdt-NN` in each folder (gallery CSS = all of them). No shadows (crisp rings only), brand colours only through tokens, project fonts only.

**Kit** (`../live screens_ARCHIVE/sd-builders-2026-11-25/`): `sdt_list.py` (templates, designs, mode / More / groups / launcher options), `sdt_demo.py` (the three screens and their data), `sdt_css1.py … sdt_css4.py` (12 designs each, `$` = scope), `sdt_build.py`. Run `python sdt_build.py`, then `python sd_menu.py` if the menu changed. `build_sd.py` (Enquiry) now uses `strip_sd()` + `sd_nav.py` for the new menu.

**Research (2026-12-04):** patterns taken from design systems and products – Material 3 primary / secondary tabs, Apple segmented controls and tab views (avoid more than ~6 visible tabs), SAP Fiori IconTabBar (icon + count + process style, start/end overflow), Visa / Mozilla / Chrome guidance on overflow (scroll strip, chevrons, overflow menu), NN/g and LogRocket on when tabs work, browser tabs (Chrome), folder / index tabs, glass and neumorphic tab bars on Dribbble, CSS-only radio tabs with sliding indicators on CodePen. Sources: saasui.design/blog/saas-tabs-segmented-control-ux-patterns · inspoai.io/blogs/tabs-ui-design · saasframe.io/patterns/tabs · mobbin.com/explore/web/ui-elements/tab · developer.chrome.com/docs/modern-web-guidance/guides/ui-components/tabs · design.visa.com/components/tabs/usage · wiki.mozilla.org/Tabbed_Browsing/User_Interface_Design/Tab_Overflow · nngroup.com/articles/tabs-used-right · blog.logrocket.com/ux-design/tabs-ux-best-practices · sap.com/design-system/fiori-design-web (IconTabBar) · alvarotrigo.com/blog/html-css-tabs · dribbble.com collections (glass, navigation).

**Checked:** 1440 px – no horizontal scroll, no clipped labels, every tab opens its own page, screenshots of every bar reviewed. Not checked at 1024 px / phone. Next: show `/sample-designs/sdt-00-tab-gallery/`, take picks and rejections.

**Round 2 (user 2026-12-04):** the user sent screenshots of 20 designs they did not like (SDT-01 02 03 06 07 08 09 11 12 13 14 17 26 30 32 33 34 35 40 41) and asked for different, more modern, premium and unique ones, not like any design already given. The 20 were replaced in place (same numbers, new slugs; old folders deleted): Highlighter Sweep, Depth of Field, Menu Card, Radio Tuner, Invert Slab (mix-blend difference), Aurora Pill, Pebbles, Drum Picker (3D wheel, side), Liquid Fill, Key Cards, Honeycomb, Page Thumbnails, Luggage Tags, Dog-ear, Stitched Leather, Chamfer HUD, Coverflow (3D), Liquid Glass Lens, Split-Flap Board, Heat Cells. CSS in kit `sdt_css5.py` (overrides the old entries of `sdt_css1-4`). The rejected looks are listed in `docs/SD_BUILD_TRACKER.md` – never reuse them. 3D designs use `--d: calc(var(--k) - var(--i))` and `--a: max(--d, -(--d))`. Checked at 1440 px (scan + screenshots); not at 1024 px / phone.

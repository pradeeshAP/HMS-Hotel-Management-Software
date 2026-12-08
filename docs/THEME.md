# Theme Studio and horizontal menu (user request 2026-11-03)

The user asked for a customisable theme (colour palette that changes the whole product), a switch between a **vertical** and a **horizontal** menu, and a premium place for the theme settings. This is the one cross-cutting feature that needs a small script (a colour picker and a saved choice cannot be done with CSS alone); every screen stays HTML + CSS only.

## Files

| File | Job |
|---|---|
| `js/theme/theme-boot.js` | Runs in `<head>` **before the stylesheets**: puts the saved choice on `<html>` (`data-menu`, `data-nav` (deep / brand / tint / light), `data-radius`, and the colour variables) so a saved theme never flashes the default look. |
| `js/theme/theme-studio.js` | Colour engine (OKLCH), the Theme Studio panel, the theme handle, the horizontal mega-menu, the "Jump to…" finder, saving, keyboard shortcuts. Plain JavaScript, no library. |
| `css/aviv/theme.css` | Styles for all of it. Linked after `responsive.css` on every page. |
| `tools/add-theme.py` | Adds the three tags to every page (idempotent) – run it again after adding pages. |
| `tools/theme-audit.mjs` | Headless-Chrome checks (see *Checks*). |

The choice is saved per device in `localStorage` key `avivpms.theme` (`{preset, primary, accent, menu, nav, radius, vars}`); another open tab follows through the `storage` event. `?menu=horizontal`, `?nav=light`, `?radius=round`, `?preset=midnight`, `?zt=studio`, `?zt=find`, `?zt=panel:fo` in the address are demo / screenshot hooks for that page view only (nothing is saved).

## How a theme reaches the whole product

All brand colours of the product are CSS variables: the emerald scale `--em-950 … --em-50`, the brass scale `--br-700 … --br-50`, and (new) `--deep`, `--deep-2` (dark surfaces: sidebar, hero cards), `--forest`, `--forest-2`, `--gold`, `--gold-light`, plus `*-rgb` triples (`--gold-rgb`, `--deep-rgb`, `--em-900-rgb` …) for translucent uses `rgb(var(--gold-rgb, 200 169 106) / 0.3)`. The neutrals (`--surface-2`, `--sunken`, `--line*`, `--ink*`) also take a whisper of the brand hue.

On 2026-11-03 about 400 hard-coded copies of these colours in 75 stylesheets were routed through the variables, **each keeping the old value as the fallback** (`var(--deep, #0e1a2b)`), so with no theme chosen the computed colours are unchanged (checked by pixel-comparing 14 screens against the original CSS). When you write new CSS: use the variables, never the literal brand hex or rgb. Status colours (ready / dirty / occupied / …, success greens, red alerts) are deliberately **not** themed.

The Studio picks a brand colour → builds the scale in OKLCH (the picked colour becomes `--em-500`, lightness clamped so white text on buttons stays ≥ 4.5 : 1; the panel shows the ratio) and an accent colour → the brass scale. Presets (revised 2026-11-03 at the user's request – only muted, deep primaries with one soft metallic accent): Aviv Emerald (the original, no overrides), Midnight Navy, Petrol Blue, Sage Garden, Olive Grove, Slate Steel, Graphite, Espresso Bronze, Backwater Blue, Rosewood Blush, Bordeaux Wine, Mulberry Dusk. The earlier Ocean, Indigo, Violet, Orchid, Ruby, Sunset, Teal, Clay Terracotta, Spruce and Plum were withdrawn; a device that had one saved falls back to Aviv Emerald. Custom: saturation / brightness square, hue slider, hex field, eyedropper (where the browser has one), 24 quick colours per target, "Surprise me".

## Menu layout

* **Vertical** – the original sidebar, untouched.
* **Horizontal** (laptop and wider, ≥ 1025 px; narrower screens keep the slide-in menu) – a fixed 56 px bar built by `theme-studio.js` from the sidebar every page already carries (no page markup changes): brand, eight category tabs (Reservations · Front Desk · Housekeeping · Engineering · Food & Beverage · Back Office · Setup · Tools; groups it does not know go to a trailing "More"), a "Jump to…" finder (Ctrl + /) and a switch back to vertical. A tab opens a mega-panel: dark rail (icon, name, blurb, screen count) + the groups as columns with the current screen marked. A sliding gold "ink" line follows the open / hovered / current tab. Keyboard: arrows between tabs, ↓ into the panel, Esc closes, Tab works normally.
* In horizontal mode `--topbar-h` becomes 54 + 56 px, `--sidebar-w` 0, so every sticky offset, pop-over and full sheet that clears "the top bar" clears both bars. The four fixed `top: 76px / 80px` side panels (HK-04/06/08/15, MT-03) are overridden in `theme.css`.
* What fits grows with the window: brand name from 1240 px, tab icons from 1460 px, wide finder from 1640 px (checked at every width 1025 – 1800 px in 15 px steps).

## Light surfaces (banners and dark cards)

`data-surf="light"` (Studio: Menu colour → "Banners & dark panels"; choosing the Light or White menu switches it on, Brand or Deep switches it off) turns the dark hero banners and summary cards light. Section 6 of `theme.css` lists the dark blocks (`.hkh`, `.dsh-hero`, `.sv-hero`, `.rs05-ticket__h`, `.pq-tot__g`, `.na-stepper` …; found with `node tools/theme-audit.mjs dark <base> pages.txt 1440x900`, which scans all pages for outermost dark blocks) and inverts each one with `filter: invert(1) hue-rotate(180deg)`: dark ↔ light with the hue kept, so the colour still follows the chosen theme and the white text becomes dark text without any per-component rules. Pictures and avatars inside are inverted back. Picked tabs / options, primary buttons, the login art and the phone mock-ups stay dark on purpose; printing ignores the filter. **A new dark banner needs its class added to the list in `theme.css` section 6.**

## Setup-home heroes (`.sh__hero`)

All nine setup homes share one set of colour variables (`--hx-*` in `css/aviv/setup-home.css`: background pair, text, dim text, lines, glass, art strokes, ring track and core, gold, status colours, footer, chips). They come from the theme (`--em-*`, `--br-*`, `--gold*`) and flip with the banner setting (`html[data-surf="light"]`; HKS-01 was always light until 2026-11-03 and now follows the banner setting like the others). Each module's own artwork (`*-01-*.css`) uses only these variables, so a new theme colour or light/dark never needs per-module colour rules. Check: `HERO_MIN=4.5 node tools/theme-audit.mjs heroes <base> x 1440x900` – every hero × 12 presets (ids in the audit tool follow the list above) × light / dark: lowest text contrast ≥ 4.5 : 1 (2026-11-03: 216 combinations pass; extreme custom colours white / black / yellow / magenta / cyan / grey also checked).

## Where the settings live

A glass tab on the right edge of every screen ("THEME", with a conic orb in the current theme's colours – it turns slowly) slides out on hover and opens the **Theme Studio** (a floating panel, no dimming, so every change is visible live): menu layout, colour themes, custom palette, menu colour (Light = tinted by the chosen theme, White, Brand, Deep), corner roundness (Sharp / Soft / Round), Reset, Surprise me. Also in the user menu ("Theme & layout") and on **Alt + T**. On phones the panel is a bottom sheet.

## Checks (2026-11-03)

```
node tools/theme-audit.mjs menus http://127.0.0.1:5501 1025x768,1280x720,1440x900,1920x1080   # every panel at every size
node tools/theme-audit.mjs bar   http://127.0.0.1:5501 1025-1800-15                           # does the bar fit at every width
node tools/theme-audit.mjs pages http://127.0.0.1:5501 pages.txt 1366x768,1100x768 5          # all pages in horizontal mode
node tools/theme-audit.mjs themes http://127.0.0.1:5501 pages.txt 1440x900                    # every preset, vertical + horizontal
node tools/theme-audit.mjs studio http://127.0.0.1:5501 1440x900                              # functional test (20 checks)
```

Results: panels inside the window, under their tab and in front of the page at nine sizes (1025 – 2560 px); bar fits at all widths 1025 – 1800 px; all 879 page URLs checked in horizontal mode at 1100, 1366 and 1920 px (no sideways scroll, first block clear of both bars, no sticky part hidden under the bars); 20 / 20 Studio checks; all 11 presets without errors and with ≥ 4.5 : 1 button contrast; default look pixel-identical to the previous CSS on 14 screens (headless Chrome, the theme tab on the right edge excluded); `/dev-tools/tests/` 271 / 271 pass; `tools/check-links.py` 0 broken.

## Known limits

* No dark mode: many older stylesheets use literal white surfaces; the neutral surfaces are themed only by a whisper of hue.
* Status colours, the pastel success / warning / alert tints and the illustration SVGs in `assets/illustrations/` keep their own colours.
* `dev-tools/dev-panel`, `welcome` and the stand-alone Availability Chart window have no sidebar, so they show the theme tab but no horizontal menu.
* Python's `http.server` lets browsers cache pages heuristically: after adding the theme to a page, hard-reload once (Live Server does not have this problem).

## 2026-11-03 – nine tabs
The bar now has 9 category tabs (Management and the Admin tab with User & Access). To fit 1025 – 1950 px: Food & Beverage is labelled **F&B**, Tools is **Admin** (groups `lg`, `tools`), and the breakpoints of section 'how much fits' moved to 1270 (brand name), 1510 (tab icons) and 1685 px (wide finder). Do not add a 10th tab – put new Super Admin groups into `tools`.


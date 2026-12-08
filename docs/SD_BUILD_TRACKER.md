# Sample Designs (SD) – build tracker

> Hand-off: read `SAMPLE_DESIGN.md` (project root) first – it lists every user request, the reference images and the next steps.

User request 2026-11-25: a **Sample Designs** menu with design studies of the Enquiry Entry form (RS-02), to compare with a senior and pick designs for other screens. HTML + CSS only.

## Rules from the user
- Every layout has **6 designs**. Designs must not look like each other – arrangement, shape, colour, field style all differ. Modern, premium, innovative.
- **Design 6 of every layout: label and field on the same row**, compact and structured, no wide empty gaps (shared base `.sd-inline` in `css/aviv/sample-designs.css`).
- **Fonts never change** – only `var(--font-display)` / `var(--font-ui)` (the kit strips any other font).
- No large blank / empty space.
- 7 layouts from the user's screenshots + **16 new layouts** that are completely different.

## How it is built
- Kit: `../live screens_ARCHIVE/sd-builders-2026-11-25/` – `sd_common.py` (fields, rooms, helpers), `l1.py … lN.py` (one per layout: `DESIGNS` list with html + css), `build_sd.py` (pages from the RS-02 shell, switcher, gallery), `sd_menu.py` (puts the Sample Designs group first in the sidebar of every page).
- Pages: `sample-designs/sd-00-gallery/`, `sample-designs/sd-<L><n>-<layout>-<design>/` (index.html + own css). Codes SD-11 … (layout ≥ 10 → `SD-<LL><n>`).
- Run: `python build_sd.py` then `python sd_menu.py` (after a new layout is added).
- Top menu: tab "Sample Designs" (group `sd` in `js/theme/theme-studio.js` CATS).

## Layouts and status
All 23 layouts × 6 designs = **138 designs built and audited 2026-11-25** (overflow, clipping, cut-off selects, console). Details and the per-layout design names: `SAMPLE_DESIGN.md` section 5.

| # | Layout | Status |
|---|---|---|
| 1 – 7 | Side menu · Step wizard · Accordion · Section rows · Hero header · Section blocks · Compact desk | Done (6 each). Replaced after feedback: SD-45, SD-62, SD-64, SD-23, SD-24. SD-52 / 53 / 55 compact, SD-55 rebuilt, SD-65 fixed |
| 8 – 23 | Split preview · Columns · Top tabs · Slide-over · Dialog · Master – detail · Hub · Thread · Calendar first · Inspector · Spotlight · Carousel · Book spread · Focus panels · Outline · Mosaic | Done (6 each; one markup per layout + skins, see note in SAMPLE_DESIGN.md) |

**2026-11-25 round 4:** 20 designs the user flagged (SD-91…95, 102…106, 112, 114, 131…135, 141…143) replaced by new structures with a light pastel kit (`fx3.py`, `r4a-d.py`), no deep fills, no shadows; scanned at 1440 px. See `SAMPLE_DESIGN.md` section 5.

**2026-11-25 round 3:** layouts 8-23 and SD-71/72/73 rebuilt with distinct structures + premium layer, no shadows (user). All 138 designs scanned clean at 1440 px. See `SAMPLE_DESIGN.md` section 5.

## Tabs (SDT, user 2026-12-04) – Sample Designs → Tabs
| Template | Designs (SDT-nn) – **bold** = new in round 2 (2026-12-04) | Status |
|---|---|---|
| T1 Line & Ink | **01 Highlighter Sweep** · **02 Depth of Field** · **03 Menu Card** · 04 Bracket Focus · 05 Numbered Track · **06 Radio Tuner** | Done |
| T2 Pills & Segments | **07 Invert Slab** · **08 Aurora Pill** · **09 Pebbles** · 10 Filter Chips · **11 Drum Picker** · **12 Liquid Fill** | Done |
| T3 Cards & Tiles | **13 Key Cards** · **14 Honeycomb** · 15 Ticket Stubs · 16 Fanned Index Cards · **17 Page Thumbnails** · 18 Progress Cards | Done |
| T4 Side Rails | 19 Grouped Index Rail · 20 Right Dock · 21 Timeline Rail · 22 Icon Rail · 23 Group Cards Rail · 24 Glass Side Nav | Done |
| T5 Shaped Tabs | 25 Browser Tabs · **26 Luggage Tags** · 27 Melt Notch · 28 Slanted Tabs · 29 Chevron Arrows · **30 Dog-ear** | Done |
| T6 Glass & Dark | 31 Frosted Glass Bar · **32 Stitched Leather** · **33 Chamfer HUD** · **34 Coverflow** · **35 Liquid Glass Lens** · 36 Gold Foil | Done |
| T7 Data Tabs | 37 Counter Bars · 38 Status Dots · 39 Icon Tab Bar · **40 Split-Flap Board** · **41 Heat Cells** · 42 All Tabs Launcher | Done |
| T8 Creative Tabs | 43 Big Numerals · 44 Magazine Index · 45 Process Line · 46 Floating Dock · 47 Header Band · 48 Expanding Tabs | Done |

Round 2 (user 2026-12-04, 20 screenshots): rejected and removed – Gold Ink Glide, Lantern Overline, Diamond Marker, Hairline Columns, Segmented Glide, Floating Pills, Night Capsule, Icon Bead Pills, Count Segments, KPI Tiles, Icon Tiles, Bento Switch, Folder Tabs, Hanging Ribbons, Gradient Border, Midnight Line, Duotone Tint, Inset Well, Shortcut Keys, Share Rings. Do not bring these looks back (gradient underline, top-lit wash, diamond marker, tinted base line, sliding white thumb, dark pill on white, dark capsule, icon beads, figure segments, metric cards, icon tiles, bento, folder tabs, ribbons, gradient frame, dark band with gold line, per-tab tints, pressed keys, shortcut keys, share rings). Round 2 checked at 1440 px: scan of the 20 new pages clean, screenshots reviewed.

Checked 2026-12-04 at 1440 px (in-browser scan of all 48): no horizontal scroll, no clipped tab labels, every tab opens exactly its own page; visual review of every bar at 3 / 6 / 11 tabs. Not checked at 1024 px or on a phone.

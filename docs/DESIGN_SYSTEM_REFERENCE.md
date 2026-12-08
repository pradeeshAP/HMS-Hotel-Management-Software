# Design system reference (Aviv Luxe) – what to copy for Front Desk screens

Everything below already exists in `css/tokens.css`, `components.css`, `layout.css`, `static.css` (shared by all static pages) and `fd.css` (Front Desk components composed **only** from the tokens). Do not add colours, fonts, radii or shadows.

## Tokens (`css/tokens.css`)
- Colour: `--primary` Forest Green #1F3D33 · `--accent` Champagne Gold #C8A96A (sparingly) · `--focus` #8A6D2F · `--bg` Ivory · `--surface` Pearl · `--border` Mist · `--text`, `--text-2`, `--text-3` · `--danger --success --warning --info`.
- Status (always colour + icon + label): `--st-ready` #2F855A · `--st-dirty` #C05621 · `--st-occupied` #2B6CB0 · `--st-ooo` #718096 · `--st-tentative` #B7791F · `--st-cancelled` #C53030 · `--st-vip` gold.
- Type: `--font-display` (headings) · `--font-ui` (UI, numbers; lining figures) · `--fs-12/14/16/20/24/32/40`. Space (8 px grid): `--sp-1…8`. Shape: `--r-card` 12 · `--r-input` 10 · `--r-pill`. Depth: `--shadow-1/2/3`. Motion 150–250 ms.
- Input outline colour used everywhere: `#A39B88`.

## Page skeleton (written by the stamper – never copy by hand)
`body[data-screen][data-code][data-static]` → `.app` → `aside.sidebar` (from `js/core/nav.js`) + `.app__body` → `header.topbar` (property · business date + clock · search · **+ New** · shift indicator · notifications · help · user menu; all popovers) + `main.app__content[data-code]` → `header.page-header` (breadcrumb, title, code chip, filters strip, actions) → body → `details.helpbox`.
A body file may start with `<!--actions-->…<!--/actions-->` (title-row buttons) and `<!--filters-->…<!--/filters-->` (filter strip) – the stamper lifts them into the header. `<!--noheader-->` drops the title row (dashboards own their greeting card).
Shorthands expanded by the stamper: `{{icon:name:16}}`, `{{pill:ready|dirty|occupied|ooo|tentative|cancelled|vip:icon:Label}}`, `{{x}}`.

## Patterns (Python helpers in `docs/tools/fd/fd_lib.py` produce exactly this markup)
| Need | Markup / helper |
|---|---|
| Primary / secondary / danger button | `<a class="btn btn--primary">`, `<a class="btn">`, `<button class="btn btn--danger">`; row buttons 30 px, strip buttons 40 px |
| Card | `<section class="card"><h2 class="s-card-title">…</h2>…` · `card()`; section inside a form `sec()` (`.fd-sec`) |
| KPI tile / strip | `kpi()` / `kpis()` → `.fd-kpis > .fd-kpi` (link tile when `href`) |
| Filter strip | `filters(search, selects, buttons)` → `.s-toolbar` (lifted into the header) |
| Table | `tbl()` → `.s-scroll > table.dt__table` (right-aligned numbers `.num`, status pills) · `pager()` |
| Status | `pl("ready","check-circle","Ready")` – pill with icon + label |
| Form field | `ff({label,name,type,req,hint,opts,…})` → `.field` (label, input, hint); types text number money date time select multi toggle radio area colour display file; native validation attributes from the spec rules |
| Form section / footer | `sec()` · `actions_bar()` (`.fd-formfoot`, sticky, primary on the right) |
| Pop-up / full-screen sheet | `sheet(code,title,body,action,save,kind)` → `.modal[id=code]` (`modal--full` inside the shell, `--lg`, `--sm`, `--drawer`); open with `href="#CODE"`, close `href="#main"`; small confirmation `confirm()` |
| Tabs inside one page | `tabs(...)` (radio, `.stabs`) – only for tabs nobody links to |
| Linked tabs / wizard steps | `ltabs()` / `lsteps()` (`.ltabs`, `.ltabs--steps`) – each tab / step is its own page sharing one header; current = `aria-current="page"` (green filled) |
| Success / warning toast | `toast("done", "Saved", "detail")` – `.fd-toast`, visible when the URL ends with `#done` |
| Banner | `banner(title, text, kind)` → `.fd-banner` (warn, `--bad`, `--info`) |
| Empty state | `empty()` → `.s-empty` |
| Switch / checkbox / radio | `.sw` + `.sw__track`; `.check`, `.check--radio` |
| Print document | `.paper` (A4) / `.paper--a5` / `.paper--thermal`, `.paper-bar` (hidden when printing); output pages set `data-print` |
| Per-record variants | `lib.variants()` – anchors `#FK10006` + `:target`; pop-ups keep their record on screen |

## Rules to remember
No description line under titles · filters are a slim strip under the title row · selected tab / step filled green · one input border · full-screen sheets for long forms · card grids for short lists · numbers right-aligned with tabular figures · ₹1,23,456.00 · times 24 h · status never colour alone · 44 px targets on tablet screens (room board, arrivals, in-house, departures, check-in).

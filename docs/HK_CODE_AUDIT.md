# Code audit – Housekeeping Setup (HKS) and Housekeeping (HK) – 2026-10-28

Scope: `housekeeping-setup/` (26 pages) and `housekeeping/` (23 pages), their stylesheets and the tooling that produced them.
Same goal and rule as `docs/CODE_AUDIT.md` (the audit of the other modules): code that reads as hand-written, one folder per screen,
**no screen may look or behave differently afterwards**.

## Findings and what was done

| # | Finding | Status |
|---|---|---|
| K1 | Pages were produced by 30 Python builder scripts (`tools/hks/builders/build_*.py` + `hks_lib.py`, `forms.py`, `hk_data.py`, `hk_board.py`, `relink.py` …). Running a builder overwrote the page, so hand edits were unsafe. | **Fixed** – builders, data model and room dataset moved to `../live screens_ARCHIVE/hk-builders/`. The HTML in the screen folders is now the source of truth, as for every other module. |
| K2 | The same CSS block (wide fields, “Needs approval” tag, notes, inline ranges, pending banner, saved-row highlight) was copied into 12 screen stylesheets; the 22 unbuilt HK screens each carried an identical “coming next” stylesheet. | **Fixed** – one module stylesheet `css/aviv/housekeeping.css`, linked on all 49 pages after `fds.css`; the copies were removed (unbuilt screens keep a one-line comment file). |
| K3 | 895 HTML lines longer than 400 characters; the longest was 301,550 characters (QR labels). | **Fixed** – lines broken before block-level tags; ~250 remain over 400 characters, almost all SVG path data of the sample QR codes (longest ≈ 4,100). |
| K4 | `tools/hks/checks.py` had a syntax error (a line break inside a regular expression), compared the sidebar without allowing for the open module group, and reported anchors in pages that are still stubs. | **Fixed** – now `tools/check-housekeeping.py`; finds `docs/` in the project or beside it; 0 problems. |
| K5 | Comments, ids, labels, `<title>`, one `<h1>`, no `<script>` / `on…=` / `javascript:`. | Healthy – 0 duplicate ids, 6,867 controls all labelled, landmark comments present. |
| K6 | 245 inline `style="…"` attributes (bar widths, ring percentages, grid columns). | Open – they carry data values (a percentage per row); acceptable for static pages. |

## Evidence

| Check | Result |
|---|---|
| Layout of every element on all 49 pages, before vs after (headless Chrome, 1440 px: tag, display, box, colour, background, font size) | **49 / 49 identical** |
| `python tools/check-links.py` | 0 broken |
| `python tools/check-housekeeping.py` | 0 problems |
| Console sweep of every page in headless Chrome | clean (My Profile password fields got `autocomplete` hints) |

## Design round after the audit (user request 2026-10-28)

Visible changes made on purpose afterwards (not part of the “nothing changes” audit): setup homes FDS-01 / HKS-01 in the RSS-01 layout
(`css/aviv/setup-home.css`), new callout design for banners / warning lists / go-live checks (end of `css/aviv/aviv.css`),
even column spacing for tables that fit (`.dt--hug`, 2,469 tables, end of `aviv.css`), settings sections with a title rail
(end of `css/aviv/fds.css`), night-audit journey (end of `css/aviv/fd.css`), and redesigned RS-20, RS-23, FD-18 (Open shift) and HK-01.

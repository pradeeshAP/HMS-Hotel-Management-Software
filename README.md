# Aviv PMS – Reservation, Front Desk and Setup (frontend)

Hotel Property Management System for **The Aviv Kochi** (Bristow Road, Willingdon Island, Kochi).
Plain HTML, CSS and JavaScript – no frameworks, no npm, no build step, no backend.
Every screen is a static page with sample data written into it; a handful of older screens (login, search,
setup home) run on a mock service layer that keeps its data in the browser.

## Run it

1. Open this folder in VS Code and start the **Live Server** extension ("Go Live") → <http://localhost:5500>.
2. Open pages through the server, not by double-clicking – ES modules and absolute links need `http://`.
   No Live Server? Any static server works: `python -m http.server 5500` in this folder.
3. Start at <http://localhost:5500/common/cm-06-home-launcher/> (module launcher) or `/common/cm-01-login/` (sign in).

## Project layout

```
index.html                 entry point – sends you to the sign-in page or your home screen
common/                    shared screens: login, search, address book, help, profile, launcher
reservation/               Reservation module (RS-01 … RS-23)
setup/                     Reservation Setup (RSS-01 … RSS-26)
front-desk/                Front Desk (FD-01 … FD-38, printable outputs FD-O01 …)
front-desk-setup/          Front Desk Setup (FDS-01 … FDS-29, outputs FDS-O01 …)
dev-tools/                 developer pages: panel, component gallery, tests, verification, site map
css/aviv/                  the Aviv One design system – styles shared by all screens
js/                        scripts of the mock-service screens (core, components, domain, services, tests)
assets/                    fonts, icon sprite, illustrations
docs/                      specifications, trackers, API contract, design notes
tools/                     small maintenance scripts (see tools/README.md)
```

### One folder per screen

Every screen has its own folder, named after its code and title, holding the page and its styles:

```
front-desk/fd-03-check-in/
├─ index.html                      the screen itself (step 1)
├─ fd-03-check-in.css              styles used only by this screen
├─ step-2-id-documents.html        the other steps / tabs of the same screen …
├─ step-2-id-documents.css         … each with its own stylesheet when it needs one
└─ …
```

* The folder URL is the screen URL: `/front-desk/fd-03-check-in/`. Tabs and steps are files inside the folder:
  `/front-desk/fd-03-check-in/step-2-id-documents.html`.
* Styles shared by every screen live in `css/aviv/` (`aviv.css` plus one file per module: `reservation.css`,
  `setup.css`, `fd.css`, `fds.css`, and `print.css`). A screen's own stylesheet is linked **after** them, so it can refine them.
* Screens that run JavaScript keep their script next to the page (`cm-02-search.js`, `rss-01-setup-home-checklist.js` …).

## Handy pages

| Page | What it is |
|---|---|
| `/dev-tools/welcome/` | Landing page with links to the tools below |
| `/dev-tools/dev-panel/` | Developer panel – reset demo data, business date, role switch, simulated processes |
| `/dev-tools/tests/` | In-browser unit tests |
| `/dev-tools/verify/?all=1` | Screen verification harness |
| `/dev-tools/design-gallery/` | Component gallery |
| `/dev-tools/site-map/` | Every screen with its code |

## Checks

```bash
python tools/check-links.py      # every link, stylesheet and script in every page must point at a real file
```

## Working on the code

* Project rules for contributors and Claude sessions: [`CLAUDE.md`](CLAUDE.md).
* Where the build stands and what is next: [`docs/HANDOFF.md`](docs/HANDOFF.md) and [`docs/FD_HANDOFF.md`](docs/FD_HANDOFF.md).
* The code audit and the 2026-10-28 restructuring: [`docs/CODE_AUDIT.md`](docs/CODE_AUDIT.md).

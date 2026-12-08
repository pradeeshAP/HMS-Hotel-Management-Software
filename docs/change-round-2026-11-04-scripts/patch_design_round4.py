"""Design round 4 (user's 11 screenshots, 2026-11-04).
Phone rules go to the end of css/aviv/responsive.css, the new tab look to css/aviv/refresh.css,
everything else to the screen's own files. Guard: stops when the marker is already there."""
import re
from pathlib import Path

ROOT = Path(r"D:\PMS (OR) HMS\live screens")
MARK = "Phone round 4"


def rd(rel):
    return open(ROOT / rel, encoding="utf-8", newline="").read()


def wr(rel, text):
    with open(ROOT / rel, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def sub_block(rel, old, new):
    s = rd(rel)
    if old not in s:
        raise SystemExit(f"not found in {rel}: {old[:60]}")
    wr(rel, s.replace(old, new, 1))


if MARK in rd("css/aviv/responsive.css"):
    raise SystemExit("already patched")

# ── Background grids ──
sub_block("css/aviv/housekeeping.css",
          "    linear-gradient(rgb(255 255 255 / 0.04) 1px, transparent 1px) 0 0 / 18px 18px,\n"
          "    linear-gradient(90deg, rgb(255 255 255 / 0.04) 1px, transparent 1px) 0 0 / 18px 18px,\n", "")
sub_block("housekeeping/hk-02-room-status-board/hk-02-room-status-board.css",
          "    linear-gradient(rgb(var(--deep-rgb, 14 26 43) / 0.04) 1px, transparent 1px) 0 0 / 24px 24px,\n"
          "    linear-gradient(90deg, rgb(var(--deep-rgb, 14 26 43) / 0.04) 1px, transparent 1px) 0 0 / 24px 24px,\n", "")
sub_block("housekeeping-setup/hks-16-floor-plans/hks-16-floor-plans.css",
          "  background-image: linear-gradient(var(--line-2) 1px, transparent 1px), linear-gradient(90deg, var(--line-2) 1px, transparent 1px);\n"
          "  background-size: 24px 24px;\n", "")
sub_block("engineering-setup/mts-01-engineering-setup-home/mts-01-engineering-setup-home.css",
          "    repeating-linear-gradient(0deg, var(--hx-art) 0 1px, transparent 1px 12px),\n"
          "    repeating-linear-gradient(90deg, var(--hx-art) 0 1px, transparent 1px 12px),\n", "")
sub_block("linen-and-amenities-setup/lns-01-linen-and-amenities-setup-home/lns-01-linen-and-amenities-setup-home.css",
          "    repeating-linear-gradient(0deg, var(--hx-art) 0 1px, transparent 1px 16px),\n"
          "    repeating-linear-gradient(90deg, var(--hx-art) 0 1px, transparent 1px 16px),\n", "")
sub_block("lost-and-found-setup/lfs-01-lost-and-found-setup-home/lfs-01-lost-and-found-setup-home.css",
          "    radial-gradient(var(--hx-art) 1px, transparent 1.4px) 0 0 / 18px 18px,\n", "")
sub_block("minibar-setup/mbs-01-minibar-setup-home/mbs-01-minibar-setup-home.css",
          "    radial-gradient(var(--hx-art) 1.6px, transparent 2px) 0 0 / 22px 22px,\n", "")
sub_block("restaurant-pos-setup/rts-01-pos-setup-home/rts-01-pos-setup-home.css",
          "    repeating-conic-gradient(var(--hx-art) 0 25%, transparent 0 50%) 0 0 / 22px 22px,\n", "")
sub_block("front-desk-setup/fds-01-front-desk-setup-home/fds-01-front-desk-setup-home.css",
          "    repeating-linear-gradient(135deg, var(--hx-art) 0 1px, transparent 1px 14px),\n", "")

# ── IN-05: the picked tab uses the shared look ──
sub_block("integrations/in-05-message-log/in-05-message-log.css",
          "  background: var(--em-50);\n  color: var(--em-800);\n  box-shadow: inset 0 -2px 0 var(--em-600);\n",
          "  background: var(--hv-on-bg);\n  color: var(--hv-on-ink);\n  box-shadow: var(--hv-on-sh);\n"
          "  --hv-b-bg: var(--hv-on-b-bg);\n  --hv-b-ink: var(--hv-on-b-ink);\n")

# ── IN-03: Show button lines up with the fields, the hint no longer pushes the row ──
sub_block("integrations/in-03-code-mappings/in-03-code-mappings.css",
          ".in-sel {\n  display: flex;\n  flex-wrap: wrap;\n  gap: 12px;\n  align-items: end;\n}\n",
          ".in-sel {\n  display: grid;\n  grid-template-columns: repeat(2, minmax(0, 320px)) auto;\n  justify-content: start;\n  align-items: start;\n  gap: 12px;\n}\n\n"
          ".in-sel > .btn {\n  margin-top: 24px;\n  height: 42px;\n}\n\n"
          "@media (max-width: 760px) {\n  .in-sel {\n    grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);\n  }\n\n"
          "  .in-sel > .btn {\n    grid-column: 1 / -1;\n    justify-self: end;\n    margin-top: 0;\n  }\n}\n")

# ── RS-25 / RS-26: search sits with the filter, room numbers use the shared room chip ──
for rel in ("reservation/rs-25-room-allocation/index.html", "reservation/rs-26-expected-arrivals/index.html",
            "reservation/rs-27-pick-up-performance/index.html"):
    s = rd(rel)
    m = re.search(r'(<div class="page-header__filters">)(<div class="hsearch">.*?</label></div>)(<div class="hctl">)', s, re.S)
    if m:
        s = s[:m.start()] + m.group(1) + m.group(3) + m.group(2) + s[m.end():]
    s = s.replace('class="arl-rms"', 'class="arl-rms fd-rms"')
    wr(rel, s)

# ── RS-04: today no longer draws two lines through the card ──
css = "reservation/rs-04-availability-and-rate-search/rs-04-availability-and-rate-search.css"
wr(css, rd(css).rstrip() + """

/* Phone: three days per row, today is a soft tile instead of the laptop column lines */
@media (max-width: 760px) {
  .app__content table.avc-t[data-mc][data-mc] > tbody > tr > td {
    flex: 1 1 calc(33.33% - 10px);
    padding: 6px 4px;
    border-radius: 10px;
    box-shadow: none;
    background: none;
  }

  .app__content table.avc-t[data-mc][data-mc] > tbody > tr > td.is-today {
    background: var(--em-50);
    box-shadow: inset 0 0 0 1px var(--em-100);
    color: var(--em-800);
  }

  .app__content table.avc-t[data-mc][data-mc] > tbody > tr > td.is-today::before {
    color: var(--em-700);
  }

  .app__content table.avc-t[data-mc][data-mc] > tbody > tr > td.is-flag {
    color: var(--st-cancelled);
  }

  .app__content table.avc-t[data-mc][data-mc] > tbody > tr > th {
    box-shadow: none;
    background: none;
  }

  .app__content table.avc-t tr.avc-g > th {
    text-align: left;
  }
}
""")

# ── Shared: tabs as separate tiles; the assign link ──
wr("css/aviv/refresh.css", rd("css/aviv/refresh.css").rstrip() + """

/* ───────── Tabs as separate tiles (design round 2026-11-04) ─────────
   No grey track: each tab is its own white tile that shares the width, label and count centred.
   The picked tab is filled in the brand colour with a brass count. Step bars and audit tabs keep their own look. */
.hv,
.pq-tabs,
.stabs:not(.stabs--steps) > .stabs__list,
.ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list {
  flex-wrap: wrap;
  gap: 8px;
  padding: 0;
  border: 0;
  border-radius: 0;
  background: none;
  box-shadow: none;
}

.hv__g {
  gap: 8px;
  padding: 0;
  border-radius: 0;
  background: none;
  box-shadow: none;
}

.hv__v,
.pq-tabs__t,
.stabs:not(.stabs--steps) > .stabs__list label,
.ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list > :is(a, span) {
  flex: 1 1 auto;
  justify-content: center;
  gap: 8px;
  height: 42px;
  min-height: 42px;
  padding: 0 14px;
  border: 0;
  border-radius: 12px;
  background: var(--surface);
  box-shadow: inset 0 0 0 1px var(--line), 0 1px 2px rgb(16 24 40 / 0.04);
  color: var(--ink-2);
  font-size: 13px;
  font-weight: 600;
  transition: background 160ms ease-out, box-shadow 160ms ease-out, color 160ms ease-out, transform 160ms ease-out;
}

.hv__v:hover,
.pq-tabs__t:hover,
.stabs:not(.stabs--steps) > .stabs__list label:hover,
.ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list > a:hover {
  background: var(--surface);
  box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--em-600) 45%, var(--line)), 0 6px 14px -10px var(--em-800);
  color: var(--ink);
  transform: translateY(-1px);
}

.ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list > a[aria-current="page"] {
  background: linear-gradient(180deg, var(--em-600), var(--em-800));
  box-shadow: 0 10px 18px -12px var(--em-800), inset 0 1px 0 rgb(255 255 255 / 0.18);
  color: #fff;
}

.ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list > a[aria-current="page"]::after {
  display: none;
}

.ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list > a[aria-current="page"] .ltabs__n {
  background: var(--br-300);
  color: var(--em-950);
}

.ltabs:not(.ltabs--steps, .ltabs--audit):has(> .ltabs__end) {
  align-items: center;
}

.ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__end {
  padding-bottom: 0;
}

/* Room still to give: a dashed pill. Given: the room chip with a quiet Change link beside it */
.arl-assign {
  gap: 5px;
  height: 30px;
  padding: 0 12px;
  border: 1px dashed color-mix(in srgb, var(--em-600) 45%, var(--line-strong));
  border-radius: 999px;
  background: color-mix(in srgb, var(--em-50) 60%, transparent);
  box-shadow: none;
  font-size: 12.5px;
  white-space: nowrap;
}

.arl-assign:hover {
  border-style: solid;
  background: var(--em-50);
}

.arl-rms:has(+ .arl-assign) {
  display: inline-flex;
  vertical-align: middle;
}

.arl-assign.ra-chg {
  height: 30px;
  margin-left: 6px;
  padding: 0 4px;
  border: 0;
  background: none;
  color: var(--ink-3);
  font-size: 12px;
  font-weight: 600;
  vertical-align: middle;
}

.arl-assign.ra-chg:hover {
  background: none;
  color: var(--em-700);
  text-decoration: underline;
  text-underline-offset: 2px;
}
""")

# ── Phone rules ──
wr("css/aviv/responsive.css", rd("css/aviv/responsive.css").rstrip() + """

/* ───────── Phone round 4 (user's screenshots 2026-11-04) ───────── */
@media (max-width: 760px) {
  /* Cards: contents centred; a value left alone on its line takes the whole line. :where keeps display at zero weight. */
  :where(.app__content table[data-mc]:not([data-mc="grid"]) > :is(tbody, tfoot) > tr) {
    display: flex;
  }

  .app__content table[data-mc][data-mc]:not([data-mc="grid"]) > :is(tbody, tfoot) > tr {
    flex-wrap: wrap;
    align-items: flex-start;
    justify-content: center;
  }

  .app__content table[data-mc][data-mc]:not([data-mc="grid"]) > :is(tbody, tfoot) > tr > :is(td, th) {
    flex: 1 1 calc(50% - 7px);
  }

  .app__content table[data-mc][data-mc]:not([data-mc="grid"]) > :is(tbody, tfoot) > tr > :is([data-t], [data-s], [data-a], [data-w], [colspan]) {
    flex-basis: 100%;
  }

  .app__content table[data-mc][data-mc] > :is(tbody, tfoot) > tr > :is(td, th) {
    text-align: center;
  }

  .app__content table[data-mc] > :is(tbody, tfoot) > tr > :is(td, th) > * {
    justify-content: center;
  }

  .app__content table[data-mc] > :is(tbody, tfoot) > tr > :is(td, th) > .stack {
    align-items: center;
  }

  .app__content table[data-mc][data-mc] > :is(tbody, tfoot) > tr > [data-t] {
    justify-content: center;
    padding-inline: 0;
  }

  .app__content table[data-mc][data-mc] > :is(tbody, tfoot) > tr:has(> [data-sel]) > [data-t] {
    padding-inline: 34px;
  }

  .app__content table[data-mc][data-mc] > :is(tbody, tfoot) > tr > [data-s] {
    justify-self: center;
  }

  /* group headings stay at the left */
  .app__content table[data-mc][data-mc] > tbody > tr:not(:has(> :not([data-t], [data-e]))) > [data-t],
  .app__content table[data-mc][data-mc] > tbody > tr > [colspan]:only-child {
    justify-content: flex-start;
    text-align: left;
  }

  /* Footer: small buttons in the middle; with "More details" they sit left and the pill on the same line */
  .app__content table[data-mc][data-mc] > :is(tbody, tfoot) > tr > [data-a] {
    display: flex;
    justify-content: center;
  }

  .app__content table[data-mc][data-mc] > :is(tbody, tfoot) > tr > [data-a] > :is(.row, .stack, .lg-acts, .fd-row-acts, .row-acts) {
    flex: 0 1 auto;
    flex-direction: row;
    justify-content: center;
    width: auto;
  }

  .app__content table[data-mc][data-mc] > tbody > tr:has(.mc-more) > [data-a] {
    justify-content: flex-start;
  }

  .app__content table[data-mc][data-mc] > tbody > tr:has(.mc-more) > [data-a] > * {
    justify-content: flex-start;
  }

  .app__content table[data-mc][data-mc] > tbody > tr:has(.mc-more) > [data-a] :is(.btn, button) {
    width: auto;
    flex: 0 1 auto;
  }

  .app__content table[data-mc][data-mc] > tbody > tr:has(.mc-more):not(:has(> [data-a])) .mc-more {
    right: auto;
    left: 50%;
    transform: translateX(-50%);
  }

  /* Figure tiles: icon, label and figure centred */
  .st-tile {
    grid-template-columns: auto minmax(0, auto);
    justify-content: center;
    text-align: center;
  }

  .st-tile__v {
    justify-content: center;
  }

  /* Header: search, filter and every button on one line. Secondary buttons with an icon show the icon only. */
  .page-header .page-header__row:has(> .page-header__actions > :nth-child(3)) > .page-header__actions > :is(.btn, a, button):not(.btn--primary):has(> .icon) {
    flex: 0 0 42px;
    width: 42px;
    min-width: 42px;
    height: 42px;
    min-height: 42px;
    padding: 0;
    gap: 0;
    justify-content: center;
    font-size: 0;
  }

  .page-header .page-header__row:has(> .page-header__actions > :nth-child(3)):not(:has(.hsearch:focus-within, .hsearch__input:not(:placeholder-shown))):not(:has(> .page-header__actions > :is(.btn, a, button):not(.btn--primary, .ph-ic):not(:has(> .icon)))):not(:has(> .page-header__actions > :is(details, .menu))) > .page-header__actions {
    grid-column: 3 / -1;
    grid-row: 2;
    flex-wrap: nowrap;
    justify-content: flex-end;
    min-width: 0;
  }

  .page-header .page-header__row:not(:has(.hsearch)):has(> .page-header__actions > :nth-child(3)):not(:has(> .page-header__actions > :is(.btn, a, button):not(.btn--primary, .ph-ic):not(:has(> .icon)))):not(:has(> .page-header__actions > :is(details, .menu))) > .page-header__actions {
    grid-column: 2 / -1;
  }

  .page-header .page-header__row:not(:has(.hsearch, .hfilter__btn)):has(> .page-header__actions > :nth-child(3)):not(:has(> .page-header__actions > :is(.btn, a, button):not(.btn--primary, .ph-ic):not(:has(> .icon)))):not(:has(> .page-header__actions > :is(details, .menu))) > .page-header__actions {
    grid-column: 1 / -1;
  }

  .page-header .page-header__row:has(> .page-header__actions > :nth-child(3)) > .page-header__actions > .btn--primary {
    flex: 1 1 auto;
    min-width: 0;
    overflow: hidden;
    white-space: nowrap;
    text-overflow: ellipsis;
  }

  /* Option tiles: two or three options share one row */
  #main .fd-fieldset > .fd-multi:has(> .check:nth-child(2):last-of-type) {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  #main .fd-fieldset > .fd-multi:has(> .check:nth-child(3):last-of-type) {
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 6px;
  }

  #main .fd-fieldset > .fd-multi:has(> .check:nth-child(3):last-of-type) > .check {
    gap: 6px;
    padding: 8px;
    font-size: 12.5px;
  }

  /* Tabs: tiles without a tray. Three share a row, otherwise two per row and an odd last one across. */
  .ltabs:not(.ltabs--steps, .ltabs--audit),
  .ltabs:not(.ltabs--steps, .ltabs--audit):has(> .ltabs__end) {
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
  }

  .ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list,
  .stabs:not(.stabs--steps) > .stabs__list,
  .hv {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px;
    padding: 0;
    background: none;
    box-shadow: none;
  }

  .ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list:has(> :nth-child(3):last-child),
  .stabs:not(.stabs--steps) > .stabs__list:has(> label:nth-child(3):last-child),
  .hv:has(> :is(a, label):nth-of-type(3):last-of-type) {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }

  .ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list > :last-child:nth-child(2n + 5),
  .stabs:not(.stabs--steps) > .stabs__list > label:last-child:nth-child(2n + 5),
  .hv > :is(a, label):last-of-type:nth-of-type(2n + 5) {
    grid-column: 1 / -1;
  }

  .ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list > :is(a, span),
  .stabs:not(.stabs--steps) > .stabs__list label,
  .hv > :is(a, label) {
    justify-content: center;
    height: auto;
    min-height: 42px;
    padding: 6px 8px;
    text-align: center;
  }

  .ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__list > a[aria-current="page"] {
    background: linear-gradient(180deg, var(--em-600), var(--em-800));
    box-shadow: 0 10px 18px -12px var(--em-800), inset 0 1px 0 rgb(255 255 255 / 0.18);
  }

  .ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__end {
    justify-content: flex-end;
  }

  .ltabs:not(.ltabs--steps, .ltabs--audit) > .ltabs__end > * {
    flex: 0 1 auto;
  }
}
""")
print("done")

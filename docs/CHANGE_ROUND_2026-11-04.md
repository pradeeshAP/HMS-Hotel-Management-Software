# Change round 2026-11-04 – hand-off for the next Claude Code session

> **Start here.** Read this file, then `CLAUDE.md`, then see **section 3a (still open)**. Sections 1–3 say what is finished.
> Project: Aviv PMS (The Aviv Kochi), plain HTML + CSS (no JS in new screens), pages edited by hand, one folder per screen. Demo business date is **Thu 22 Oct 2026** (the user's sample PDFs show 02 Nov 2026 – keep the project's date).

## 0. What the user asked for (their words, grouped)
1. New **Room Allocation** screen (pre-arrival allocation) modelled on their Innkey screenshot: filters (Agent/Corporate, Room type, Nights, Guest class, Room allocation, Allocation remarks, Guest preferences, Last room no.), columns (Booking no, Guest, Room type, Room no, FO status, ETA, Departure, Tariff, Adult, Child, Rate plan, Repeat guest, Guest class, Agent/Corporate …), bottom buttons (Allocate, Un-allocate, Swap, Reservation, Guest Profile, Advance, Reg. Card, Check-in), search box. Add any missing fields.
2. **Reports tab under Reservations**, date range past/present/future: Availability Chart, Cancellation, Agent Detail, Out of Order rooms, Out of Service rooms, Occupancy Status, No-show (their PDFs are samples – take the contents, add what is missing). **Separate sections**: Pick-up performance, Expected arrival list, Room allocation.
3. After sign-in the opening page needs **no information** – blank or a creative premium page with the menu sections; this choice is a **hotel-setup option**.
4. Hotel setup: **rate grid** at hotel creation; **Channel Manager connectivity** supplying rates to OTAs; rates for individual agents/corporates/direct set on the company (Sales / Corporate screen); company name → **generated company code**; company rates must show when a booking is made in that company's name, with an option for a **further discount** in special cases.
5. Every **Export** gets a **filter** (date range, arrivals, departures, bookings made in a period, agent/corporate …).
6. Remove **"Open counter"** from the top bar; remove the **"+ New"** button (image: ⌘ + "+ New") from Reservation Setup screens.
7. **In-house / checked-in bookings can be extended or modified**; extended dates take the rate loaded for that day, with an option to discount. Multi-night stays pick the rate of each date; the confirmation lists **day-wise rates + total**.
8. **Max 5 rooms per normal booking**; a 6th room converts the booking to a **group**. Group booking: all room categories, **manual price per room**, single/double/triple × meal plans, **different meal plan on each day**, the picked plan/rate is what is billed; rates editable when modifying the group.
9. **Waitlist / over-booking is optional** (hotel setting). When no room is free: reservation person confirms the over-booking → approval by Sales Manager / FOM / GM per hierarchy.
10. Corporate screen: upload rates for **all rooms, all meal plans, SGL/DBL/TPL**; create rates for **date ranges (Summer, Winter, High peak)**; add any other useful fields.
11. Check **responsive** on every changed screen; nothing may break.

## 1. DONE (verified in the browser unless noted)

| # | Change | Where |
|---|---|---|
| 1 | "Open · Counter 1" link removed from the top bar on **all 1,702 pages**; "+ New" button and its pop-up removed on the **25 Reservation Setup pages** (`setup/`). Only "+ New" was removed on setup (⌘ is the search shortcut hint – left alone). | `tools/remove-topbar-items.py` (re-runnable) |
| 2 | **CM-06 Home launcher** (later replaced by a full-page hotel scene, see BUILD_LOG "Home launcher scene") rebuilt as a figure-free welcome page: gold/green hero with greeting, 6 sections of module tiles (no counts), no "recently used", no support card. | `common/cm-06-home-launcher/` (page + CSS `hm-*`) |
| 3 | **Start-page option** (Welcome / Blank / Reservation dashboard / Last screen) in **RSS-02 → Operations tab** (card RSS-02-92). | `setup/rss-02-hotel-details/` |
| 4 | **RSS-02 new tab "Rates & distribution"** (10th tab): rate grid (occupancies, meal plans, extra bed, child rule, weekend uplift, rounding, season factors Summer/Monsoon/Winter/High peak, rack grid 4 types × 4 plans × SGL/DBL/TPL) and **Channel manager** card (provider, property ID, sync mode, switches, channel table incl. Booking.com, Expedia, MMT/Goibibo, Agoda, Cleartrip, Aviv web/app, corporate booking page). | RSS-02 |
| 5 | **Sidebar**: new items *Expected Arrivals* (RS-26), *Room Allocation* (RS-25) after "Reservations", *Pick-up Performance* (RS-27) before "Reports" – on every page. | `tools/add-reservation-nav.py` (idempotent) |
| 6 | **RS-25 Room Allocation** (new): list with the Innkey columns plus Arrival, Nights, Meal, Preferences, Allocation remarks, Last room, Advance, Source, Allocated by; filters work with CSS `:has()`; column switches; bottom action bar (enabled when a row is ticked); sheets: Allocate (room tiles by type, same-type vs upgrade), Swap, Un-allocate, Auto-allocate, Export (with filters). | `reservation/rs-25-room-allocation/` |
| 7 | **RS-26 Expected Arrivals** (new): any date range, 21 bookings over 22–25 Oct, filters (day, status, room type, agent, class, allocation, meal, source), summary by room type/status, Print and Export pop-ups with filters. | `reservation/rs-26-expected-arrivals/` |
| 8 | **RS-27 Pick-up Performance** (new): tiles; tabs By stay date / room type / source-channel / agent-corporate / Booking pace; pick-up window (24 h, 7 days, 30 days, snapshot), compare with last year/budget/forecast; Save-snapshot and Export pop-ups. Numbers are internally consistent (629 room nights on the books, +39 in 24 h, +130 in 7 days). | `reservation/rs-27-pick-up-performance/` |
| 9 | **RS-21 Reports**: new sheets RS-R23 Availability chart, RS-R24 Agent/company detail, RS-R25 Out of order, RS-R26 Out of service, RS-R27 Occupancy status; RS-R10 Cancellation and RS-R11 No-show rebuilt with **all columns of the hotel's own reports + summary by room type**; period lists now include Tomorrow / Next 7 days / Next 30 days / Next month in every sheet; strip linking the three separate sections; tab counts 27/8/6. | `reservation/rs-21-reservation-reports/` |
| 10 | **RS-19 Corporate** (30 accounts): **company code** generated from the name (e.g. MSE, CMS, PIS) shown in hero, Details, list (new columns Code / Rate group / Sales person) and in the New-account form (rule explained); Details gets Business source, Market segment, Rate group, Sales person; **Rates tab replaced** by a seasonal **rate grid** (Summer, Monsoon, Winter, High peak with date ranges, factor %, 16 rows = 4 room types × EP/CP/MAP/AP, inputs for SGL/DBL/TPL, extra adult, child), Upload-rates sheet (`#RS-19-upload`), "extra discount at booking up to 5 %" rule card; New-account form got Company code, Classification, seasons table, upload block, extra-discount fields. | `reservation/rs-19-company-travel-agent-account/` |
| 11 | **RS-05 New Reservation** (all 17 variants): *Company / travel agent* is now a select (code · name); choosing one shows **"Contract rates applied"** (rates by room type SGL/DBL/TPL for the stay's season) with **extra discount % + reason**; tab *Rooms & rates* gets **"Rate for each night"** table (season, meal, rate, GST, total) and the daily-breakdown sheet (RS-05c) got Season / Meal / Rate-from / override / discount columns + total; "Rooms in this booking: n of 5 · convert to a group"; global sheets `#RS-05-togroup` (convert to group) and `#RS-05-nort` (no room → over-booking confirm → approval route). | `reservation/rs-05-new-reservation/` |
| 12 | **Export filters**: Export button opens a filter pop-up (`<CODE>-export`) on RS-06, RSS-04, RSS-08, FD-16, FD-37 and 11 FDS pages (+ RS-25/26/27). RS-06 has: what to export (all/arrivals/departures/in-house/bookings made/cancellations/no-shows), dates apply to, from/to, status, agent/corporate, source, room type, meal plan, booked by, columns, format. | `tools/add-export-options.py` (CONFIG dict at the top) |
| 13 | **RSS-11**: card "Over-booking and waitlist" (optional switches, cap, hours, reservation person confirms, approval route Reservation person → Sales Manager → FOM → GM). **RSS-14**: card with max rooms per booking (5) + auto-group, group rates/meal plan per day, **pre-arrival allocation** settings, **extension rules** (rate for extra nights = rate loaded for each date, discount limit, show day-wise rate). | `setup/rss-11-…`, `setup/rss-14-…` |
| 14 | **RS-14 Group** (3 groups + New-group sheet): new tab **"Rates & meals"** (3rd tab): group rate grid for every room category × EP/CP/MAP/AP × SGL/DBL/TPL, **meal plan for each day** table, **price for each room** table, "billing follows the confirmation" note; Room-block grid now lists all 4 categories; New-group sheet has a "Rooms and rates" section. **Script ran OK but NOT yet looked at in the browser.** | `reservation/rs-14-group-reservation/` |

Helper scripts used this round are copied to `docs/change-round-2026-11-04-scripts/` (`rskit.py` = page kit; `patch_*.py` = one-shot patches with an "already patched" guard; `build_rs25/26/27.py` regenerate those pages). Their paths inside point at a temporary scratch folder – adjust `sys.path.insert(...)` before re-running. **The HTML in the project is the source of truth; do not re-run a patch over pages edited afterwards.**

## 2. Gotchas learnt
- Pages are static: filters/tabs/pop-ups use CSS `:has()`, radio tabs and `:target` modals. Per-record variants (`.variant v-<id>`) are shown by `:target` rules in the page CSS.
- After adding/editing a listing table run `python tools/add-table-sort.py <page> [--refresh]` then `python tools/add-mobile-cards.py <page> [--refresh]`. Summary/total tables get `data-nosort`.
- `field__suffix` has **no CSS** (a "%" after an input wraps below) – put the unit in the label instead.
- New pages were cloned from the RS-24 shell (sidebar + top bar + help box) – new pages already link `responsive.css` and the theme scripts. Run `python tools/add-theme.py` and `python tools/add-responsive.py` anyway after adding pages.
- Preview server: `.claude/launch.json` config `aviv-static-2` (port 5510) was used because 5501 was busy.
- Rate model used for all new grids: `rack(type, plan, occ) = (BAR_CP_single − 799) + 1500·(occ−1) + meal_pp(plan)·occ` with meal_pp EP 0 / CP 799 / MAP 1,899 / AP 2,849; BAR_CP_single GDLX 7,999 · PDLX 8,499 · DLXS 15,999 · PRMS 24,000; seasons Summer ×0.90 (1 Apr–30 Jun), Monsoon ×0.80 (1 Jul–30 Sep), Winter ×1.00 (1 Oct–20 Dec, 11 Jan–31 Mar), High peak ×1.35 (21 Dec–10 Jan). Account rate = rack × season × (1 − account discount %). This rack grid is a bit above the older "BAR ₹8,799 for 2 guests" figure on RS-05 – harmless demo data, but unify if the user complains.

## 3. Finished in the second session (same day)

| # | Change | Where |
|---|---|---|
| 15 | **In-house bookings can be extended or changed** (all 50). Chips +1 / +2 / +3 / +4 nights / Another date drive the table with CSS `:has()`. Each extra night shows season, rate plan, loaded rate, discount %, own price, GST and total. Rates, rooms and money are read from RS-07; Fri / Sat +10 %. Room availability is worked out from the other bookings. Guests, meal plan, room move (FD-09) and shorten stay are on the same page. | `reservation/rs-08-modify-reservation/`, button "Extend or modify" on RS-07 |
| 16 | **Day-wise rates on confirmations**: 121 documents on 114 bookings; add-ons or discounts shown on their own line so the document ties to the booking total. | `reservation/rs-11-confirmation-and-voucher/` |
| 17 | **Group confirmation pop-up** with the rate of each day's meal plan. | RS-14 (`#RS-14-conf-GRP-nnnn`) |
| 18 | **Waitlist optional**: banner, approval route, Approval column. | `reservation/rs-16-waitlist/` |
| 19 | **Sign-in lands on CM-06** for every role (also `homeFor` and the root page). | `cm-01-login.js`, `js/core/shell.js`, `js/pages/index.js` |
| 20 | RS-19 "Visible on" row; RS-25/26/27 in the registry; build log, tracker, hand-off; dead booking links removed on RS-21, 24, 25, 26; RS-04 report link fixed; RS-25 tile fixed on tablet. | various |

Scripts: `patch_rs08.py`, `patch_rs08b.py`, `patch_rs11.py`, `patch_rs11b.py`, `patch_rs16.py`, `patch_rs14b_login.py`, `patch_finish.py` (one-shot, already applied).

## 3a. Still open
- **Start-page option is not wired to sign-in**: sign-in always opens the Welcome page, because RSS-02 is a static page and its choice is not stored. The option needs the backend.
- **Static totals**: changing a discount or own price on RS-08 does not recalculate; the chips do change rows and totals.
- **FD-10 Extend / Shorten Stay** still prices every extra night at one flat rate, while RS-08 uses the rate of each date.
- **RS-09**: 57 links point at bookings or guest profiles with no record on the target page (`python tools/check-anchors.py reservation`). Not caused by this round.
- **Export filters on other modules**: about 680 files elsewhere still have the plain Export button. Waiting for the user's decision.

## 4. Files changed this round (for review / commit)
`tools/remove-topbar-items.py`, `tools/add-reservation-nav.py`, `tools/add-export-options.py` (new); every `*.html` with a sidebar (nav items; top bar); `common/cm-06-home-launcher/*`; `reservation/rs-05…`, `rs-06…`, `rs-14…`, `rs-19…`, `rs-21…` (+ their CSS); new `reservation/rs-25-room-allocation/`, `rs-26-expected-arrivals/`, `rs-27-pick-up-performance/`; `setup/rss-02…`, `rss-04…`, `rss-08…`, `rss-11…`, `rss-14…`; `front-desk/fd-16…`, `fd-37…`; 11 `front-desk-setup/fds-*` pages (export pop-up); `docs/change-round-2026-11-04-scripts/`. Second session also: `rs-07…`, `rs-08…`, `rs-11…`, `rs-16…`, `rs-24…`, `rs-25…`, `rs-26…`, `rs-04…`, `common/cm-01-login/cm-01-login.js`, `js/core/shell.js`, `js/core/screens.js`, `js/pages/index.js`. Nothing is committed yet.

Note: `tools/remove-topbar-items.py` and `tools/add-reservation-nav.py` were retired after this round; they are now in `../live screens_ARCHIVE/tools-retired-2026-11-04/` (see `tools/README.md`).

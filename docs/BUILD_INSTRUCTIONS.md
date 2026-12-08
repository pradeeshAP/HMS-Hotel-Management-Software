# Aviv PMS – Reservation Setup & Reservation: Build Instructions for Claude

> **Give this whole file to Claude Code** in an empty project folder (VS Code), with the documents listed in Part B in a `docs/` folder. Claude builds the screens **one by one**, verifies each one fully in Google Chrome, and moves on only when the current screen passes every check.

## Part A – How you must work (read first, follow exactly)

You are building the **frontend UI only** of a hotel PMS for **The Aviv Kochi**, using **only HTML, CSS and JavaScript** (no frameworks, no libraries, no npm, no build step, no backend). Scope: **Reservation Setup (RSS)** and **Reservation (RS)** screens, plus the shared **Common (CM)** screens (login, search, common pop-ups). Front Desk is **not** in scope.

### A1. Start-up (do once)
1. Save **Part B** of this file as `CLAUDE.md` in the project root (so the rules stay with you in every session) and save this whole file as `docs/BUILD_INSTRUCTIONS.md`.
2. Create **`docs/BUILD_TRACKER.md`** from the tracker list in Part G – one row for every code (screens, sub-screens, pop-ups, processes, outputs), all with status `Not started`. **This file is the single source of truth for progress.** If the session ends or context is cleared, re-read `CLAUDE.md`, `docs/BUILD_INSTRUCTIONS.md` and `docs/BUILD_TRACKER.md` and continue from the first item that is not `Done`.
3. Ask me to start VS Code **Live Server** ("Go Live") so the app runs at **http://localhost:5500**.
4. Check you can control Chrome (Claude in Chrome – run `/chrome`; status must show Enabled). If it is not connected, tell me once how to connect it, and meanwhile use the headless check in A4.

### A2. The build loop – ONE screen at a time
Build in the exact order of Parts D, E and F. For **each main screen**:

1. **Read** its screen card (purpose, opened from, leads to, data flow, sub-screens, pop-ups, outputs, workflows) and the matching section in `docs/Reservation_Module_Functional_Specification.pdf`, `docs/Screen_Inventory_and_Flows.pdf` and the GM approval PDFs. List every field, button, rule and message for this screen.
2. **Plan** – write a short plan under the screen's row in `docs/BUILD_TRACKER.md`: fields, actions, pop-ups, data it reads and writes (which service and collection), links in and out.
3. **Build** the page, its sub-screens, pop-ups and outputs, its service functions and its tests. If this screen uses a shared pop-up or one listed under a later screen (e.g. RS-04 uses RS-05c Daily Rate Breakdown), build it now, verify it here, and re-verify it on each later screen that uses it.
4. **Verify** using the **Screen Verification Gate (A3)**. Fix and re-verify until every check passes. Never skip a check.
5. **Regression** – re-run `verify.html` for **all screens already Done**; anything that broke must be fixed before continuing.
6. **Record evidence** in the tracker: each check ticked, what you tested (data entered, buttons clicked, results seen), console clean, tests passing, date/time.
7. Mark the screen and all its items `Done` – and only then start the next screen. Post me a 3–5 line progress note (screen done, what was verified, anything pending).

Status values: `Not started` → `Building` → `Verifying` → `Done`. Use `Blocked` (with the reason) only when something truly cannot be done – then tell me and move to the next screen that does not depend on it.

### A3. Screen Verification Gate (all must pass before `Done`)
**1. Completeness against this file**
- [ ] Every sub-screen, pop-up and output listed in the screen card exists and works (each element carries `data-code="<CODE>"`).
- [ ] Every field in the spec for this screen is present with the correct type, default, required/optional mark, limits and plain-English validation message.
- [ ] Every business rule in the screen card / stage notes / spec is enforced in the mock service and shown clearly in the UI.
- [ ] Re-read the screen card and stage notes line by line and tick each line in the tracker – nothing from the prompt is missing.

**2. Screen flow (navigation)**
- [ ] Every "Opened from" screen that is already built actually opens this screen (menu, button, link, row click, palette), with the right record or filter.
- [ ] Every "Leads to" target opens correctly. If the target is not built yet, it shows a "Coming next" placeholder **and** is listed in the tracker under *Open links* – re-check these links when the target is built.
- [ ] Back / Cancel / Esc / breadcrumbs return to the right place; browser back works; deep links (`?id=`) open the right record after a reload.

**3. Action flow (every button and control)**
- [ ] Click every button, menu item, tab and pop-up action: the expected result happens (save, toast, pop-up, navigation, status change, print/CSV).
- [ ] Happy path, validation errors, cancel path, unsaved-changes guard, permission denied (switch role in `dev.html`), and **approval path** (CM-P04) where a limit applies.
- [ ] Keyboard: Tab order, Enter, Esc, shortcuts and command palette entry work.

**4. Data flow**
- [ ] What the screen reads comes from the correct service and shows the seeded Aviv Kochi data correctly (counts, prices with GST, dates).
- [ ] After every save, the change is visible: on this screen after reload, **and on every other built screen that reads it** (e.g. a rate change appears in Availability Search and New Reservation; a booking changes availability, dashboard counts and the room calendar).
- [ ] Audit log entry (old → new) is written; events/notifications fire; inventory stays correct (never negative, never double-sold).
- [ ] Calculations are checked by hand for at least one example and match (nights × rate, extra persons, discounts, GST slab 5% / 18% at ₹7,500).

**5. Workflows**
- [ ] For every workflow listed in the screen card whose screens are all built, run it end to end in Chrome. Workflows that still need unbuilt screens are listed under *Pending workflows* in the tracker and run at the stage gate or final gate.

**6. Quality**
- [ ] States: loading skeleton, empty state, error with retry, validation, success.
- [ ] Light and dark theme, Comfortable and Compact density, widths 1280px and 1024px – nothing overlaps or is cut off.
- [ ] Aviv Luxe design rules followed; looks premium and consistent with screens already built.
- [ ] Accessibility: labels, focus visible, contrast, keyboard only.
- [ ] Browser console: **zero errors and zero warnings** on load and after every action.
- [ ] `tests.html` all green; `verify.html` passes for this screen and for all earlier screens.

### A4. How to verify in the browser
- **Preferred – real clicks:** with Claude in Chrome connected, open `http://localhost:5500/...` in Chrome, click through every action, read the console, and take a screenshot of each main state for your own check.
- **Always – automated harness `verify.html`** (build it in Stage 00 and extend it with every screen):
  - `js/verify/registry.js` lists every code from Part G with its page file, its opener (`data-opens="RS-05c"`) and expected links.
  - For a screen, the harness loads the page in an iframe, checks every expected `data-code` is present, clicks each `data-opens` trigger and checks the matching `<dialog data-code>` opens, checks each `data-leads-to` link points to an existing page, runs the scripted action/data-flow scenarios for that screen (fill fields, click save, then read the data through the services and on the dependent pages), and captures console errors from the iframe.
  - Results are written as JSON into `<pre id="results">` and shown as a green/red report. `verify.html?screen=RS-05` checks one screen; `verify.html?all=1` checks everything built.
- **Headless check (works without the Chrome extension)** – run Chrome from the terminal and read the results:
  - Windows: `"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --disable-gpu --virtual-time-budget=30000 --dump-dom "http://localhost:5500/verify.html?screen=RS-05"`
  - macOS: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --virtual-time-budget=30000 --dump-dom "http://localhost:5500/verify.html?screen=RS-05"`

### A5. Stage gate (after the last screen of each stage)
- [ ] Every item of the stage is `Done` in the tracker with evidence.
- [ ] All *Open links* into or out of this stage's screens are now re-checked.
- [ ] All workflows in Part C whose screens are now all built are run end to end in Chrome, and their data flow checked on every screen involved.
- [ ] Processes (off-screen items) of the stage are simulated and visibly change the UI (notification, status, log), triggered from `dev.html`.
- [ ] `verify.html?all=1` and `tests.html` fully green; console clean on every page.
- [ ] The stage's own acceptance checks (in its section) are all ticked.
Only then start the next stage.

### A6. Honesty rules
- Never mark anything `Done` without having checked it in the browser (or the headless harness) **and** recorded the evidence.
- Never say "all screens done" until the **Final Acceptance Gate** (Stage 12) is complete, `docs/FINAL_VERIFICATION.md` is written, and the tracker shows **every** code `Done`.
- If a requirement is unclear or the documents disagree, choose the option closest to the documents, note it under *Decisions* in the tracker, and tell me in your next progress note.
- Do not add frameworks, libraries, npm, a server or a database to "make it easier". Do not build Front Desk screens.

## Part B – Project rules (save as `CLAUDE.md`)

Hotel Property Management System for **The Aviv Kochi** (Bristow Road, Willingdon Island, Kochi 682 003, Kerala; GSTIN 32AACCE1226H1Z9; 92 rooms).
**Current phase: Reservation Setup (RSS) and Reservation (RS) only**, plus the shared **Common (CM)** screens (login, search, pop-ups).
Front Desk (FD) and Front Desk Setup (FDS) come in a later phase – **do not build them now**. Where a reservation screen links to a Front Desk screen (e.g. "Check in", room board), show a muted "Front Desk – coming in the next phase" placeholder. Keep the folder and page structure ready so those modules can be added later without refactoring.

### Source documents (always check before building a screen)
- `docs/Screen_Inventory_and_Flows.pdf` – every screen, sub-screen, pop-up, background process and output with codes, screen flow, workflows and data flow. **This is the master list.**
- `docs/Reservation_Module_Functional_Specification.pdf` – detailed fields, validations, business rules BR-01…BR-31, data model.
- `docs/Reservation_Setup_GM_Approval.pdf` and `docs/Reservation_Module_GM_Approval.pdf` – the hotel's rules, limits and policies.
When a document and this file disagree, follow the document and tell me.

### Scope – FRONTEND ONLY, PLAIN HTML / CSS / JAVASCRIPT
We are building **only the frontend UI**, using **only HTML, CSS and JavaScript**. There is **no backend, no server code and no database**. Every screen works on realistic **mock data** through a mock service layer in the browser, so the full app can be used, demonstrated and approved. A backend team will later connect a real API using the contract we produce (`docs/API_CONTRACT.md`).

**Never add:** frameworks or libraries (React, Vue, Angular, jQuery, Bootstrap, Tailwind, chart or date libraries), npm / package.json, bundlers or build steps, TypeScript files, CDN links, server code or databases. If something seems to need a library, write a small plain-JS version. If something needs a backend (payments, messages, channel sync, scheduled processes), **simulate it** in the mock layer and record what the backend must provide in `docs/API_CONTRACT.md`.

### Tech stack (do not change without asking)
- **HTML5** – one page per main screen (multi-page app), semantic elements, native `<dialog>` for pop-ups, native form validation plus our own messages.
- **CSS3** – custom properties (design tokens), grid, flexbox, `:has()`, container queries, nesting, `color-mix()`, `backdrop-filter`; BEM-style class names; separate `print.css`.
- **JavaScript (ES2022+, ES modules)** – `<script type="module">`, no globals, `// @ts-check` + **JSDoc** types in every file so VS Code catches mistakes; Web Components where a reusable widget benefits from it.
- **Mock data:** `js/core/store.js` saves collections in **localStorage** (one versioned key), seeded from `js/data/seed.js`; reset from the Developer panel.
- **Service layer:** `js/services/` – one module per area (`reservations.js`, `setup.js`, `guests.js`, `payments.js`, `channels.js`, `approvals.js`, `reports.js`) with a `mock/` implementation (Promises, 150–400 ms simulated delay, realistic errors). `DATA_MODE = "mock"` in `js/config.js` now; `"http"` later for the real API – pages must not change when switching.
- **Fonts and icons:** Fraunces and Inter `.woff2` files in `assets/fonts/` (downloaded once from Google Fonts; no external links at runtime); line icons in `assets/icons/sprite.svg`.
- **Testing:** `tests.html` – a tiny in-browser test runner we write ourselves (`test()`, `expect()`), plus page walkthrough checks.

### How to run
- VS Code **Live Server** ("Go Live") → http://localhost:5500.
- Pages must be opened through the server (not by double-clicking), because ES modules need http.
- `dev.html` (Admin only): reset demo data, change business date, switch role, trigger simulated events.
- `tests.html`: run all tests. `verify.html`: screen verification harness. `design.html`: component gallery.

### Aviv Luxe – design rules (premium, modern, luxe, friendly)
The software must feel like a five-star product: calm, elegant, fast and pleasant to use all day.
- **Palette (CSS variables, light + dark themes):**
  - Forest Green `#1F3D33` (brand primary), Deep Ink `#0E1A2B` (sidebar, dark surfaces), Champagne Gold `#C8A96A` (accents, focus rings, highlights – use sparingly), Ivory `#F7F4EE` (light background), Pearl `#FFFFFF` (cards), Stone `#6B7280` (secondary text), Mist `#E7E3DA` (borders).
  - Status colours always paired with an icon and label (never colour alone): Ready/Clean `#2F855A`, Dirty `#C05621`, Occupied `#2B6CB0`, Out of order `#718096`, Tentative `#B7791F`, Cancelled `#C53030`, VIP gold.
- **Typography:** headings in **Fraunces Variable** (elegant serif), UI and numbers in **Inter Variable** with tabular figures for money and dates. Base 14px, scale 12/14/16/20/24/32/40.
- **Shape and depth:** 8px spacing grid; radius 12px cards, 10px inputs, 999px pills; soft layered shadows; subtle glass effect only on the top bar and command palette; thin 1px Mist borders.
- **Motion:** 150–250ms ease-out; page fade-slide 8px; list items stagger 20ms; hover lift 2px; skeleton shimmer while loading; respect `prefers-reduced-motion`.
- **Layout:** collapsible left sidebar (icons + labels, module groups), glass top bar (property, business date, global search, notifications, user), breadcrumb, page title in Fraunces with a one-line description, primary action top-right in Forest Green with gold focus ring.
- **Density:** Comfortable (default) and Compact mode (for busy reservation desks) – user setting.
- **Friendly by default:** smart defaults, inline validation with plain-language messages, autosave drafts on long forms, undo toasts for reversible actions, confirmation only for destructive actions, empty states with an illustration + one clear next step, helpful tooltips, keyboard shortcuts (shown in tooltips), command palette **Ctrl/⌘ + K** for every screen and action.
- **Delight, not noise:** small celebratory moments (e.g. soft gold check animation after a confirmed booking or a finished group block), personalised greeting on dashboards ("Good morning, Anita – 18 arrivals today").
- **Accessibility:** WCAG 2.2 AA contrast, full keyboard use, visible focus, aria labels, 44px touch targets on tablet.
- **Responsive:** desktop first (1280px+), still usable at 1024px.
- Every screen shows its **screen code** small in the help panel (e.g. `RS-05`), and the file name uses it (e.g. `reservation/rs-05-new-reservation/`).

### Coding conventions
- Folders: `reservation/` and `setup/` hold the HTML pages named `<code>-<name>.html` (e.g. `reservation/rs-05-new-reservation/`); page scripts in `js/pages/`, page styles in `css/pages/`; shared code in `js/core/`, `js/components/`, `js/domain/`, `js/services/`.
- Every page: `<body data-screen="CODE">`, loads `css/tokens.css`, `base.css`, `layout.css`, `components.css`, its own page CSS, and **one** module script. The sidebar, top bar, help drawer and command palette come from `js/core/shell.js` – never copy them into pages.
- Build DOM with the `h()` helper or `<template>` elements; set text with `textContent`, never put user data into `innerHTML` (prevents broken pages and XSS).
- **Pages never touch localStorage directly** – always `js/services/`. Business rules live in `js/domain/` functions and the mock services, never inside page scripts.
- Every write in a mock service: checks permission for the current mock user → validates with `js/domain/validators.js` → updates the mock database → writes the **audit log** (user, time, entity, old → new) → fires an event on `js/core/events.js` (used for notifications, dashboard counts, channel push).
- Inventory changes (book, modify, cancel, no-show, reinstate, assign room, group block, calendar move) must keep room-type inventory correct, and the mock service must reject a booking if the last room was already taken.
- Money: never floats; integer paise with helpers in `js/core/format.js` (display as ₹ with Indian digit grouping, e.g. ₹1,23,456). GST per room per night by slab from the Taxes setup (no hard-coded rates).
- All dates use the hotel **business date** (changed from the Developer panel), not the computer date; store dates as `YYYY-MM-DD` strings.
- Payment gateway, Central reservation system (CRS), OTA channel manager and WhatsApp/SMS/email are **simulated**; never store card numbers, even in mock data.
- For every new service function, add the matching endpoint to `docs/API_CONTRACT.md` (method, path, request, response, errors, permission).
- Add tests to `tests.html` for every calculator and mock service with business rules; keep the browser console free of errors and warnings.
- After finishing each prompt, update `docs/BUILD_LOG.md` with what was built, screen codes done, and anything left.

### Domain quick reference (The Aviv Kochi)
- Room types: Garden Deluxe Room (GDR, 48, garden view), Pool Deluxe Room (PDR, 40, pool view), Deluxe Suite (DLS, 3), Premium Suite (PRS, 1). Total 92 (to be confirmed by hotel).
- Meal plans: EP, CP (breakfast ₹799/person), MAP, AP. Extra bed ₹1,500/night. Children ≤11 free with existing beds (max 2). Airport transfer ₹1,940 one way.
- Check-in 15:00, check-out 12:00, minimum age 18. Pets not allowed.
- Add-ons / packages may reference outlets: Travancore Restaurant, Seafood Grill (Oct–Mar), Cochin Trade Bar, In-room Dining, Ayurvedic Centre. Halls (for groups): Periyar, Meenachil.
- Sources include Aviv mobile app, Aviv website, OTAs (Booking.com, Agoda, Expedia, MakeMyTrip/Goibibo, EaseMyTrip, Trip.com), walk-in, phone, email, WhatsApp, travel agents, companies.
- GST: room ≤ ₹7,500/night 5% (2.5% CGST + 2.5% SGST); above ₹7,500 18% (9% + 9%); IGST for other-state B2B. Configurable with effective dates.

### Verification files
- `docs/BUILD_TRACKER.md` – status and evidence for every code; *Open links*, *Pending workflows*, *Decisions*.
- `verify.html` + `js/verify/` – automated screen verification harness (see Part A4).
- `docs/FINAL_VERIFICATION.md` – written at the very end (Stage 12).

## Part C – Flows that must work (verify at screen, stage and final gates)

### C1. Reservation Setup → Reservation (what setup feeds)
| Direction | What flows | When |
|---|---|---|
| Reservation Setup → Reservation | Room types, 92 rooms, meal plans, rate plans, prices by date, restrictions, policies, taxes, codes, templates, users, limits | Whenever setup changes; read on every search and booking |
| Reservation ↔ Channels (Central reservation system (CRS), OTAs, Aviv website) | In: bookings, changes, cancellations. Out: availability, rates, restrictions | Real time; every change logged |
| Both modules → Guests | Confirmations, payment links, receipts, pre-arrival, welcome, invoice, thank-you messages | On events and schedules |

### C2. End-to-end reservation journey
| Step | Screen | Module | What happens | Data created | Next |
|---|---|---|---|---|---|
| 1 | RS-02 Enquiry Entry | Reservation | Guest asks for a room; enquiry recorded and quote sent | Enquiry | RS-04 |
| 2 | RS-04 Availability & Rate Search | Reservation | Free rooms and prices checked for the dates | — | RS-05 |
| 3 | RS-05 New Reservation | Reservation | Booking saved with guest, room type, meal plan, rate, billing | Reservation, guest profile, inventory | RS-10 |
| 4 | RS-10 Payments & Deposits | Reservation | Advance paid by UPI / card link; receipt sent | Payment, receipt | RS-11 |
| 5 | RS-11 Confirmation & Voucher | Reservation | Confirmation sent on WhatsApp and email | Message log | RS-09 |
| 6 | RS-09 Room Assignment | Reservation | Room kept for the guest before arrival | Room on booking | FD-02 *(Front Desk screens → "coming in the next phase" placeholder)* |

### C3. Workflows – Reservation Setup
| Workflow | Screen / action flow |
|---|---|
| Initial setup order | RSS-02 Hotel → RSS-03 Room types → RSS-04 Rooms (92) → RSS-05 Meal plans → RSS-06 Taxes → RSS-12 / 13 Policies → RSS-07 Rate plans → RSS-09 Seasons → RSS-08 Rate calendar → RSS-10 Restrictions → RSS-11 Inventory → RSS-15 / 16 Channels → RSS-17 to 23 lists → RSS-24 / 25 Users and limits |
| Price change | RSS-08 → RSS-P06 bulk update → RSS-P08 preview → save → RSS-X01 linked rates → RSS-X03 push to channels → RS-23 sync log |
| New room type or room | RSS-03 → RSS-03a → RSS-04 → RSS-04a / RSS-P01 import → RSS-07e add to rate plans → RSS-08 prices → RSS-16 mapping |
| Tax change | RSS-06 → RSS-06a new slab with effective date → RSS-P25 confirm → RSS-X06 applies from that date |
| New staff member | RSS-24 → RSS-24a user form → role → RSS-25 limits → login with OTP / PIN |

### C4. Workflows – Reservation
| Workflow | Screen / action flow |
|---|---|
| New booking | RS-01 → RS-04 → RS-05 (RS-05a guest search → RS-05b if new) → save → RS-07 → RS-10 advance → RS-11 confirmation → RS-09 room |
| Enquiry to booking | RS-02 → RS-02a send quote → follow-up reminder → RS-05 (convert) or RS-02b (lost) |
| Sold-out dates | RS-04 (not available) → RS-16a waitlist entry → rooms released → RS-16 → RS-05 |
| Modification | RS-07 → RS-08 → RS-08a re-price → (CM-P04 approval if needed) → save → RS-11 amendment |
| Cancellation | RS-07 → RS-12 → penalty and refund worked out → (RS-12a waiver approval) → RS-10b refund → RS-11 cancellation note |
| Advance payment | RS-07 → RS-10 → RS-10a payment link → gateway confirms (RS-X08) → receipt → status Confirmed – Guaranteed |
| Group booking | RS-14 → room block grid → RS-11 group confirmation → RS-15 rooming list → member bookings → cut-off release (RS-X16) |
| OTA / Aviv booking | Channel message (RS-X09) → booking created automatically → or RS-23 queue → RS-23a map & reprocess → RS-07 |
| Approval | Action above limit → CM-P04 request → RS-20 approver → RS-20a decision → change applied → requester notified |
| Night audit (reservation steps) | RS-X11 option dates → RS-X17 no-shows → RS-X16 group cut-off → waitlist closed → arrivals list for next day |

### C5. Data flow – Reservation Setup
| Screen | Holds / writes | Used by |
|---|---|---|
| RSS-02 Hotel Details | Name, address, GSTIN, contacts, financial year | All documents, invoices, messages, tax state |
| RSS-03 / 04 Room Types & Rooms | 4 room types, 92 rooms, features | Availability, room assignment, room calendar, room board, reports |
| RSS-05 Meal Plans | EP / CP / MAP / AP and meal values | Rate plans, revenue split, kitchen counts |
| RSS-06 Taxes | GST slabs and effective dates | Price calculation, folio, invoices |
| RSS-07 / 08 Rate Plans & Calendar | Plans, linked rates, prices by date | Search, booking, channels, rate sheet |
| RSS-09 / 10 / 11 Seasons, Restrictions, Inventory | Season dates, selling rules, overbooking | Search, booking, channels |
| RSS-12 / 13 Policies | Cancellation, no-show, advance rules | Booking, cancellation, no-show, confirmations |
| RSS-14 Parameters | Times, children, extra bed, limits | Booking validation, confirmations, Front Desk |
| RSS-15 / 16 Sources & Channel Mapping | Sources, segments, channel codes | Booking, channel processor, reports |
| RSS-17 to 20 Add-ons, Lists, Codes | Extras, VIP, preferences, requests, reasons | Booking forms, department notifications, reports |
| RSS-21 / 22 Templates & Numbering | Message text, number formats | All guest messages and documents |
| RSS-23 Payment Modes | Modes, currencies, rates | Payments, folio |
| RSS-24 / 25 Users & Limits | Logins, roles, limits | Every screen (permissions), approvals |

### C6. Data flow – Reservation
| Screen | Reads | Writes | Sends to |
|---|---|---|---|
| RS-01 Dashboard | Reservations, inventory, approvals, enquiries, channel queue | — | Opens filtered lists |
| RS-02 Enquiry Entry | Availability, rates, guest profiles | Enquiry, follow-up notes, message log | RS-05 (convert), guest (quote) |
| RS-04 Availability & Rate Search | Rooms, inventory, rate calendar, restrictions, contracts, taxes | — | RS-05 pre-filled values |
| RS-05 New Reservation | Masters, rates, policies, guest profiles, accounts, inventory | Reservation, room lines, nightly rates, requests, extras, billing instructions, audit | Inventory, channels, Front Desk arrivals, Housekeeping, messages |
| RS-07 Reservation Details | Reservation and all linked records | Notes, files, status changes | Any action screen; FD-03 on arrival day |
| RS-08 Modify Reservation | Reservation, rates, inventory, policies | Changed values, re-priced nights, audit (old → new) | Inventory, channels, Front Desk, messages |
| RS-09 Room Assignment | Rooms, room status, bookings on those dates, preferences | Room on room line, assignment log | Front Desk, Housekeeping, room calendar |
| RS-10 Payments & Deposits | Deposit policy, payments | Payment, receipt, refund, payment link | Gateway, guest, Accounts (advance), Front Desk folio |
| RS-11 Confirmation & Voucher | Reservation, templates, hotel details | Message log | Guest, booker, company / agent |
| RS-12 Cancellation | Reservation, cancellation policy, payments | Status, cancellation record, penalty, refund | Inventory, channels, waitlist matcher, messages |
| RS-13 No-show & Reinstate | Arrivals not checked in, policy, inventory | Status, no-show charge, reinstated booking | Inventory, channels |
| RS-14 / RS-15 Group & Rooming List | Inventory, group rates, Excel file | Group, block lines, member reservations | Inventory, channels, messages |
| RS-16 Waitlist | Inventory | Waitlist entries | RS-05 when converted |
| RS-17 Room Calendar | Rooms, bookings, room status | Moves and date changes (via RS-08 / RS-09 rules) | Inventory, Front Desk |
| RS-18 / RS-19 Guest & Account | Profiles, stays, contracts | Profile, preferences, blacklist, contracts, credit | RS-05 lookups |
| RS-20 Approvals | Approval requests, booking summary | Decision, applied change | Requester, audit |
| RS-21 Reports | All reservation data | Schedules | Email recipients |
| RS-23 Channel Queue | Channel messages, mappings, sync log | Mappings, processed bookings | RS-07, channels |

Where a flow mentions Front Desk, Housekeeping or Accounts, the reservation side must produce the data (e.g. arrivals list, room on booking) and show it on reservation screens; the receiving module comes later.

## Part D – Foundation (build and verify before any screen)

### Stage 00 – Project setup (plain HTML, CSS and JavaScript)

#### Goal
Create the project in **plain HTML, CSS and JavaScript only** – no frameworks (no React, Vue, Angular, jQuery, Bootstrap, Tailwind), no npm packages, no build step. It must open in Google Chrome at **http://localhost:5500** (VS Code Live Server). All data comes from a mock service layer inside the browser – no backend.

#### Build
1. **How it runs:** VS Code **Live Server** extension ("Go Live") → http://localhost:5500. Pages must be opened through Live Server, not by double-clicking, because ES modules need http.
2. **One HTML page per main screen** (multi-page app, easy to understand and maintain). Each page has `<body data-screen="RS-05">`, a `<main>` for the screen, and one module script `<script type="module" src="/js/pages/rs-05-new-reservation.js">`. The shared sidebar, top bar and pop-ups are added by `js/core/shell.js`, so they are written once.
3. **Folder structure:**
   - `index.html` (goes to login or dashboard), `login.html`, `dev.html` (Developer panel), `tests.html` (test runner), `verify.html` (screen verification harness – see the build protocol)
   - `reservation/rs-01-dashboard.html` … `rs-23-channel-queue.html`
   - `setup/rss-01-setup-home.html` … one per RSS screen
   - `common/cm-02-search/`
   - `css/` – `tokens.css` (all colours, fonts, spacing as CSS variables, light + dark), `base.css`, `layout.css`, `components.css`, `print.css`, `pages/<code>.css` for page-specific styles
   - `js/core/` – `shell.js`, `dom.js` (small `h()` helper to create elements safely), `store.js` (localStorage database), `events.js` (event bus), `format.js` (₹ money, dates), `auth.js`, `permissions.js`, `router.js` (links and query strings)
   - `js/components/` – reusable UI pieces written as plain ES-module functions or Web Components (`<aviv-dialog>`, `<aviv-table>`, `<aviv-date-range>` …)
   - `js/domain/` – pure calculators: `availability.js`, `pricing.js`, `gst.js`, `restrictions.js`, `numbering.js`, `validators.js`
   - `js/services/` – `index.js` (picks mock or http from `js/config.js`), `mock/*.js` (reservation, setup, guest, payment, channel, approval, report services), `http/` (empty, for the future backend)
   - `js/data/seed.js` – The Aviv Kochi demo data
   - `js/pages/` – one script per page
   - `assets/fonts/` – **Fraunces** and **Inter** `.woff2` files downloaded once and loaded with `@font-face`; `assets/icons/sprite.svg` – line icons (Lucide-style SVGs copied in); `assets/illustrations/` – SVG empty-state drawings
4. Mock services act like a real API: they return Promises with 150–400 ms delay, validation errors and pagination, with the same data shapes the real API will use. Pages never read localStorage directly – only through services.
5. Use **JSDoc** comments with `// @ts-check` at the top of every JS file so VS Code catches mistakes without TypeScript. Use `"use strict"` ES modules, `const`/`let`, no global variables.
6. `README.md` (how to run), `docs/BUILD_LOG.md`, `docs/API_CONTRACT.md` (empty template for the backend team).
7. A temporary welcome page proving fonts, colours, dark mode and one mock service call work.

#### Stage acceptance checks
- [ ] Live Server → http://localhost:5500 opens in Chrome with Fraunces headings, Inter text, Forest Green / Champagne Gold colours and a working light/dark toggle.
- [ ] Data changed on the welcome page survives a reload, and a reset restores the seed.
- [ ] No console errors; no external CDN links; `tests.html` shows all tests green.

Also build the verification tools now: `docs/BUILD_TRACKER.md` (from Part G), `verify.html` + `js/verify/registry.js` (Part A4) and `tests.html`.

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

### Stage 01 – Aviv Luxe design system and app shell (CSS + JS components)

#### Goal
Create a **premium, luxe, modern** design system and the application shell that every screen will use, in plain CSS and JavaScript. This is what makes users love the software – take great care.

#### Build the CSS (`css/`)
1. **`tokens.css`** – CSS custom properties exactly as in CLAUDE.md "Aviv Luxe": colours (light theme on `:root`, dark on `[data-theme="dark"]`), font families, type scale, spacing (8px grid), radius, shadows, motion durations/easings, z-index; density via `[data-density="compact"]`.
2. **`base.css`** – modern reset, `@font-face` for Fraunces and Inter, tabular numbers class, focus ring in gold, `prefers-reduced-motion` handling, nice scrollbars.
3. **`components.css`** – BEM-style classes (`.btn`, `.btn--primary`, `.field`, `.card`, `.pill--tentative` …) for every component below. Use modern CSS: grid, flexbox, `:has()`, container queries, `backdrop-filter` for the glass top bar, `color-mix()` for tints, CSS nesting.

#### Build the JS components (`js/components/`)
Each component is a small ES module (or a Web Component where it helps) with JSDoc and a usage example:
Button (primary Forest Green, secondary, ghost, gold accent, destructive; loading state), Input, Textarea, Select, searchable Combobox, MultiSelect with chips, DatePicker & DateRangePicker (hotel-friendly: nights count, weekends and special dates highlighted), TimePicker, CurrencyInput (₹, tabular figures), PhoneInput (+91 default), Checkbox, Radio, Switch, Tabs, Stepper (for wizards), Accordion, Card, StatTile (KPI with trend and count-up), StatusPill (icon + label + colour), Avatar (initials), Tooltip with shortcut hint, Popover, **Dialog** (native `<dialog>` with focus trap, Esc to close), Drawer (side panel), Toast (with Undo), Skeleton, EmptyState (illustration + action), **DataTable** (sort, filter, column chooser, saved views, sticky header, row selection, pagination, CSV export), Calendar grid (for rate calendar and room calendar), Timeline, KeyValue list, Breadcrumb, PageHeader (Fraunces title, description, actions, screen code chip), FormSection, Field with inline error, MoneyText, DateText (business-date aware), simple **SVG charts** (bar, line, donut, sparkline – hand-written, no chart library).

Animations with CSS transitions/keyframes and the Web Animations API: page fade-in, list stagger, hover lift, success "gold check", number count-up; all honour reduced motion.

#### Build the App Shell (`js/core/shell.js`)
1. **Sidebar** (Deep Ink): logo "Aviv PMS", groups – Reservations, Reservation Setup, Reports (plus a muted "Front Desk – coming soon" item); icons + labels; collapsible (remembered); active item with gold indicator; badge counts (approvals, arrivals).
2. **Top bar** (glass): "The Aviv Kochi", **business date** chip, global search (goes to CM-02), notifications bell (CM-P03 panel), "+ New" menu (booking, enquiry, group), theme switch, density switch, user menu.
3. **Command palette (Ctrl/⌘ + K)** – a dialog with fuzzy search over every screen (by name or code) and actions ("New reservation", "Open booking FK10234", "Rate calendar for Deluxe Suite"), recent items, arrow-key navigation.
4. **Keyboard shortcuts** registry with a "?" overlay listing them.
5. **Help drawer** per screen: what the screen does, screen code, tips.
6. **Screen registry** `js/core/screens.js`: code, title, file path, module, permission, icon – used by sidebar, palette, breadcrumbs and help.
7. **Component gallery page** `design.html` showing every component in light/dark and both densities (for review).

#### Stage acceptance checks
- [ ] `design.html` shows all components; they look refined and consistent in light and dark themes.
- [ ] Sidebar, top bar, command palette, notifications panel, help drawer and shortcut overlay all work with keyboard only.
- [ ] Chrome Lighthouse accessibility ≥ 95 on `design.html`; contrast AA in both themes.
- [ ] Turning on "reduce motion" in the OS removes animations.

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

### Stage 02 – Data model, mock database and The Aviv Kochi demo data

#### Goal
Define the data model for Reservation Setup and Reservation (as JSDoc `@typedef`s with matching validator functions), a mock database inside the browser, and realistic demo data for **The Aviv Kochi**, so every later screen shows real-looking data. No backend.

#### Data model (`js/domain/models.js` JSDoc typedefs + `js/domain/validators.js`) – include at least
- **Reservation setup:** Property, BusinessDate, Floor, Block, RoomFeature, RoomType, Room, OutOfOrderPeriod, MealPlan, TaxSlab (with effective dates), RatePlan, RateCalendarCell (room type × rate plan × date × occupancy), Season, SpecialDate, Restriction, OverbookingLimit, CancellationPolicy, DepositPolicy, ReservationParameters, Source, Segment, Channel, ChannelMapping, AddOn, Package, VipLevel, PreferenceCode, Title, Country, State, SpecialRequestCode, ReasonCode, MessageTemplate, NumberSeries, PaymentMode, Currency, ExchangeRate, PricingRule.
- **People:** User, Role, Permission, ApprovalLimit.
- **Reservation:** GuestProfile, Account, Enquiry, Reservation, ReservationRoom, ReservationNight, Sharer, BillingInstruction, ReservationAddOn, SpecialRequest, Note, Attachment, Payment, PaymentLink, Refund, Cancellation, Group, GroupBlock, Waitlist, ApprovalRequest, MessageLog, ChannelMessage, ChannelSyncLog, InventoryDay.
- **Front desk (read-only stubs, no screens):** only a simple `roomStatus` field on Room (clean / dirty / occupied / out of order) and the reservation statuses Checked-in / Checked-out, so availability and room assignment look real.
- **Common:** AuditLog, Notification.
Money as integer paise with a money helper – never floats. Dates as ISO strings with a hotel business-date helper.

#### Mock database (`js/core/store.js` + `js/data/seed.js`)
- Collections (arrays of plain objects keyed by id) with simple query helpers (find, filter, sort, paginate), saved to **localStorage** under one versioned key (`avivpms.v1`), with reset. Keep the seed compact (well under 5 MB); write a `migrate()` for future versions.
- **Seed data** (generated by our own small seeded random function so it is the same every time – no faker library):
  - Property The Aviv Kochi; Bristow Road, Willingdon Island, Kochi 682 003; GSTIN 32AACCE1226H1Z9; financial year April–March; business date = today.
  - Room types and **92 rooms**: GDR ×48 (garden view), PDR ×40 (pool view), DLS ×3, PRS ×1; king/twin mix; room numbers by floor.
  - Meal plans EP/CP/MAP/AP (breakfast ₹799); tax slabs (5% up to ₹7,500; 18% above); rate plans BAR (EP/CP/MAP/AP), Club member (−10%), Advance purchase (−15%), Corporate, Travel agent, Group, Complimentary; 365-day rate calendar (weekends +10%, Christmas–New Year +35%, monsoon −15%; sample base GDR CP ₹7,999, PDR CP ₹8,499, DLS ₹14,500, PRS ₹24,000 – to be replaced with the hotel's real rates).
  - Policies (check-in 15:00 / out 12:00, children ≤11 free, extra bed ₹1,500, cancellation free until 72 h then 1 night, no-show 1 night), sources, segments, channels with commissions, add-ons (airport transfer ₹1,940, Ayurveda, Seafood Grill dinner, gala dinner), VIP levels, preferences, request and reason codes, message templates, number series, payment modes, currencies.
  - Users and roles (GM, Front Office Manager, Reservation Manager, Reservation Agent, Revenue Manager, Sales Manager, Accounts, Admin) with approval limits.
  - Demo operations: 30 companies/agents, 400 guests (Indian and foreign), ~250 reservations over the past 30 and next 90 days in all statuses, 2 groups (a wedding, and a conference in Periyar hall), 18 arrivals today, ~60 rooms shown as in-house (status only), a waitlist, enquiries, 2 failed channel messages.
- **Developer panel** (`/dev`, visible only to Admin): reset data, change business date, switch role, trigger simulated events.

#### Stage acceptance checks
- [ ] Demo data loads in under 1 second; 92 rooms; room-type inventory matches reservations for every date.
- [ ] Reset restores the seed; changes survive a reload.
- [ ] Every validator has tests in `tests.html`.

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

### Stage 03 – Login, roles, permissions, approvals engine, audit and common screens

#### Goal
Secure, friendly sign-in and the shared services every module uses.

#### Build
1. **Login (CM-01)** – beautiful split layout: left a full-height photo-style gradient panel in Deep Ink with a gold aviv line illustration and "The Aviv Kochi" in Fraunces; right the sign-in card. Email + password, then **OTP / PIN (CM-P01)**; forgot password (CM-P02); remember device; friendly error messages; caps-lock warning.
2. **Session (mock)** – login checks the mock users from the seed (password `Aviv@2026`, OTP `123456`) through `js/services/auth.js` so a real backend can replace it later; session kept in sessionStorage; every page redirects to `login.html` when not signed in; idle timeout from settings with **Session Timeout Warning (CM-P06)**.
3. **Roles & permissions** – permission keys per screen and action (e.g. `RS-05.create`, `RSS-08.edit`); `can(permission)` helper and a `data-permission` attribute that the shell uses to hide or disable elements; hidden or disabled UI for missing permissions with a tooltip explaining why.
4. **Approvals engine** – service that checks a user's limit for an action (discount %, refund amount, overbooking rooms, etc. from ApprovalLimit), creates an ApprovalRequest, notifies approvers, escalates after the configured time (simulated timer in the mock layer), and on approval applies the pending change through a registered handler. UI: **Request Approval (CM-P04)** pop-up with reason.
5. **Audit log service** – automatic old → new diff on every service write; viewer component reusable by History tabs.
6. **Notifications** – in-app notifications with real-time updates (an in-app event bus fed by the mock services; a WebSocket can replace it later) and the **Notifications Panel (CM-P03)**.
7. **Global Search (CM-02)** – searches reservations, guests, rooms, companies; grouped results with keyboard navigation.
8. Common pop-ups: **Unsaved Changes (CM-P05)**, **Confirm Action (CM-P07)**, **Export / Print Options (CM-P08)** (PDF via `window.print()` with `css/print.css`, Excel via CSV download – no libraries), **Property Switcher (CM-P09)**.

#### Screens – build and verify one at a time, in this order

##### Screen CM-01 – Login
- **Purpose:** Username, password, OTP or PIN
- **Opened from:** Start
- **Leads to:** Module home

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| CM-P01 | OTP / PIN Verification | CM-01 | Second login step |
| CM-P02 | Forgot Password | CM-01 | Reset by OTP |

➡ **Run the Screen Verification Gate (Part A3) for CM-01. Mark `Done` only when every check passes. Then continue.**

##### Screen CM-02 – Global Search Results
- **Purpose:** Bookings, guests, rooms found by search
- **Opened from:** Top bar
- **Leads to:** RS-07, RS-18, FD-07 *(Front Desk screens → "coming in the next phase" placeholder)*

➡ **Run the Screen Verification Gate (Part A3) for CM-02. Mark `Done` only when every check passes. Then continue.**

#### Shared items in this stage (build with the first screen that uses them; verify on every screen that uses them)

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| CM-P03 | Notifications Panel | Top bar | Approvals, alerts, reminders |
| CM-P04 | Request Approval | Any action above limit | Reason and send |
| CM-P05 | Unsaved Changes | Leaving a form | Save / discard |
| CM-P06 | Session Timeout Warning | Idle time | Stay logged in / log out |
| CM-P07 | Confirm Action | Cancel, void, delete | Are you sure? |
| CM-P08 | Export / Print Options | Any list or report | PDF, Excel, print |
| CM-P09 | Property Switcher | Top bar | Change hotel (for groups) |

#### Off-screen processes in this stage (simulate in the mock service layer; visible effect in the UI; trigger from `dev.html`)

| Code | Process | Runs when | What it does |
|---|---|---|---|
| CM-X01 | Login & session service | Login / activity | Checks password, OTP, timeout |
| CM-X02 | Permission check | Every screen and button | Shows only what the role allows |
| CM-X03 | Backup | Daily | Backs up all data |

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

## Part E – Screens (one at a time, each verified before the next)

Every screen below also follows the **standard quality bar**:
- Built only with the shared Aviv Luxe CSS (`css/`) and JS components (`js/components/`) – plain HTML, CSS and JavaScript, no frameworks or libraries; looks premium in **light and dark** themes and in **Comfortable / Compact** density.
- Loading skeletons, friendly empty states (illustration + one next step), inline validation messages in plain English, success toasts with **Undo** where the action is reversible.
- Every form: keyboard friendly (Tab order, Enter to submit, Esc to close pop-ups), autosave draft for long forms, unsaved-changes guard (CM-P05).
- Every list: search, filters, sort, column chooser, saved views, export (CM-P08), pagination or virtual scroll for large data.
- Every action checks permissions in the UI (from the mock logged-in role); actions above a user's limit open **Request Approval (CM-P04)** instead of failing.
- Every write goes through the **mock service layer** (`js/services/`): validated by `js/domain/validators.js`, updates the mock database, adds an audit-log entry and fires events – so the UI behaves exactly as it will with a real backend.
- Add every endpoint this screen needs to `docs/API_CONTRACT.md` (method, path, request, response, permission) for the backend team.
- Each screen is registered in the command palette (Ctrl/⌘ + K) and shows its screen code in the help panel.
- Add tests for new calculators and services to the in-browser test page `tests.html`, and a smoke check per main screen (page opens, no console errors).
- Update `docs/BUILD_LOG.md` when done.

### Stage 04 – Reservation Setup module (RSS)

#### Goal
All setup screens the hotel needs before taking bookings, pre-filled from the seed. Read `docs/Reservation_Setup_GM_Approval.pdf` and section 4 of `docs/Screen_Inventory_and_Flows.pdf`.

#### UX direction
- **Setup Home (RSS-01)** is a guided checklist with progress ring, each step a card with status (Done / Needs attention / Not started) and a "why it matters" line; warnings from setup validation (e.g. "Deluxe Suite has no rates after 15 Jan").
- Lists are elegant data tables with inline quick edit; complex items open full-page forms with tabs; simple codes use pop-up forms.
- **Rate Calendar (RSS-08)** is the star screen: a smooth spreadsheet-like grid (room type × rate plan rows, dates as columns), sticky headers, weekend and special-date shading, colour scale for price level, drag-select cells to bulk edit, live derived-rate preview, and before/after diff in **Preview Rate Changes**.
- Room list supports Excel import with a beautiful validation step.

#### Business rules
- Linked (derived) rates recalculate automatically; derived cells are read-only with a link icon.
- Tax slabs by effective date; never hard-coded.
- Deactivate instead of delete once an item is used.
- Every setup change is audited and, for rates/restrictions/inventory, shown as a simulated push to channels (logged in the Channel Sync log).

#### Screens – build and verify one at a time, in this order

##### Screen RSS-01 – Setup Home (checklist)
- **Purpose:** Shows what is set up and what is missing (e.g. rooms without rates)
- **Opened from:** Settings menu
- **Leads to:** All RSS screens

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RSS-O01 | Setup checklist report | Report | RSS-01 |
| RSS-O06 | Setup change audit report | Report | RSS-01 |

➡ **Run the Screen Verification Gate (Part A3) for RSS-01. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-02 – Hotel Details
- **Purpose:** Name, address, GSTIN 32AACCE1226H1Z9, contacts, Aviv Club, financial year, audit time
- **Opened from:** RSS-01
- **Leads to:** RSS-01
- **Data flow:** **Holds / writes:** Name, address, GSTIN, contacts, financial year · **Used by:** All documents, invoices, messages, tax state
- **Workflows involving this screen:** Initial setup order (see Part C)

➡ **Run the Screen Verification Gate (Part A3) for RSS-02. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-03 – Room Types
- **Purpose:** Garden Deluxe, Deluxe, Deluxe Suite, Premium Suite – list
- **Opened from:** RSS-01
- **Leads to:** RSS-03a
- **Data flow:** **Holds / writes:** 4 room types, 92 rooms, features · **Used by:** Availability, room assignment, room calendar, room board, reports
- **Workflows involving this screen:** Initial setup order, New room type or room (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-03a | Room Type Form | RSS-03 | Code, name, description, photos, occupancy, beds, amenities |

➡ **Run the Screen Verification Gate (Part A3) for RSS-03. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-04 – Rooms
- **Purpose:** All 92 rooms: number, floor, type, view, beds, features
- **Opened from:** RSS-01, RSS-03
- **Leads to:** RSS-04a
- **Data flow:** **Holds / writes:** 4 room types, 92 rooms, features · **Used by:** Availability, room assignment, room calendar, room board, reports
- **Workflows involving this screen:** Initial setup order, New room type or room (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-04a | Room Form | RSS-04 | Room no., floor, type, view, beds, features, connecting, lock ID |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P01 | Import Rooms from Excel | RSS-04 | Upload template, validate, import |
| RSS-P02 | Out-of-Order Period | RSS-04 | Room, from, to, reason |
| RSS-P03 | Bulk Edit Rooms | RSS-04 | Change type / features for many rooms |

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RSS-O02 | Room list export | Excel | RSS-04 |

➡ **Run the Screen Verification Gate (Part A3) for RSS-04. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-05 – Meal Plans
- **Purpose:** EP, CP, MAP, AP with meal values
- **Opened from:** RSS-01
- **Leads to:** Pop-up form
- **Data flow:** **Holds / writes:** EP / CP / MAP / AP and meal values · **Used by:** Rate plans, revenue split, kitchen counts
- **Workflows involving this screen:** Initial setup order (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P04 | Meal Plan Form | RSS-05 | Plan, meals, values |

➡ **Run the Screen Verification Gate (Part A3) for RSS-05. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-06 – Taxes
- **Purpose:** GST slabs (5% / 18%), CGST-SGST / IGST, effective dates
- **Opened from:** RSS-01
- **Leads to:** RSS-06a
- **Data flow:** **Holds / writes:** GST slabs and effective dates · **Used by:** Price calculation, folio, invoices
- **Workflows involving this screen:** Initial setup order, Tax change (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-06a | Tax Slab Form | RSS-06 | Rate range, %, CGST / SGST / IGST, effective date |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P25 | Tax Change Effective-date Confirm | RSS-06 | Confirm new rate from a date |

➡ **Run the Screen Verification Gate (Part A3) for RSS-06. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-07 – Rate Plans
- **Purpose:** BAR, Aviv Club, advance purchase, corporate, agent, packages, group – list
- **Opened from:** RSS-01
- **Leads to:** RSS-07a–e
- **Data flow:** **Holds / writes:** Plans, linked rates, prices by date · **Used by:** Search, booking, channels, rate sheet
- **Workflows involving this screen:** Initial setup order, New room type or room (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-07a | Rate Plan – Basic | RSS-07 | Code, name, type, meal plan, room types |
| RSS-07b | Rate Plan – Prices & extras | RSS-07 | Linked rate, extra adult / child / bed charges |
| RSS-07c | Rate Plan – Inclusions | RSS-07 | Breakfast, Wi-Fi, parking, extras included |
| RSS-07d | Rate Plan – Policies | RSS-07 | Cancellation, advance, no-show policies |
| RSS-07e | Rate Plan – Channels & window | RSS-07 | Where sold, booking window, promo code, visibility |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P05 | Copy Rate Plan | RSS-07 | Copy settings to a new plan |

➡ **Run the Screen Verification Gate (Part A3) for RSS-07. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-08 – Rate Calendar
- **Purpose:** Price per room type × rate plan × date × occupancy
- **Opened from:** RSS-01, RSS-07
- **Leads to:** Bulk update pop-ups
- **Data flow:** **Holds / writes:** Plans, linked rates, prices by date · **Used by:** Search, booking, channels, rate sheet
- **Workflows involving this screen:** Initial setup order, Price change, New room type or room (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P06 | Rate Calendar Bulk Update | RSS-08 | Date range, weekdays, value or ±% |
| RSS-P07 | Copy Rate Period | RSS-08 | Copy prices between periods |
| RSS-P08 | Preview Rate Changes | RSS-08, RSS-P06 | Before / after before saving |

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RSS-O03 | Rate sheet | PDF | RSS-08 |
| RSS-O04 | Rate calendar export | Excel | RSS-08 |

➡ **Run the Screen Verification Gate (Part A3) for RSS-08. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-09 – Seasons & Special Dates
- **Purpose:** Peak / regular / monsoon; Onam, Christmas–New Year, Biennale
- **Opened from:** RSS-01
- **Leads to:** Pop-up form
- **Data flow:** **Holds / writes:** Season dates, selling rules, overbooking · **Used by:** Search, booking, channels
- **Workflows involving this screen:** Initial setup order (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P09 | Season / Special Date Form | RSS-09 | Name and date ranges |

➡ **Run the Screen Verification Gate (Part A3) for RSS-09. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-10 – Restrictions
- **Purpose:** Min / max stay, closed to arrival / departure, stop-sell by date
- **Opened from:** RSS-01, RSS-08
- **Leads to:** Pop-up form
- **Data flow:** **Holds / writes:** Season dates, selling rules, overbooking · **Used by:** Search, booking, channels
- **Workflows involving this screen:** Initial setup order (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P10 | Bulk Restriction Update | RSS-10 | Rules for date range |

➡ **Run the Screen Verification Gate (Part A3) for RSS-10. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-11 – Inventory & Overbooking
- **Purpose:** Overbooking allowance, rooms per channel, rooms held back
- **Opened from:** RSS-01
- **Leads to:** Pop-up form
- **Data flow:** **Holds / writes:** Season dates, selling rules, overbooking · **Used by:** Search, booking, channels
- **Workflows involving this screen:** Initial setup order (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P11 | Overbooking / Allotment Form | RSS-11 | Room type, dates, limit |

➡ **Run the Screen Verification Gate (Part A3) for RSS-11. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-12 – Cancellation & No-show Policies
- **Purpose:** Rules by days before arrival; policy text
- **Opened from:** RSS-01
- **Leads to:** RSS-12a
- **Data flow:** **Holds / writes:** Cancellation, no-show, advance rules · **Used by:** Booking, cancellation, no-show, confirmations
- **Workflows involving this screen:** Initial setup order (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-12a | Cancellation Policy Form | RSS-12 | Rules and guest text |

➡ **Run the Screen Verification Gate (Part A3) for RSS-12. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-13 – Advance & Guarantee Policies
- **Purpose:** Advance amount, due date, what happens if unpaid
- **Opened from:** RSS-01
- **Leads to:** RSS-13a
- **Data flow:** **Holds / writes:** Cancellation, no-show, advance rules · **Used by:** Booking, cancellation, no-show, confirmations

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-13a | Advance Policy Form | RSS-13 | Amount, due, accepted guarantees |

➡ **Run the Screen Verification Gate (Part A3) for RSS-13. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-14 – Reservation Parameters
- **Purpose:** Check-in 3 pm / out 12 noon, children ≤11 free, extra bed ₹1,500, option days, max stay
- **Opened from:** RSS-01
- **Leads to:** RSS-01
- **Data flow:** **Holds / writes:** Times, children, extra bed, limits · **Used by:** Booking validation, confirmations, Front Desk

➡ **Run the Screen Verification Gate (Part A3) for RSS-14. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-15 – Sources, Segments & Channels
- **Purpose:** Booking sources, business types, channels with commission
- **Opened from:** RSS-01
- **Leads to:** Tabs
- **Data flow:** **Holds / writes:** Sources, segments, channel codes · **Used by:** Booking, channel processor, reports
- **Workflows involving this screen:** Initial setup order (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-15-1 | Sources tab | RSS-15 | Booking sources |
| RSS-15-2 | Segments tab | RSS-15 | Business types |
| RSS-15-3 | Channels tab | RSS-15 | OTAs, Aviv mobile app, website, commission |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P12 | Source / Segment / Channel Form | RSS-15 | Code, name, commission |

➡ **Run the Screen Verification Gate (Part A3) for RSS-15. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-16 – Channel Mapping
- **Purpose:** Central reservation system (CRS) / OTA room and rate codes ↔ hotel room types and rate plans
- **Opened from:** RSS-01, RS-23
- **Leads to:** Pop-up form
- **Data flow:** **Holds / writes:** Sources, segments, channel codes · **Used by:** Booking, channel processor, reports
- **Workflows involving this screen:** New room type or room (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P13 | Channel Mapping Form | RSS-16 | Channel code ↔ hotel code |

➡ **Run the Screen Verification Gate (Part A3) for RSS-16. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-17 – Add-ons & Packages
- **Purpose:** Extra bed, breakfast ₹799, airport transfer ₹1,940, gala dinner, Ayurveda
- **Opened from:** RSS-01
- **Leads to:** RSS-17a
- **Data flow:** **Holds / writes:** Extras, VIP, preferences, requests, reasons · **Used by:** Booking forms, department notifications, reports
- **Workflows involving this screen:** Initial setup order (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-17a | Package Form | RSS-17 | Room + extras sold together |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P14 | Add-on Form | RSS-17 | Price, tax, posting rule, department |

➡ **Run the Screen Verification Gate (Part A3) for RSS-17. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-18 – Guest Lists
- **Purpose:** VIP levels, preferences, titles, countries and states
- **Opened from:** RSS-01
- **Leads to:** Tabs

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-18-1 | VIP levels tab | RSS-18 | VIP codes |
| RSS-18-2 | Preferences tab | RSS-18 | Preference codes |
| RSS-18-3 | Titles tab | RSS-18 | Mr, Ms, Dr… |
| RSS-18-4 | Countries & states tab | RSS-18 | Country, state, GST state code |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P15 | List Item Form | RSS-18 | VIP / preference / title / country entry |

➡ **Run the Screen Verification Gate (Part A3) for RSS-18. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-19 – Special Request Codes
- **Purpose:** Requests linked to departments
- **Opened from:** RSS-01
- **Leads to:** Pop-up form

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P16 | Special Request Code Form | RSS-19 | Code, department, notify |

➡ **Run the Screen Verification Gate (Part A3) for RSS-19. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-20 – Reason Codes
- **Purpose:** Cancellation, discount, rate change, upgrade, lost, refund, waiver
- **Opened from:** RSS-01
- **Leads to:** Pop-up form

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P17 | Reason Code Form | RSS-20 | Type, code, remarks required |

➡ **Run the Screen Verification Gate (Part A3) for RSS-20. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-21 – Message & Document Templates
- **Purpose:** Quote, confirmation, amendment, cancellation, receipt, reminders
- **Opened from:** RSS-01
- **Leads to:** RSS-21a
- **Data flow:** **Holds / writes:** Message text, number formats · **Used by:** All guest messages and documents

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-21a | Template Editor | RSS-21 | Text with placeholders, channel, language |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P18 | Template Preview & Test Send | RSS-21 | Preview and send a test |

➡ **Run the Screen Verification Gate (Part A3) for RSS-21. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-22 – Numbering Series
- **Purpose:** Booking, receipt, enquiry, group, cancellation number formats
- **Opened from:** RSS-01
- **Leads to:** Pop-up form
- **Data flow:** **Holds / writes:** Message text, number formats · **Used by:** All guest messages and documents

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P19 | Numbering Series Form | RSS-22 | Prefix, format, reset |

➡ **Run the Screen Verification Gate (Part A3) for RSS-22. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-23 – Payment Modes & Currencies
- **Purpose:** Cash, cards, UPI, links, OTA / Corporate prepaid; currencies and rates
- **Opened from:** RSS-01
- **Leads to:** Tabs
- **Data flow:** **Holds / writes:** Modes, currencies, rates · **Used by:** Payments, folio

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-23-1 | Payment modes tab | RSS-23 | Modes and card types |
| RSS-23-2 | Currencies & rates tab | RSS-23 | Accepted currencies, daily rates |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P20 | Payment Mode Form | RSS-23 | Mode, card type, needs reference |
| RSS-P21 | Exchange Rate Entry | RSS-23 | Currency, rate, date |

➡ **Run the Screen Verification Gate (Part A3) for RSS-23. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-24 – Users & Roles
- **Purpose:** Staff logins, roles, screen permissions
- **Opened from:** RSS-01
- **Leads to:** RSS-24a, 24b
- **Data flow:** **Holds / writes:** Logins, roles, limits · **Used by:** Every screen (permissions), approvals
- **Workflows involving this screen:** Initial setup order, New staff member (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RSS-24a | User Form | RSS-24 | Name, login, role, property, OTP / PIN |
| RSS-24b | Role Permissions Matrix | RSS-24 | Screens and actions per role |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P22 | Reset Password / Unlock User | RSS-24 | Send reset OTP |

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RSS-O05 | User & permission report | PDF / Excel | RSS-24 |

➡ **Run the Screen Verification Gate (Part A3) for RSS-24. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-25 – Approval Limits
- **Purpose:** Limits per role, escalation time, next approver
- **Opened from:** RSS-01
- **Leads to:** Pop-up form
- **Data flow:** **Holds / writes:** Logins, roles, limits · **Used by:** Every screen (permissions), approvals
- **Workflows involving this screen:** New staff member (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P23 | Approval Limit Form | RSS-25 | Role, action, limit |

➡ **Run the Screen Verification Gate (Part A3) for RSS-25. Mark `Done` only when every check passes. Then continue.**

##### Screen RSS-26 – Pricing Rules (optional)
- **Purpose:** Automatic price changes by occupancy
- **Opened from:** RSS-01
- **Leads to:** Pop-up form

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P24 | Pricing Rule Form | RSS-26 | Trigger, adjustment, floor / ceiling |

➡ **Run the Screen Verification Gate (Part A3) for RSS-26. Mark `Done` only when every check passes. Then continue.**

#### Shared items in this stage (build with the first screen that uses them; verify on every screen that uses them)

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RSS-P26 | Deactivate Confirm | All lists | Deactivate an item in use |

#### Off-screen processes in this stage (simulate in the mock service layer; visible effect in the UI; trigger from `dev.html`)

| Code | Process | Runs when | What it does |
|---|---|---|---|
| RSS-X01 | Rate derivation engine | Base rate changed | Recalculates linked rates (Aviv Club, corporate, MAP from CP) |
| RSS-X02 | Setup validation | Setup Home opened / nightly | Checks room counts, rates for next 90 days, taxes, policies |
| RSS-X03 | Channel push of rates & restrictions | Rate calendar or restriction saved | Sends to Central reservation system (CRS), OTAs, Aviv website |
| RSS-X04 | Excel import processor | Room / rate import | Reads, validates and saves rows |
| RSS-X05 | Numbering year reset | 1 Jan / 1 Apr | Starts new number series |
| RSS-X06 | Tax effective-date switch | Effective date reached | Applies new tax slab to new bookings |
| RSS-X07 | Pricing rule evaluator | Occupancy change (if enabled) | Suggests or applies price change |
| RSS-X08 | Setup audit logger | Every setup change | Records who changed which setting |

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

### Stage 05 – Rate & availability engine, Reservation dashboard, enquiries, availability search

#### Goal
The heart of reservations: a correct, fast availability and pricing engine, plus the first screens. Read the Reservation spec sections 4–5 (RS-01 to RS-04) and business rules BR-01 to BR-09.

#### Engine (pure JavaScript functions in `js/domain/`, used by the mock services)
- **Availability**: per room type per night = sellable rooms − out of order − (confirmed + tentative + unpicked group blocks + checked-in) + overbooking allowance. Kept as InventoryDay records in the mock database; one function `checkAvailability(stay, roomTypes)`.
- **Pricing**: nightly price from RateCalendar by occupancy, derived rates, extra adult/child/bed, discounts, then **GST per night by slab**. Returns night-by-night breakdown and totals.
- **Restrictions**: min/max stay, CTA/CTD, stop-sell, booking window.
- **Numbering** service for all document numbers.
- Full tests in `tests.html` for these functions, including edge cases (slab boundary ₹7,500, child age 11 vs 12, last room already taken by another booking).

#### UX direction
- **Dashboard (RS-01)**: personalised greeting, animated KPI tiles (arrivals, departures, in-house, occupancy %, rooms left tonight, new bookings, cancellations), "Needs your attention" list with friendly icons, a 14-day occupancy sparkline strip, today's arrivals preview with VIP gold badges. Everything clickable.
- **Availability & Rate Search (RS-04)**: one elegant search bar (dates with nights, guests, rooms, company, promo); results as cards per room type with room image (placeholder images in `assets/rooms/`, replaceable with hotel photos), view, beds, availability meter, and rate-plan rows (EP/CP/MAP/AP) showing per-night and total incl. GST; restriction chips; calendar tab with colour-coded grid; "Book" goes to RS-05 pre-filled.
- **Enquiry Entry (RS-02)**: two-column form + live availability panel; quote preview with WhatsApp-style bubble preview.

#### Screens – build and verify one at a time, in this order

##### Screen RS-01 – Reservation Dashboard
- **Purpose:** Today's arrivals, departures, occupancy, free rooms; pending work; quick actions
- **Opened from:** Main menu (home page)
- **Leads to:** RS-02, 03, 04, 05, 06, 09, 14, 16, 17, 20, 21, 23
- **Data flow:** **Reads:** Reservations, inventory, approvals, enquiries, channel queue · **Writes:** — · **Sends to / used by:** Opens filtered lists
- **Workflows involving this screen:** New booking (see Part C)

➡ **Run the Screen Verification Gate (Part A3) for RS-01. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-02 – Enquiry Entry
- **Purpose:** Record an enquiry, quote a rate, set follow-up, convert or mark lost
- **Opened from:** RS-01, RS-03, RS-04
- **Leads to:** RS-04, RS-05, RS-16, RS-18
- **Data flow:** **Reads:** Availability, rates, guest profiles · **Writes:** Enquiry, follow-up notes, message log · **Sends to / used by:** RS-05 (convert), guest (quote)
- **Workflows involving this screen:** Enquiry to booking (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-02a | Send Quote | RS-02 | Preview and send quote by WhatsApp / email / SMS |
| RS-02b | Mark Enquiry Lost | RS-02, RS-03 | Lost reason and remarks |

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RS-O01 | Quote | Message / PDF | RS-02a |

➡ **Run the Screen Verification Gate (Part A3) for RS-02. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-03 – Enquiry List
- **Purpose:** All enquiries with follow-up status and filters
- **Opened from:** RS-01, menu
- **Leads to:** RS-02, RS-05

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-03a | Reassign Enquiries | RS-03 | Change assigned user for selected enquiries |

➡ **Run the Screen Verification Gate (Part A3) for RS-03. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-04 – Availability & Rate Search
- **Purpose:** Free rooms and prices by room type, meal plan and date
- **Opened from:** RS-01, RS-02, RS-05, menu
- **Leads to:** RS-05, RS-02, RS-16, RS-17
- **Data flow:** **Reads:** Rooms, inventory, rate calendar, restrictions, contracts, taxes · **Writes:** — · **Sends to / used by:** RS-05 pre-filled values
- **Workflows involving this screen:** New booking, Sold-out dates (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-04-1 | Stay view | RS-04 | Room type × rate plan list for the requested stay |
| RS-04-2 | Calendar view | RS-04 | 7 / 14 / 30-day grid of availability and prices |

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RS-O13 | Rate sheet for reception | Print / PDF | RS-04 |

➡ **Run the Screen Verification Gate (Part A3) for RS-04. Mark `Done` only when every check passes. Then continue.**

#### Off-screen processes in this stage (simulate in the mock service layer; visible effect in the UI; trigger from `dev.html`)

| Code | Process | Runs when | What it does |
|---|---|---|---|
| RS-X01 | Availability & inventory engine | Every booking save / change / cancel | Updates rooms sold and free per room type per night; prevents double selling |
| RS-X02 | Rate & tax calculator | Booking entry, change, search | Night-by-night price, extra persons, discounts, GST slab |
| RS-X03 | Restriction checker | Search and save | Minimum stay, stop-sell, closed to arrival / departure |
| RS-X04 | Numbering service | Save of any document | Booking, receipt, enquiry, group, cancellation numbers |
| RS-X13 | Enquiry follow-up reminder | Follow-up time | Reminds assigned user |

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

### Stage 06 – New Reservation (RS-05) with all sections and pop-ups

#### Goal
The most-used screen in the hotel. Make it **fast, guided and delightful**. Read the spec section for RS-05 (all fields, rules and messages) and BR-01 to BR-21.

#### UX direction
- Single page with sticky section navigator on the left (A Stay · B Guest · C Rooms & rates · D Billing · E Extras · F Requests · G Communication) and a **sticky summary panel** on the right (availability status, policies in words, price summary with GST split, advance due, approval warnings, Save buttons).
- Guest search as you type (mobile/email/name) with rich result cards (stays, Aviv Club, VIP, blacklist warning); quick create inline.
- Room lines as elegant cards with room type photo, occupancy steppers, meal plan segmented control (EP / CP / MAP / AP), per-night price sparkline and "Rate breakdown" drawer.
- Smart defaults from source/company/rate plan; children ages chips; extra bed toggle; GSTIN validator with state detection (Kerala → CGST+SGST, others → IGST).
- Saving shows a gold check animation, booking number, and next-step buttons: Collect advance, Assign room, Send confirmation.
- Keyboard: Alt+N opens it from anywhere; Ctrl+S saves.

#### Business rules (enforce in the mock service layer and show clearly in the UI)
- Availability, restrictions, occupancy limits, child-age rules, duplicate booking and blacklist checks, company credit check, approval routing for overrides/discounts/complimentary/overbooking, tentative option date, guarantee type rules, inventory update + audit + domain events (arrivals feed, department requests, channel push) together in the mock service.

#### Screens – build and verify one at a time, in this order

##### Screen RS-05 – New Reservation
- **Purpose:** Create a single or multi-room booking (stay, guest, rooms, rate, billing, extras, requests)
- **Opened from:** RS-01, RS-02, RS-04, RS-16, RS-17, menu
- **Leads to:** RS-07, RS-09, RS-10, RS-11, RS-20
- **Data flow:** **Reads:** Masters, rates, policies, guest profiles, accounts, inventory · **Writes:** Reservation, room lines, nightly rates, requests, extras, billing instructions, audit · **Sends to / used by:** Inventory, channels, Front Desk arrivals, Housekeeping, messages
- **Workflows involving this screen:** New booking, Enquiry to booking, Sold-out dates (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-05-A | Section A – Stay details | RS-05 | Dates, status, guarantee, source, segment, company / agent |
| RS-05-B | Section B – Primary guest | RS-05 | Guest details, nationality, GST no., VIP, preferences, Aviv Club no. |
| RS-05-C | Section C – Rooms and rates | RS-05 | Room lines: room type, pax, rate plan, discount, room no. |
| RS-05-D | Section D – Billing and payment | RS-05 | Who pays, payment mode, advance due, commission |
| RS-05-E | Section E – Add-ons and extras | RS-05 | Extra bed, airport transfer, early check-in, packages |
| RS-05-F | Section F – Requests and notes | RS-05 | Special requests to departments, notes, attachments |
| RS-05-G | Section G – Communication | RS-05 | Send confirmation, channels, template |
| RS-05-R | Summary panel | RS-05 | Availability check, policies, price summary, save buttons |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-05a | Guest Search | RS-05, RS-08, RS-02 | Find existing guest profile |
| RS-05b | Quick Guest Create | RS-05a | Create a new guest with duplicate check |
| RS-05c | Daily Rate Breakdown | RS-04, RS-05, RS-07, RS-08 | Night-by-night rate, extras, discount, tax; per-night override |
| RS-05d | Sharer / Additional Guest | RS-05, RS-07 | Add guests sharing a room |
| RS-05e | Billing Instructions | RS-05, RS-07, RS-08 | Who pays which charges (bill windows) |
| RS-05f | Add-ons & Extras | RS-05, RS-07, RS-08 | Pick extras with date, quantity, price |
| RS-05g | Duplicate Booking Warning | RS-05 on save | Same guest already booked on these dates |
| RS-05h | Blacklist / Credit Limit Warning | RS-05 on save | Warning with override (permission) |

➡ **Run the Screen Verification Gate (Part A3) for RS-05. Mark `Done` only when every check passes. Then continue.**

#### Off-screen processes in this stage (simulate in the mock service layer; visible effect in the UI; trigger from `dev.html`)

| Code | Process | Runs when | What it does |
|---|---|---|---|
| RS-X05 | Duplicate & blacklist checker | Guest entry and save | Finds same guest / overlapping dates / blacklist |
| RS-X20 | Arrivals & department feed | Booking saved / day start | Sends arrivals, VIPs and requests to Front Desk and Housekeeping |

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

### Stage 07 – Booking lifecycle: search, details, modify, rooms, payments, confirmations, cancellation, no-show

#### Goal
Everything that happens to a booking after it is made. Read the spec for RS-06 to RS-13, workflows 4.4–4.6 and 4.11.

#### UX direction
- **Reservation Search (RS-06)**: quick-list tabs with counts (Arrivals today, Tomorrow, Departures, Tentative expiring, Unassigned, Advance pending…), powerful filters in a side drawer, beautiful dense table with status pills, VIP badges and balance; bulk actions bar.
- **Reservation Details (RS-07)**: hero header card (guest, stay, rooms, status, money) with primary actions; tabs as listed; History tab as a timeline with old → new chips.
- **Modify (RS-08)**: same layout as RS-05 with a live **Changes panel** (old → new, price difference, penalty); Re-price pop-up with side-by-side nightly comparison.
- **Room Assignment (RS-09)**: floor-plan style room grid by floor with status colours, preference match stars, drag a reservation onto a room; auto-assign preview.
- **Payments (RS-10)**: elegant ledger with receipts; payment link pop-up shows a QR-style placeholder image and WhatsApp preview (real QR comes from the payment gateway later); status changes to paid when you trigger "Payment received" in the Developer panel simulator.
- **Confirmation (RS-11)**: live A4/WhatsApp/email preview with The Aviv Kochi branding; send to multiple channels; simulated delivery status.
- **Cancellation (RS-12)**: clear calculation card (policy applied, penalty, deposits, refund) before confirming.

#### Business rules
- Mock services release/take inventory for modify, cancel, no-show, reinstate; OTA bookings locked unless manager unlocks; penalties from policy; refunds/voids/waivers via approvals; payments never deleted; continuous receipt numbers.

#### Screens – build and verify one at a time, in this order

##### Screen RS-06 – Reservation Search / List
- **Purpose:** Find bookings; ready lists (arrivals, departures, unpaid advances…)
- **Opened from:** RS-01, global search, menu
- **Leads to:** RS-07, RS-05, RS-09, RS-11, RS-12

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-06a | Save Filter View | RS-06 | Save current filters as a named list |

➡ **Run the Screen Verification Gate (Part A3) for RS-06. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-07 – Reservation Details
- **Purpose:** Everything about one booking; starting point for every action
- **Opened from:** RS-05, RS-06, RS-17, RS-20, RS-23
- **Leads to:** RS-08 to RS-13, RS-18, FD-03 *(Front Desk screens → "coming in the next phase" placeholder)*
- **Data flow:** **Reads:** Reservation and all linked records · **Writes:** Notes, files, status changes · **Sends to / used by:** Any action screen; FD-03 on arrival day
- **Workflows involving this screen:** New booking, Modification, Cancellation, Advance payment, OTA / Aviv booking (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-07-1 | Summary tab | RS-07 | Key booking details read-only |
| RS-07-2 | Guests tab | RS-07 | Primary guest and sharers per room |
| RS-07-3 | Rooms & Rates tab | RS-07 | Room lines, night-by-night rates, overrides |
| RS-07-4 | Payments tab | RS-07 | Advances, links, refunds, receipts |
| RS-07-5 | Billing tab | RS-07 | Billing instructions, bill-to, credit |
| RS-07-6 | Add-ons & Requests tab | RS-07 | Extras and department requests |
| RS-07-7 | Notes & Files tab | RS-07 | Guest / internal notes and attachments |
| RS-07-8 | Communication tab | RS-07 | All messages sent with delivery status |
| RS-07-9 | History tab | RS-07 | Audit log: who changed what and when |
| RS-07-10 | Linked tab | RS-07 | Group, enquiry, other bookings of the guest |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-07a | Split Reservation | RS-07 | Move selected rooms to a new booking |
| RS-07b | Add to / Remove from Group | RS-07 | Link or unlink a group |
| RS-07c | Add Note / Upload File | RS-07 | Note text or attachment |

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RS-O14 | Pre-filled registration card | Print / PDF | RS-07 |

➡ **Run the Screen Verification Gate (Part A3) for RS-07. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-08 – Modify Reservation
- **Purpose:** Change dates, rooms, guests, rate, billing
- **Opened from:** RS-07, RS-17
- **Leads to:** RS-07, RS-11, RS-20
- **Data flow:** **Reads:** Reservation, rates, inventory, policies · **Writes:** Changed values, re-priced nights, audit (old → new) · **Sends to / used by:** Inventory, channels, Front Desk, messages
- **Workflows involving this screen:** Modification (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-08-C | Changes panel | RS-08 | Old → new values, price difference, penalty, approvals |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-08a | Re-price Decision | RS-08 | Keep original rates or apply current rates |

➡ **Run the Screen Verification Gate (Part A3) for RS-08. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-09 – Room Assignment
- **Purpose:** Assign, change, upgrade, swap or auto-assign rooms
- **Opened from:** RS-01, RS-05, RS-06, RS-07, RS-17
- **Leads to:** RS-07
- **Data flow:** **Reads:** Rooms, room status, bookings on those dates, preferences · **Writes:** Room on room line, assignment log · **Sends to / used by:** Front Desk, Housekeeping, room calendar
- **Workflows involving this screen:** New booking (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-09a | Auto-assign Preview | RS-09 | Proposed rooms before confirming |
| RS-09b | Upgrade Reason | RS-09 | Reason; approval if above limit |
| RS-09c | Swap Rooms Confirm | RS-09 | Exchange rooms between two bookings |

➡ **Run the Screen Verification Gate (Part A3) for RS-09. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-10 – Payments & Deposits
- **Purpose:** Record advance, payment link, receipt, refund, void, transfer
- **Opened from:** RS-05, RS-07, RS-12
- **Leads to:** RS-07, RS-20
- **Data flow:** **Reads:** Deposit policy, payments · **Writes:** Payment, receipt, refund, payment link · **Sends to / used by:** Gateway, guest, Accounts (advance), Front Desk folio
- **Workflows involving this screen:** New booking, Cancellation, Advance payment (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-10-S | Deposit summary and payment list | RS-10 | Required / received / due, all payments and links |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-10a | Payment Link | RS-10 | Amount, expiry, send via WhatsApp / email / SMS |
| RS-10b | Refund | RS-10, RS-12 | Refund amount, mode, bank details, reason |
| RS-10c | Transfer Deposit | RS-10 | Move an advance to another booking |
| RS-10d | Void Payment | RS-10 | Reason; same day only; approval |
| RS-10e | Receipt Preview | RS-10 | Print or send receipt |

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RS-O08 | Advance receipt | PDF / message | RS-10 |
| RS-O09 | Payment link message | Message | RS-10a |

➡ **Run the Screen Verification Gate (Part A3) for RS-10. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-11 – Confirmation & Voucher
- **Purpose:** Preview, send and print confirmation, amendment, cancellation note, pro-forma
- **Opened from:** RS-05, RS-07, RS-08, RS-12
- **Leads to:** RS-07
- **Data flow:** **Reads:** Reservation, templates, hotel details · **Writes:** Message log · **Sends to / used by:** Guest, booker, company / agent
- **Workflows involving this screen:** New booking, Modification, Cancellation, Group booking (see Part C)

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RS-O02 | Booking confirmation / voucher | Message / PDF | RS-11 |
| RS-O03 | Tentative confirmation | Message / PDF | RS-11 |
| RS-O04 | Amendment confirmation | Message / PDF | RS-11 |
| RS-O05 | Cancellation note | Message / PDF | RS-11, RS-12 |
| RS-O06 | Pro-forma invoice | PDF | RS-11 |
| RS-O07 | Travel agent voucher | PDF | RS-11 |

➡ **Run the Screen Verification Gate (Part A3) for RS-11. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-12 – Cancellation
- **Purpose:** Cancel all or some rooms; penalty and refund worked out
- **Opened from:** RS-07, RS-06
- **Leads to:** RS-10, RS-11, RS-20
- **Data flow:** **Reads:** Reservation, cancellation policy, payments · **Writes:** Status, cancellation record, penalty, refund · **Sends to / used by:** Inventory, channels, waitlist matcher, messages
- **Workflows involving this screen:** Cancellation (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-12a | Penalty Waiver Request | RS-12, RS-13 | Lower penalty with reason (approval) |

➡ **Run the Screen Verification Gate (Part A3) for RS-12. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-13 – No-show & Reinstate
- **Purpose:** Mark no-shows with charge; restore cancelled / no-show bookings
- **Opened from:** RS-07, RS-06, night audit
- **Leads to:** RS-07, RS-20
- **Data flow:** **Reads:** Arrivals not checked in, policy, inventory · **Writes:** Status, no-show charge, reinstated booking · **Sends to / used by:** Inventory, channels

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-13-1 | No-show tab | RS-13 | Unarrived guests after cut-off |
| RS-13-2 | Reinstate tab | RS-13 | Restore a cancelled / no-show booking |

➡ **Run the Screen Verification Gate (Part A3) for RS-13. Mark `Done` only when every check passes. Then continue.**

#### Off-screen processes in this stage (simulate in the mock service layer; visible effect in the UI; trigger from `dev.html`)

| Code | Process | Runs when | What it does |
|---|---|---|---|
| RS-X08 | Payment gateway listener | Payment link paid | Records payment, sends receipt, updates guarantee |
| RS-X17 | No-show processor | Night audit | Marks no-shows, applies charge, releases rooms |

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

### Stage 08 – Groups, rooming list, waitlist and room calendar (tape chart)

#### Goal
Read the spec for RS-14 to RS-17 and workflows 4.7 and 4.9.

#### UX direction
- **Room Calendar (RS-17)** must feel world-class: smooth horizontal scrolling timeline (7/14/30 days), rooms grouped by room type and floor, sticky room column, booking bars with rounded ends, guest name, nights and icons; colour by status; hover card; **drag to move room, drag edges to change dates** (native pointer events, no library) with validation and confirm pop-up; click-drag on empty cells to create a booking; today line in gold; occupancy summary row; zoom levels; smooth with 92 rooms × 30 days (render only visible rows/columns).
- **Group (RS-14)**: block grid with inline editing, pickup progress bars, cut-off countdown, member list.
- **Rooming List (RS-15)**: CSV template download (opens in Excel), drag-drop CSV upload read with `FileReader`, row-level validation with fix-in-place.
- **Waitlist (RS-16)**: cards with priority and "Now available" glow when rooms free up.

#### Screens – build and verify one at a time, in this order

##### Screen RS-14 – Group Reservation
- **Purpose:** Group master, room block, group rate, billing, cut-off
- **Opened from:** RS-01, menu
- **Leads to:** RS-15, RS-07, RS-10, RS-11, RS-12
- **Data flow:** **Reads:** Inventory, group rates, Excel file · **Writes:** Group, block lines, member reservations · **Sends to / used by:** Inventory, channels, messages
- **Workflows involving this screen:** Group booking (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-14-L | Group list | RS-14 | All groups with status and pickup |
| RS-14-1 | Group details tab | RS-14 | Name, type, contact, dates, cut-off, rate |
| RS-14-2 | Room block grid | RS-14 | Blocked / picked up / available by date and room type |
| RS-14-3 | Members tab | RS-14 | Member reservations of the group |
| RS-14-4 | Billing & deposits tab | RS-14 | Master bill, deposit schedule |
| RS-14-5 | Communication tab | RS-14 | Group confirmations sent |
| RS-14-6 | History tab | RS-14 | Group change log |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-14a | Release Unused Rooms | RS-14 | Release unpicked block rooms with reason |

➡ **Run the Screen Verification Gate (Part A3) for RS-14. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-15 – Rooming List
- **Purpose:** Import or type guest names and create member bookings
- **Opened from:** RS-14
- **Leads to:** RS-14
- **Data flow:** **Reads:** Inventory, group rates, Excel file · **Writes:** Group, block lines, member reservations · **Sends to / used by:** Inventory, channels, messages
- **Workflows involving this screen:** Group booking (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-15a | Import Validation Results | RS-15 | Row-by-row errors before import |

➡ **Run the Screen Verification Gate (Part A3) for RS-15. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-16 – Waitlist
- **Purpose:** Requests waiting for full dates; alert when rooms free up
- **Opened from:** RS-01, RS-02, RS-04, menu
- **Leads to:** RS-05
- **Data flow:** **Reads:** Inventory · **Writes:** Waitlist entries · **Sends to / used by:** RS-05 when converted
- **Workflows involving this screen:** Sold-out dates (see Part C)

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-16a | Waitlist Entry | RS-16, RS-04, RS-02 | Add or edit a waitlist request |
| RS-16b | Remove from Waitlist | RS-16 | Reason for removal |

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RS-O12 | Room-available (waitlist) message | Message | RS-16 |

➡ **Run the Screen Verification Gate (Part A3) for RS-16. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-17 – Room Calendar (Tape Chart)
- **Purpose:** All 92 rooms by date; drag to move, change dates, assign
- **Opened from:** RS-01, RS-04, menu
- **Leads to:** RS-05, RS-07, RS-08, RS-09
- **Data flow:** **Reads:** Rooms, bookings, room status · **Writes:** Moves and date changes (via RS-08 / RS-09 rules) · **Sends to / used by:** Inventory, Front Desk

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-17-H | Booking hover card | RS-17 | Guest, dates, pax, balance on hover |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-17a | Move / Change Dates Confirm | RS-17 | Confirm drag-and-drop change |

➡ **Run the Screen Verification Gate (Part A3) for RS-17. Mark `Done` only when every check passes. Then continue.**

#### Off-screen processes in this stage (simulate in the mock service layer; visible effect in the UI; trigger from `dev.html`)

| Code | Process | Runs when | What it does |
|---|---|---|---|
| RS-X15 | Waitlist matcher | Rooms released | Flags waitlist entries that can now be booked |
| RS-X16 | Group cut-off release job | Cut-off date | Releases unpicked block rooms |

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

### Stage 09 – Guest profiles, company accounts, approvals, reports and channel queue

#### Goal
Read the spec for RS-18 to RS-21 and RS-23 and workflows 4.8 and 4.10.

#### UX direction
- **Guest Profile (RS-18)**: profile hero with avatar initials, Aviv Club number, VIP, lifetime stats (stays, nights, revenue), preference chips, stay timeline; merge duplicates with side-by-side field picker.
- **Approvals (RS-20)**: inbox like a premium mail app; each request card shows what changes, the money impact and the requester; Approve / Reject with note; works beautifully on phone browser; instant updates via the in-app event bus.
- **Reports (RS-21)**: report gallery with cards by category; report viewer with filters, charts where useful (occupancy forecast, pickup, source mix), print-ready PDF in Aviv branding, CSV/Excel export, schedule pop-up.
- **Channel Booking Queue (RS-23)**: problems first, clear error explanations, one-click map & reprocess; sync log and rate parity tabs with colour-coded differences.
- Channel bookings (Central reservation system (CRS), OTAs, Aviv website) are **simulated**: the Developer panel channel simulator sends test bookings, changes and failures into the queue.

#### Screens – build and verify one at a time, in this order

##### Screen RS-18 – Guest Profile
- **Purpose:** Guest details, preferences, Aviv Club number, stay history, blacklist
- **Opened from:** RS-05a, RS-07, menu
- **Leads to:** RS-05
- **Data flow:** **Reads:** Profiles, stays, contracts · **Writes:** Profile, preferences, blacklist, contracts, credit · **Sends to / used by:** RS-05 lookups

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-18-L | Guest list | RS-18 | Search all guest profiles |
| RS-18-1 | Details tab | RS-18 | Personal and contact details |
| RS-18-2 | Preferences tab | RS-18 | Room, food and service preferences |
| RS-18-3 | Documents tab | RS-18 | ID documents (from check-in) |
| RS-18-4 | Stay history tab | RS-18 | Past stays and statistics |
| RS-18-5 | Future reservations tab | RS-18 | Upcoming bookings |
| RS-18-6 | Notes tab | RS-18 | Notes about the guest |
| RS-18-7 | Consent tab | RS-18 | Email / WhatsApp / SMS opt-in |
| RS-18-8 | History tab | RS-18 | Profile change log |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-18a | Merge Profiles | RS-18 | Combine duplicate guest profiles |
| RS-18b | Blacklist Guest | RS-18 | Set / remove blacklist with reason |

➡ **Run the Screen Verification Gate (Part A3) for RS-18. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-19 – Company / Travel Agent Account
- **Purpose:** Contract rates, credit limit, commission, production
- **Opened from:** RS-05, menu
- **Leads to:** RS-05
- **Data flow:** **Reads:** Profiles, stays, contracts · **Writes:** Profile, preferences, blacklist, contracts, credit · **Sends to / used by:** RS-05 lookups

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-19-L | Account list | RS-19 | All companies, agents, OTAs |
| RS-19-1 | Details tab | RS-19 | Name, GST, address, status |
| RS-19-2 | Contacts tab | RS-19 | Booking and billing contacts |
| RS-19-3 | Contracted rates tab | RS-19 | Rates and validity |
| RS-19-4 | Credit & billing tab | RS-19 | Credit limit, payment days, routing |
| RS-19-5 | Production tab | RS-19 | Room nights and revenue |
| RS-19-6 | History tab | RS-19 | Account change log |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-19a | Add Contract Rate | RS-19 | Rate plan, room type, rate or % off BAR, validity |

➡ **Run the Screen Verification Gate (Part A3) for RS-19. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-20 – Approvals
- **Purpose:** Approve or reject requests above limits, from any device
- **Opened from:** RS-01, notifications, menu
- **Leads to:** RS-07
- **Data flow:** **Reads:** Approval requests, booking summary · **Writes:** Decision, applied change · **Sends to / used by:** Requester, audit
- **Workflows involving this screen:** Approval (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-20-1 | Pending for me | RS-20 | Requests waiting for my decision |
| RS-20-2 | My requests | RS-20 | Requests I raised and their status |
| RS-20-3 | Approval history | RS-20 | Past decisions |
| RS-20-D | Request detail drawer | RS-20 | Booking summary, impact, policy |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-20a | Approve / Reject Decision | RS-20 | Decision with note; approve with change |

➡ **Run the Screen Verification Gate (Part A3) for RS-20. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-21 – Reservation Reports
- **Purpose:** Report list and report viewer with export and scheduling
- **Opened from:** RS-01, menu
- **Leads to:** Report viewer
- **Data flow:** **Reads:** All reservation data · **Writes:** Schedules · **Sends to / used by:** Email recipients

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-21-1 | Report list | RS-21 | Reports by category |
| RS-21-2 | Report viewer | RS-21 | Filters, result, export |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-21a | Schedule Report | RS-21 | Frequency, time, recipients, format |

Outputs produced here:

| Code | Output | Type | Produced by |
|---|---|---|---|
| RS-R01 | Arrivals list | Report | RS-21 |
| RS-R02 | Departures list | Report | RS-21 |
| RS-R03 | Expected in-house | Report | RS-21 |
| RS-R04 | Room availability forecast | Report | RS-21 |
| RS-R05 | Occupancy forecast | Report | RS-21 |
| RS-R06 | Pickup report | Report | RS-21 |
| RS-R07 | Booking pace vs last year | Report | RS-21 |
| RS-R08 | Bookings by source / segment / channel | Report | RS-21 |
| RS-R09 | Company / agent production | Report | RS-21 |
| RS-R10 | Cancellation report | Report | RS-21 |
| RS-R11 | No-show report | Report | RS-21 |
| RS-R12 | Tentative / option expiry | Report | RS-21 |
| RS-R13 | Deposit report | Report | RS-21 |
| RS-R14 | Payment receipts register | Report | RS-21 |
| RS-R15 | Refund report | Report | RS-21 |
| RS-R16 | Enquiry conversion | Report | RS-21 |
| RS-R17 | Waitlist report | Report | RS-21 |
| RS-R18 | Group block & pickup | Report | RS-21 |
| RS-R19 | Rate override & discount | Report | RS-21 |
| RS-R20 | VIP & special requests | Report | RS-21 |
| RS-R21 | Reservation audit report | Report | RS-21 |
| RS-R22 | Channel booking report | Report | RS-21 |

➡ **Run the Screen Verification Gate (Part A3) for RS-21. Mark `Done` only when every check passes. Then continue.**

##### Screen RS-23 – Channel Booking Queue
- **Purpose:** Aviv mobile app, Aviv website and OTA bookings needing attention; sync log; rate parity
- **Opened from:** RS-01, alerts, menu
- **Leads to:** RS-07, RS-20
- **Data flow:** **Reads:** Channel messages, mappings, sync log · **Writes:** Mappings, processed bookings · **Sends to / used by:** RS-07, channels
- **Workflows involving this screen:** Price change, OTA / Aviv booking (see Part C)

Sub-screens (tabs, sections, steps, panels):

| Code | Sub-screen | Inside | Purpose |
|---|---|---|---|
| RS-23-1 | Needs attention | RS-23 | Failed / unmapped / overbooked messages |
| RS-23-2 | Processed | RS-23 | Messages processed today / all |
| RS-23-3 | Channel sync log | RS-23 | Every rate and availability update sent |
| RS-23-4 | Rate parity | RS-23 | Hotel rate vs rate on each channel |
| RS-23-D | Message detail panel | RS-23 | All data received, error, suggested mapping |

Pop-up windows:

| Code | Pop-up | Opened from | Purpose |
|---|---|---|---|
| RS-23a | Map Room / Rate & Reprocess | RS-23 | Fix mapping and retry |
| RS-23b | Accept as Overbooking | RS-23 | Create booking beyond availability (approval) |
| RS-23c | Link to Existing Reservation | RS-23 | Attach message to an existing booking |

➡ **Run the Screen Verification Gate (Part A3) for RS-23. Mark `Done` only when every check passes. Then continue.**

#### Off-screen processes in this stage (simulate in the mock service layer; visible effect in the UI; trigger from `dev.html`)

| Code | Process | Runs when | What it does |
|---|---|---|---|
| RS-X06 | Approval router & escalation timer | Action above limit | Sends request to approver; escalates after 30 min |
| RS-X09 | Channel inbound processor | Message from Central reservation system (CRS) / OTA / website | Creates, changes or cancels bookings; failures to RS-23 |
| RS-X10 | Channel outbound push | Inventory or rate change | Sends availability, rates, restrictions to channels; logs result |
| RS-X18 | Scheduled report emailer | Report schedule | Emails reports as PDF / Excel |
| RS-X19 | Audit logger | Every change | Records user, time, old and new values |

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

## Part F – Finishing (simulated processes, polish and final acceptance)

### Stage 10 – Simulated background events, integration stubs and API contract

#### Goal
The real background processes and integrations will be built later by the backend team. In the frontend, make the app **behave as if they exist** so every screen can be demonstrated, and hand over a precise contract.

#### Build
- **Event simulator** in the mock layer: a scheduler and event bus that runs the off-screen processes listed below inside the browser for demos (option-date expiry alerts, advance reminders, pre-arrival messages, waitlist matches, approval escalations, daily inventory snapshot, etc.). Each simulated process shows its effect in the UI (notification, status change, log entry).
- **Integration stubs** – a JS module with the same function names the real version will have, plus a mock implementation for each: messaging (WhatsApp / SMS / email – messages appear in a "Sent messages" log with a WhatsApp-style preview), payment gateway (payment link → "paid" from the simulator), channel manager / Central reservation system (CRS) / Aviv website (test bookings, changes, failures, rate & inventory push).
- **Developer panel** (`dev.html`): trigger every simulated event and process, change business date, switch role, reset data, view the event log.
- **`docs/API_CONTRACT.md`** – every endpoint the frontend uses (method, path, query, request body, response, errors, permission), taken from the service functions, plus the **events/webhooks** the backend must provide for each off-screen process below. Also export `docs/openapi.yaml` (OpenAPI 3.1).
- `js/services/http/client.js` (a `fetch` wrapper with auth header and error mapping) and empty http services, so changing `DATA_MODE` to `"http"` in `js/config.js` later needs no page changes.

#### Shared items in this stage (build with the first screen that uses them; verify on every screen that uses them)

| Code | Output | Type | Produced by |
|---|---|---|---|
| RS-O10 | Advance due reminder | Message | RS-X12 |
| RS-O11 | Pre-arrival message | Message | RS-X14 |

#### Off-screen processes in this stage (simulate in the mock service layer; visible effect in the UI; trigger from `dev.html`)

| Code | Process | Runs when | What it does |
|---|---|---|---|
| RS-X07 | Notification & message sender | Events and schedules | In-app alerts; WhatsApp, email, SMS to guests |
| RS-X11 | Option-date expiry job | Daily / night audit | Alerts or cancels expired tentative bookings |
| RS-X12 | Advance-due reminder job | Daily | Reminds staff and guest of advances due |
| RS-X14 | Pre-arrival message job | 1 day before arrival | Sends pre-arrival message |

➡ **Stage gate (Part A5): verify everything in this stage before starting the next stage.**

### Stage 11 – Delight, onboarding and polish

#### Goal
Make everyone **like** using the software and want to explore it.

#### Build
1. **Onboarding tour** per role on first login (5–7 friendly steps with spotlight), replayable from the help menu.
2. **Personal touches**: greeting by time of day, role-based home dashboard, "Today at The Aviv Kochi" strip (weather placeholder, events, VIP arrivals), achievement toasts for milestones (e.g. "100 bookings this month").
3. **Micro-interactions** review on every main screen: hover, press, focus, success and error states; consistent motion; number count-ups; skeletons.
4. **Empty states and errors**: every list and screen has a designed empty state and a friendly error with a retry.
5. **Speed**: each page loads only its own scripts, `<link rel="prefetch">` for likely next pages, optimistic updates for quick actions, render only visible rows in big tables; target < 1 s page load on localhost and < 150 ms interactions (excluding simulated delay).
6. **Accessibility pass**: keyboard-only walkthrough of the end-to-end workflow, screen-reader labels, contrast, focus order.
7. **Consistency audit**: compare every screen with the Aviv Luxe rules and the screen inventory; produce `docs/UX_AUDIT.md` with before/after notes and fix all issues.
8. **Settings for users**: theme, density, language placeholder (English first), notification preferences, keyboard shortcut help.

#### Stage acceptance checks
- [ ] A new user can complete the tour and make a booking without help.
- [ ] Lighthouse performance ≥ 90 and accessibility ≥ 95 on Reservation Dashboard, New Reservation, Rate Calendar and Room Calendar.
- [ ] `docs/UX_AUDIT.md` lists no open issues.

### Stage 12 – Final testing and complete verification

#### Goal
Prove that every screen, data flow, screen flow and action flow works end to end on mock data.

#### Build
1. **End-to-end checklist + automated walkthrough** in `tests.html` (opens pages in an iframe, fills forms, clicks buttons, checks results) for the reservation journey: setup check (room types, rate plans, rate calendar, policies) → enquiry → availability search → new booking with meal plan and GST → payment link "paid" (simulator) → confirmation → room assignment → modify with re-price → reports. Plus: cancellation with penalty and refund approval, no-show, OTA booking via simulator and channel queue fix, group block with rooming list, waitlist match, room calendar drag move, rate change with derived rates, stop-sell / min-stay restriction, overbooking approval, GST slab boundary (₹7,500). Reset mock data before each test.
2. **Coverage report**: generate `docs/SCREEN_COVERAGE.md` – a table of every code in the screen inventory (RS + RSS + CM: 50 main, 82 sub, 73 pop-ups, 31 processes, 42 outputs = 278) with status Built / Simulated / Tested and the route, component or mock service that implements it. Fix any gaps.
3. **Backend hand-over checklist** in `docs/HANDOVER.md`: API contract and OpenAPI file, list of simulated processes and integrations the backend must build, data shapes, how to switch `DATA_MODE` to `"http"`, open points to confirm with the hotel (room count, Central reservation system (CRS) connection), and what Front Desk (next phase) will need from reservations.

#### Stage acceptance checks
- [ ] `tests.html` passes every unit test and every journey in Chrome with no console errors.
- [ ] `docs/SCREEN_COVERAGE.md` shows 100% of inventory items Built and verified.

### Final Acceptance Gate (the only point where you may say the work is complete)
- [ ] Every code in `docs/BUILD_TRACKER.md` is `Done` with evidence (no `Not started`, `Building`, `Verifying` or unresolved `Blocked`).
- [ ] No *Open links* left; no *Pending workflows* left.
- [ ] Every workflow in Part C run end to end in Chrome, with data checked on every screen it touches.
- [ ] Every data flow in Part C5 and C6 checked: a change on the source screen appears correctly on every "used by" / "sends to" screen.
- [ ] `verify.html?all=1` green, `tests.html` green, console clean on every page in both themes.
- [ ] Line-by-line re-read of this whole file: every requirement is implemented; anything not done is listed with the reason.
- [ ] `docs/FINAL_VERIFICATION.md` written: counts by type (built / verified), workflows run, data flows checked, decisions made, known limits, how to run.
Then tell me: "All Reservation Setup and Reservation screens are built and verified", with the counts.

## Part G – Tracker list (create `docs/BUILD_TRACKER.md` from this)

Total items: **278** – main screens 50, sub-screens 82, pop-ups 73, processes 31, outputs 42.

| # | Stage | Code | Name | Type | Status | Evidence |
|---|---|---|---|---|---|---|
| 1 | Stage 03 | CM-01 | Login | Main screen | Not started |  |
| 2 | Stage 03 | CM-P01 | OTP / PIN Verification | Pop-up of CM-01 | Not started |  |
| 3 | Stage 03 | CM-P02 | Forgot Password | Pop-up of CM-01 | Not started |  |
| 4 | Stage 03 | CM-02 | Global Search Results | Main screen | Not started |  |
| 5 | Stage 03 | CM-P03 | Notifications Panel | pop | Not started |  |
| 6 | Stage 03 | CM-P04 | Request Approval | pop | Not started |  |
| 7 | Stage 03 | CM-P05 | Unsaved Changes | pop | Not started |  |
| 8 | Stage 03 | CM-P06 | Session Timeout Warning | pop | Not started |  |
| 9 | Stage 03 | CM-P07 | Confirm Action | pop | Not started |  |
| 10 | Stage 03 | CM-P08 | Export / Print Options | pop | Not started |  |
| 11 | Stage 03 | CM-P09 | Property Switcher | pop | Not started |  |
| 12 | Stage 03 | CM-X01 | Login & session service | Process (simulated) | Not started |  |
| 13 | Stage 03 | CM-X02 | Permission check | Process (simulated) | Not started |  |
| 14 | Stage 03 | CM-X03 | Backup | Process (simulated) | Not started |  |
| 15 | Stage 04 | RSS-01 | Setup Home (checklist) | Main screen | Not started |  |
| 16 | Stage 04 | RSS-O01 | Setup checklist report | Output of RSS-01 | Not started |  |
| 17 | Stage 04 | RSS-O06 | Setup change audit report | Output of RSS-01 | Not started |  |
| 18 | Stage 04 | RSS-02 | Hotel Details | Main screen | Not started |  |
| 19 | Stage 04 | RSS-03 | Room Types | Main screen | Not started |  |
| 20 | Stage 04 | RSS-03a | Room Type Form | Sub-screen of RSS-03 | Not started |  |
| 21 | Stage 04 | RSS-04 | Rooms | Main screen | Not started |  |
| 22 | Stage 04 | RSS-04a | Room Form | Sub-screen of RSS-04 | Not started |  |
| 23 | Stage 04 | RSS-P01 | Import Rooms from Excel | Pop-up of RSS-04 | Not started |  |
| 24 | Stage 04 | RSS-P02 | Out-of-Order Period | Pop-up of RSS-04 | Not started |  |
| 25 | Stage 04 | RSS-P03 | Bulk Edit Rooms | Pop-up of RSS-04 | Not started |  |
| 26 | Stage 04 | RSS-O02 | Room list export | Output of RSS-04 | Not started |  |
| 27 | Stage 04 | RSS-05 | Meal Plans | Main screen | Not started |  |
| 28 | Stage 04 | RSS-P04 | Meal Plan Form | Pop-up of RSS-05 | Not started |  |
| 29 | Stage 04 | RSS-06 | Taxes | Main screen | Not started |  |
| 30 | Stage 04 | RSS-06a | Tax Slab Form | Sub-screen of RSS-06 | Not started |  |
| 31 | Stage 04 | RSS-P25 | Tax Change Effective-date Confirm | Pop-up of RSS-06 | Not started |  |
| 32 | Stage 04 | RSS-07 | Rate Plans | Main screen | Not started |  |
| 33 | Stage 04 | RSS-07a | Rate Plan – Basic | Sub-screen of RSS-07 | Not started |  |
| 34 | Stage 04 | RSS-07b | Rate Plan – Prices & extras | Sub-screen of RSS-07 | Not started |  |
| 35 | Stage 04 | RSS-07c | Rate Plan – Inclusions | Sub-screen of RSS-07 | Not started |  |
| 36 | Stage 04 | RSS-07d | Rate Plan – Policies | Sub-screen of RSS-07 | Not started |  |
| 37 | Stage 04 | RSS-07e | Rate Plan – Channels & window | Sub-screen of RSS-07 | Not started |  |
| 38 | Stage 04 | RSS-P05 | Copy Rate Plan | Pop-up of RSS-07 | Not started |  |
| 39 | Stage 04 | RSS-08 | Rate Calendar | Main screen | Not started |  |
| 40 | Stage 04 | RSS-P06 | Rate Calendar Bulk Update | Pop-up of RSS-08 | Not started |  |
| 41 | Stage 04 | RSS-P07 | Copy Rate Period | Pop-up of RSS-08 | Not started |  |
| 42 | Stage 04 | RSS-P08 | Preview Rate Changes | Pop-up of RSS-08 | Not started |  |
| 43 | Stage 04 | RSS-O03 | Rate sheet | Output of RSS-08 | Not started |  |
| 44 | Stage 04 | RSS-O04 | Rate calendar export | Output of RSS-08 | Not started |  |
| 45 | Stage 04 | RSS-09 | Seasons & Special Dates | Main screen | Not started |  |
| 46 | Stage 04 | RSS-P09 | Season / Special Date Form | Pop-up of RSS-09 | Not started |  |
| 47 | Stage 04 | RSS-10 | Restrictions | Main screen | Not started |  |
| 48 | Stage 04 | RSS-P10 | Bulk Restriction Update | Pop-up of RSS-10 | Not started |  |
| 49 | Stage 04 | RSS-11 | Inventory & Overbooking | Main screen | Not started |  |
| 50 | Stage 04 | RSS-P11 | Overbooking / Allotment Form | Pop-up of RSS-11 | Not started |  |
| 51 | Stage 04 | RSS-12 | Cancellation & No-show Policies | Main screen | Not started |  |
| 52 | Stage 04 | RSS-12a | Cancellation Policy Form | Sub-screen of RSS-12 | Not started |  |
| 53 | Stage 04 | RSS-13 | Advance & Guarantee Policies | Main screen | Not started |  |
| 54 | Stage 04 | RSS-13a | Advance Policy Form | Sub-screen of RSS-13 | Not started |  |
| 55 | Stage 04 | RSS-14 | Reservation Parameters | Main screen | Not started |  |
| 56 | Stage 04 | RSS-15 | Sources, Segments & Channels | Main screen | Not started |  |
| 57 | Stage 04 | RSS-15-1 | Sources tab | Sub-screen of RSS-15 | Not started |  |
| 58 | Stage 04 | RSS-15-2 | Segments tab | Sub-screen of RSS-15 | Not started |  |
| 59 | Stage 04 | RSS-15-3 | Channels tab | Sub-screen of RSS-15 | Not started |  |
| 60 | Stage 04 | RSS-P12 | Source / Segment / Channel Form | Pop-up of RSS-15 | Not started |  |
| 61 | Stage 04 | RSS-16 | Channel Mapping | Main screen | Not started |  |
| 62 | Stage 04 | RSS-P13 | Channel Mapping Form | Pop-up of RSS-16 | Not started |  |
| 63 | Stage 04 | RSS-17 | Add-ons & Packages | Main screen | Not started |  |
| 64 | Stage 04 | RSS-17a | Package Form | Sub-screen of RSS-17 | Not started |  |
| 65 | Stage 04 | RSS-P14 | Add-on Form | Pop-up of RSS-17 | Not started |  |
| 66 | Stage 04 | RSS-18 | Guest Lists | Main screen | Not started |  |
| 67 | Stage 04 | RSS-18-1 | VIP levels tab | Sub-screen of RSS-18 | Not started |  |
| 68 | Stage 04 | RSS-18-2 | Preferences tab | Sub-screen of RSS-18 | Not started |  |
| 69 | Stage 04 | RSS-18-3 | Titles tab | Sub-screen of RSS-18 | Not started |  |
| 70 | Stage 04 | RSS-18-4 | Countries & states tab | Sub-screen of RSS-18 | Not started |  |
| 71 | Stage 04 | RSS-P15 | List Item Form | Pop-up of RSS-18 | Not started |  |
| 72 | Stage 04 | RSS-19 | Special Request Codes | Main screen | Not started |  |
| 73 | Stage 04 | RSS-P16 | Special Request Code Form | Pop-up of RSS-19 | Not started |  |
| 74 | Stage 04 | RSS-20 | Reason Codes | Main screen | Not started |  |
| 75 | Stage 04 | RSS-P17 | Reason Code Form | Pop-up of RSS-20 | Not started |  |
| 76 | Stage 04 | RSS-21 | Message & Document Templates | Main screen | Not started |  |
| 77 | Stage 04 | RSS-21a | Template Editor | Sub-screen of RSS-21 | Not started |  |
| 78 | Stage 04 | RSS-P18 | Template Preview & Test Send | Pop-up of RSS-21 | Not started |  |
| 79 | Stage 04 | RSS-22 | Numbering Series | Main screen | Not started |  |
| 80 | Stage 04 | RSS-P19 | Numbering Series Form | Pop-up of RSS-22 | Not started |  |
| 81 | Stage 04 | RSS-23 | Payment Modes & Currencies | Main screen | Not started |  |
| 82 | Stage 04 | RSS-23-1 | Payment modes tab | Sub-screen of RSS-23 | Not started |  |
| 83 | Stage 04 | RSS-23-2 | Currencies & rates tab | Sub-screen of RSS-23 | Not started |  |
| 84 | Stage 04 | RSS-P20 | Payment Mode Form | Pop-up of RSS-23 | Not started |  |
| 85 | Stage 04 | RSS-P21 | Exchange Rate Entry | Pop-up of RSS-23 | Not started |  |
| 86 | Stage 04 | RSS-24 | Users & Roles | Main screen | Not started |  |
| 87 | Stage 04 | RSS-24a | User Form | Sub-screen of RSS-24 | Not started |  |
| 88 | Stage 04 | RSS-24b | Role Permissions Matrix | Sub-screen of RSS-24 | Not started |  |
| 89 | Stage 04 | RSS-P22 | Reset Password / Unlock User | Pop-up of RSS-24 | Not started |  |
| 90 | Stage 04 | RSS-O05 | User & permission report | Output of RSS-24 | Not started |  |
| 91 | Stage 04 | RSS-25 | Approval Limits | Main screen | Not started |  |
| 92 | Stage 04 | RSS-P23 | Approval Limit Form | Pop-up of RSS-25 | Not started |  |
| 93 | Stage 04 | RSS-26 | Pricing Rules (optional) | Main screen | Not started |  |
| 94 | Stage 04 | RSS-P24 | Pricing Rule Form | Pop-up of RSS-26 | Not started |  |
| 95 | Stage 04 | RSS-P26 | Deactivate Confirm | pop | Not started |  |
| 96 | Stage 04 | RSS-X01 | Rate derivation engine | Process (simulated) | Not started |  |
| 97 | Stage 04 | RSS-X02 | Setup validation | Process (simulated) | Not started |  |
| 98 | Stage 04 | RSS-X03 | Channel push of rates & restrictions | Process (simulated) | Not started |  |
| 99 | Stage 04 | RSS-X04 | Excel import processor | Process (simulated) | Not started |  |
| 100 | Stage 04 | RSS-X05 | Numbering year reset | Process (simulated) | Not started |  |
| 101 | Stage 04 | RSS-X06 | Tax effective-date switch | Process (simulated) | Not started |  |
| 102 | Stage 04 | RSS-X07 | Pricing rule evaluator | Process (simulated) | Not started |  |
| 103 | Stage 04 | RSS-X08 | Setup audit logger | Process (simulated) | Not started |  |
| 104 | Stage 05 | RS-01 | Reservation Dashboard | Main screen | Not started |  |
| 105 | Stage 05 | RS-02 | Enquiry Entry | Main screen | Not started |  |
| 106 | Stage 05 | RS-02a | Send Quote | Pop-up of RS-02 | Not started |  |
| 107 | Stage 05 | RS-02b | Mark Enquiry Lost | Pop-up of RS-02 | Not started |  |
| 108 | Stage 05 | RS-O01 | Quote | Output of RS-02 | Not started |  |
| 109 | Stage 05 | RS-03 | Enquiry List | Main screen | Not started |  |
| 110 | Stage 05 | RS-03a | Reassign Enquiries | Pop-up of RS-03 | Not started |  |
| 111 | Stage 05 | RS-04 | Availability & Rate Search | Main screen | Not started |  |
| 112 | Stage 05 | RS-04-1 | Stay view | Sub-screen of RS-04 | Not started |  |
| 113 | Stage 05 | RS-04-2 | Calendar view | Sub-screen of RS-04 | Not started |  |
| 114 | Stage 05 | RS-O13 | Rate sheet for reception | Output of RS-04 | Not started |  |
| 115 | Stage 05 | RS-X01 | Availability & inventory engine | Process (simulated) | Not started |  |
| 116 | Stage 05 | RS-X02 | Rate & tax calculator | Process (simulated) | Not started |  |
| 117 | Stage 05 | RS-X03 | Restriction checker | Process (simulated) | Not started |  |
| 118 | Stage 05 | RS-X04 | Numbering service | Process (simulated) | Not started |  |
| 119 | Stage 05 | RS-X13 | Enquiry follow-up reminder | Process (simulated) | Not started |  |
| 120 | Stage 06 | RS-05 | New Reservation | Main screen | Not started |  |
| 121 | Stage 06 | RS-05-A | Section A – Stay details | Sub-screen of RS-05 | Not started |  |
| 122 | Stage 06 | RS-05-B | Section B – Primary guest | Sub-screen of RS-05 | Not started |  |
| 123 | Stage 06 | RS-05-C | Section C – Rooms and rates | Sub-screen of RS-05 | Not started |  |
| 124 | Stage 06 | RS-05-D | Section D – Billing and payment | Sub-screen of RS-05 | Not started |  |
| 125 | Stage 06 | RS-05-E | Section E – Add-ons and extras | Sub-screen of RS-05 | Not started |  |
| 126 | Stage 06 | RS-05-F | Section F – Requests and notes | Sub-screen of RS-05 | Not started |  |
| 127 | Stage 06 | RS-05-G | Section G – Communication | Sub-screen of RS-05 | Not started |  |
| 128 | Stage 06 | RS-05-R | Summary panel | Sub-screen of RS-05 | Not started |  |
| 129 | Stage 06 | RS-05a | Guest Search | Pop-up of RS-05 | Not started |  |
| 130 | Stage 06 | RS-05b | Quick Guest Create | Pop-up of RS-05 | Not started |  |
| 131 | Stage 06 | RS-05c | Daily Rate Breakdown | Pop-up of RS-05 | Not started |  |
| 132 | Stage 06 | RS-05d | Sharer / Additional Guest | Pop-up of RS-05 | Not started |  |
| 133 | Stage 06 | RS-05e | Billing Instructions | Pop-up of RS-05 | Not started |  |
| 134 | Stage 06 | RS-05f | Add-ons & Extras | Pop-up of RS-05 | Not started |  |
| 135 | Stage 06 | RS-05g | Duplicate Booking Warning | Pop-up of RS-05 | Not started |  |
| 136 | Stage 06 | RS-05h | Blacklist / Credit Limit Warning | Pop-up of RS-05 | Not started |  |
| 137 | Stage 06 | RS-X05 | Duplicate & blacklist checker | Process (simulated) | Not started |  |
| 138 | Stage 06 | RS-X20 | Arrivals & department feed | Process (simulated) | Not started |  |
| 139 | Stage 07 | RS-06 | Reservation Search / List | Main screen | Not started |  |
| 140 | Stage 07 | RS-06a | Save Filter View | Pop-up of RS-06 | Not started |  |
| 141 | Stage 07 | RS-07 | Reservation Details | Main screen | Not started |  |
| 142 | Stage 07 | RS-07-1 | Summary tab | Sub-screen of RS-07 | Not started |  |
| 143 | Stage 07 | RS-07-2 | Guests tab | Sub-screen of RS-07 | Not started |  |
| 144 | Stage 07 | RS-07-3 | Rooms & Rates tab | Sub-screen of RS-07 | Not started |  |
| 145 | Stage 07 | RS-07-4 | Payments tab | Sub-screen of RS-07 | Not started |  |
| 146 | Stage 07 | RS-07-5 | Billing tab | Sub-screen of RS-07 | Not started |  |
| 147 | Stage 07 | RS-07-6 | Add-ons & Requests tab | Sub-screen of RS-07 | Not started |  |
| 148 | Stage 07 | RS-07-7 | Notes & Files tab | Sub-screen of RS-07 | Not started |  |
| 149 | Stage 07 | RS-07-8 | Communication tab | Sub-screen of RS-07 | Not started |  |
| 150 | Stage 07 | RS-07-9 | History tab | Sub-screen of RS-07 | Not started |  |
| 151 | Stage 07 | RS-07-10 | Linked tab | Sub-screen of RS-07 | Not started |  |
| 152 | Stage 07 | RS-07a | Split Reservation | Pop-up of RS-07 | Not started |  |
| 153 | Stage 07 | RS-07b | Add to / Remove from Group | Pop-up of RS-07 | Not started |  |
| 154 | Stage 07 | RS-07c | Add Note / Upload File | Pop-up of RS-07 | Not started |  |
| 155 | Stage 07 | RS-O14 | Pre-filled registration card | Output of RS-07 | Not started |  |
| 156 | Stage 07 | RS-08 | Modify Reservation | Main screen | Not started |  |
| 157 | Stage 07 | RS-08-C | Changes panel | Sub-screen of RS-08 | Not started |  |
| 158 | Stage 07 | RS-08a | Re-price Decision | Pop-up of RS-08 | Not started |  |
| 159 | Stage 07 | RS-09 | Room Assignment | Main screen | Not started |  |
| 160 | Stage 07 | RS-09a | Auto-assign Preview | Pop-up of RS-09 | Not started |  |
| 161 | Stage 07 | RS-09b | Upgrade Reason | Pop-up of RS-09 | Not started |  |
| 162 | Stage 07 | RS-09c | Swap Rooms Confirm | Pop-up of RS-09 | Not started |  |
| 163 | Stage 07 | RS-10 | Payments & Deposits | Main screen | Not started |  |
| 164 | Stage 07 | RS-10-S | Deposit summary and payment list | Sub-screen of RS-10 | Not started |  |
| 165 | Stage 07 | RS-10a | Payment Link | Pop-up of RS-10 | Not started |  |
| 166 | Stage 07 | RS-10b | Refund | Pop-up of RS-10 | Not started |  |
| 167 | Stage 07 | RS-10c | Transfer Deposit | Pop-up of RS-10 | Not started |  |
| 168 | Stage 07 | RS-10d | Void Payment | Pop-up of RS-10 | Not started |  |
| 169 | Stage 07 | RS-10e | Receipt Preview | Pop-up of RS-10 | Not started |  |
| 170 | Stage 07 | RS-O08 | Advance receipt | Output of RS-10 | Not started |  |
| 171 | Stage 07 | RS-O09 | Payment link message | Output of RS-10 | Not started |  |
| 172 | Stage 07 | RS-11 | Confirmation & Voucher | Main screen | Not started |  |
| 173 | Stage 07 | RS-O02 | Booking confirmation / voucher | Output of RS-11 | Not started |  |
| 174 | Stage 07 | RS-O03 | Tentative confirmation | Output of RS-11 | Not started |  |
| 175 | Stage 07 | RS-O04 | Amendment confirmation | Output of RS-11 | Not started |  |
| 176 | Stage 07 | RS-O05 | Cancellation note | Output of RS-11 | Not started |  |
| 177 | Stage 07 | RS-O06 | Pro-forma invoice | Output of RS-11 | Not started |  |
| 178 | Stage 07 | RS-O07 | Travel agent voucher | Output of RS-11 | Not started |  |
| 179 | Stage 07 | RS-12 | Cancellation | Main screen | Not started |  |
| 180 | Stage 07 | RS-12a | Penalty Waiver Request | Pop-up of RS-12 | Not started |  |
| 181 | Stage 07 | RS-13 | No-show & Reinstate | Main screen | Not started |  |
| 182 | Stage 07 | RS-13-1 | No-show tab | Sub-screen of RS-13 | Not started |  |
| 183 | Stage 07 | RS-13-2 | Reinstate tab | Sub-screen of RS-13 | Not started |  |
| 184 | Stage 07 | RS-X08 | Payment gateway listener | Process (simulated) | Not started |  |
| 185 | Stage 07 | RS-X17 | No-show processor | Process (simulated) | Not started |  |
| 186 | Stage 08 | RS-14 | Group Reservation | Main screen | Not started |  |
| 187 | Stage 08 | RS-14-L | Group list | Sub-screen of RS-14 | Not started |  |
| 188 | Stage 08 | RS-14-1 | Group details tab | Sub-screen of RS-14 | Not started |  |
| 189 | Stage 08 | RS-14-2 | Room block grid | Sub-screen of RS-14 | Not started |  |
| 190 | Stage 08 | RS-14-3 | Members tab | Sub-screen of RS-14 | Not started |  |
| 191 | Stage 08 | RS-14-4 | Billing & deposits tab | Sub-screen of RS-14 | Not started |  |
| 192 | Stage 08 | RS-14-5 | Communication tab | Sub-screen of RS-14 | Not started |  |
| 193 | Stage 08 | RS-14-6 | History tab | Sub-screen of RS-14 | Not started |  |
| 194 | Stage 08 | RS-14a | Release Unused Rooms | Pop-up of RS-14 | Not started |  |
| 195 | Stage 08 | RS-15 | Rooming List | Main screen | Not started |  |
| 196 | Stage 08 | RS-15a | Import Validation Results | Pop-up of RS-15 | Not started |  |
| 197 | Stage 08 | RS-16 | Waitlist | Main screen | Not started |  |
| 198 | Stage 08 | RS-16a | Waitlist Entry | Pop-up of RS-16 | Not started |  |
| 199 | Stage 08 | RS-16b | Remove from Waitlist | Pop-up of RS-16 | Not started |  |
| 200 | Stage 08 | RS-O12 | Room-available (waitlist) message | Output of RS-16 | Not started |  |
| 201 | Stage 08 | RS-17 | Room Calendar (Tape Chart) | Main screen | Not started |  |
| 202 | Stage 08 | RS-17-H | Booking hover card | Sub-screen of RS-17 | Not started |  |
| 203 | Stage 08 | RS-17a | Move / Change Dates Confirm | Pop-up of RS-17 | Not started |  |
| 204 | Stage 08 | RS-X15 | Waitlist matcher | Process (simulated) | Not started |  |
| 205 | Stage 08 | RS-X16 | Group cut-off release job | Process (simulated) | Not started |  |
| 206 | Stage 09 | RS-18 | Guest Profile | Main screen | Not started |  |
| 207 | Stage 09 | RS-18-L | Guest list | Sub-screen of RS-18 | Not started |  |
| 208 | Stage 09 | RS-18-1 | Details tab | Sub-screen of RS-18 | Not started |  |
| 209 | Stage 09 | RS-18-2 | Preferences tab | Sub-screen of RS-18 | Not started |  |
| 210 | Stage 09 | RS-18-3 | Documents tab | Sub-screen of RS-18 | Not started |  |
| 211 | Stage 09 | RS-18-4 | Stay history tab | Sub-screen of RS-18 | Not started |  |
| 212 | Stage 09 | RS-18-5 | Future reservations tab | Sub-screen of RS-18 | Not started |  |
| 213 | Stage 09 | RS-18-6 | Notes tab | Sub-screen of RS-18 | Not started |  |
| 214 | Stage 09 | RS-18-7 | Consent tab | Sub-screen of RS-18 | Not started |  |
| 215 | Stage 09 | RS-18-8 | History tab | Sub-screen of RS-18 | Not started |  |
| 216 | Stage 09 | RS-18a | Merge Profiles | Pop-up of RS-18 | Not started |  |
| 217 | Stage 09 | RS-18b | Blacklist Guest | Pop-up of RS-18 | Not started |  |
| 218 | Stage 09 | RS-19 | Company / Travel Agent Account | Main screen | Not started |  |
| 219 | Stage 09 | RS-19-L | Account list | Sub-screen of RS-19 | Not started |  |
| 220 | Stage 09 | RS-19-1 | Details tab | Sub-screen of RS-19 | Not started |  |
| 221 | Stage 09 | RS-19-2 | Contacts tab | Sub-screen of RS-19 | Not started |  |
| 222 | Stage 09 | RS-19-3 | Contracted rates tab | Sub-screen of RS-19 | Not started |  |
| 223 | Stage 09 | RS-19-4 | Credit & billing tab | Sub-screen of RS-19 | Not started |  |
| 224 | Stage 09 | RS-19-5 | Production tab | Sub-screen of RS-19 | Not started |  |
| 225 | Stage 09 | RS-19-6 | History tab | Sub-screen of RS-19 | Not started |  |
| 226 | Stage 09 | RS-19a | Add Contract Rate | Pop-up of RS-19 | Not started |  |
| 227 | Stage 09 | RS-20 | Approvals | Main screen | Not started |  |
| 228 | Stage 09 | RS-20-1 | Pending for me | Sub-screen of RS-20 | Not started |  |
| 229 | Stage 09 | RS-20-2 | My requests | Sub-screen of RS-20 | Not started |  |
| 230 | Stage 09 | RS-20-3 | Approval history | Sub-screen of RS-20 | Not started |  |
| 231 | Stage 09 | RS-20-D | Request detail drawer | Sub-screen of RS-20 | Not started |  |
| 232 | Stage 09 | RS-20a | Approve / Reject Decision | Pop-up of RS-20 | Not started |  |
| 233 | Stage 09 | RS-21 | Reservation Reports | Main screen | Not started |  |
| 234 | Stage 09 | RS-21-1 | Report list | Sub-screen of RS-21 | Not started |  |
| 235 | Stage 09 | RS-21-2 | Report viewer | Sub-screen of RS-21 | Not started |  |
| 236 | Stage 09 | RS-21a | Schedule Report | Pop-up of RS-21 | Not started |  |
| 237 | Stage 09 | RS-R01 | Arrivals list | Output of RS-21 | Not started |  |
| 238 | Stage 09 | RS-R02 | Departures list | Output of RS-21 | Not started |  |
| 239 | Stage 09 | RS-R03 | Expected in-house | Output of RS-21 | Not started |  |
| 240 | Stage 09 | RS-R04 | Room availability forecast | Output of RS-21 | Not started |  |
| 241 | Stage 09 | RS-R05 | Occupancy forecast | Output of RS-21 | Not started |  |
| 242 | Stage 09 | RS-R06 | Pickup report | Output of RS-21 | Not started |  |
| 243 | Stage 09 | RS-R07 | Booking pace vs last year | Output of RS-21 | Not started |  |
| 244 | Stage 09 | RS-R08 | Bookings by source / segment / channel | Output of RS-21 | Not started |  |
| 245 | Stage 09 | RS-R09 | Company / agent production | Output of RS-21 | Not started |  |
| 246 | Stage 09 | RS-R10 | Cancellation report | Output of RS-21 | Not started |  |
| 247 | Stage 09 | RS-R11 | No-show report | Output of RS-21 | Not started |  |
| 248 | Stage 09 | RS-R12 | Tentative / option expiry | Output of RS-21 | Not started |  |
| 249 | Stage 09 | RS-R13 | Deposit report | Output of RS-21 | Not started |  |
| 250 | Stage 09 | RS-R14 | Payment receipts register | Output of RS-21 | Not started |  |
| 251 | Stage 09 | RS-R15 | Refund report | Output of RS-21 | Not started |  |
| 252 | Stage 09 | RS-R16 | Enquiry conversion | Output of RS-21 | Not started |  |
| 253 | Stage 09 | RS-R17 | Waitlist report | Output of RS-21 | Not started |  |
| 254 | Stage 09 | RS-R18 | Group block & pickup | Output of RS-21 | Not started |  |
| 255 | Stage 09 | RS-R19 | Rate override & discount | Output of RS-21 | Not started |  |
| 256 | Stage 09 | RS-R20 | VIP & special requests | Output of RS-21 | Not started |  |
| 257 | Stage 09 | RS-R21 | Reservation audit report | Output of RS-21 | Not started |  |
| 258 | Stage 09 | RS-R22 | Channel booking report | Output of RS-21 | Not started |  |
| 259 | Stage 09 | RS-23 | Channel Booking Queue | Main screen | Not started |  |
| 260 | Stage 09 | RS-23-1 | Needs attention | Sub-screen of RS-23 | Not started |  |
| 261 | Stage 09 | RS-23-2 | Processed | Sub-screen of RS-23 | Not started |  |
| 262 | Stage 09 | RS-23-3 | Channel sync log | Sub-screen of RS-23 | Not started |  |
| 263 | Stage 09 | RS-23-4 | Rate parity | Sub-screen of RS-23 | Not started |  |
| 264 | Stage 09 | RS-23-D | Message detail panel | Sub-screen of RS-23 | Not started |  |
| 265 | Stage 09 | RS-23a | Map Room / Rate & Reprocess | Pop-up of RS-23 | Not started |  |
| 266 | Stage 09 | RS-23b | Accept as Overbooking | Pop-up of RS-23 | Not started |  |
| 267 | Stage 09 | RS-23c | Link to Existing Reservation | Pop-up of RS-23 | Not started |  |
| 268 | Stage 09 | RS-X06 | Approval router & escalation timer | Process (simulated) | Not started |  |
| 269 | Stage 09 | RS-X09 | Channel inbound processor | Process (simulated) | Not started |  |
| 270 | Stage 09 | RS-X10 | Channel outbound push | Process (simulated) | Not started |  |
| 271 | Stage 09 | RS-X18 | Scheduled report emailer | Process (simulated) | Not started |  |
| 272 | Stage 09 | RS-X19 | Audit logger | Process (simulated) | Not started |  |
| 273 | Stage 10 | RS-O10 | Advance due reminder | out | Not started |  |
| 274 | Stage 10 | RS-O11 | Pre-arrival message | out | Not started |  |
| 275 | Stage 10 | RS-X07 | Notification & message sender | Process (simulated) | Not started |  |
| 276 | Stage 10 | RS-X11 | Option-date expiry job | Process (simulated) | Not started |  |
| 277 | Stage 10 | RS-X12 | Advance-due reminder job | Process (simulated) | Not started |  |
| 278 | Stage 10 | RS-X14 | Pre-arrival message job | Process (simulated) | Not started |  |

Add three sections at the end of the tracker: **Open links**, **Pending workflows**, **Decisions**.

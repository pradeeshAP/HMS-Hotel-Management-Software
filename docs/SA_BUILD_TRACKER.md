# Super Admin console (SA) + Property Detail (AD-10) – build tracker

> Built 2026-11-19 on the user's request. HTML + CSS only (no JavaScript except the shared Theme Studio, which also got the "fit the menu bar" step).
> The **Super Admin** menu is the *product company's* console: it creates and handles every hotel that runs on Aviv PMS (built for 100 – 200 hotels).
> The hotel-side **Admin** menu keeps users & access, property setup (parameters, common masters, number series, templates, go-live, data import), integrations and system & audit.
> Kit that wrote the pages: `../live screens_ARCHIVE/sa-builders-2026-11-19/` (`build_all.sh`, then `post.sh`). After the first build the HTML is edited by hand like every other page.

## Menu (horizontal tab "Super Admin", vertical groups `so` `sa` `ss` `sr`)
| Group | Items |
|---|---|
| Overview (`so`) | SA-01 Command Centre · SA-08 Fleet Health |
| Property Admin (`sa`) | AD-01 Properties · SA-02 Onboarding · AD-04 Modules & Licence · SA-03 Plans & Billing |
| Support Desk (`ss`) | SA-04 Support Inbox · SA-06 Support Setup · SA-07 Remote Sessions |
| Releases & Notices (`sr`) | SA-09 Releases · SA-10 Broadcasts |

The **Admin** tab keeps: *Property Setup* (`ad`: AD-03 Parameters, AD-05 Common Masters, AD-06 Number Series, AD-07 Templates, AD-08 Go-live, AD-09 Data Import), User & Access, Tools, Integrations, System & Audit.
LG-01 was renamed **Admin Home** (the name Super Admin now belongs to the console). Sidebar copy of every page rewritten by `sanav.py`; `js/core/nav.js` and the horizontal-menu categories in `js/theme/theme-studio.js` updated; the menu bar tightens itself in three steps (`is-t1 … is-t3`, `css/aviv/theme.css`) so ten tabs fit from 1025 px up.

## Screens
| Code | Name | Kind | Page / location | Status |
|---|---|---|---|---|
| AD-10 | Property Detail | Main screen (new) | property-administration/ad-10-property-detail/p-<code>.html (25 hotels) | Done – hero with health score, 6 figures, 8 tabs (Overview, Plan & billing, Modules, People, Technical, Support, Onboarding, Activity), pop-ups: add note, open as support, suspend / reactivate |
| AD-01 | Properties | Directory (rebuilt) | property-administration/ad-01-properties/ | Done – a click on the hotel opens AD-10; **Edit** opens AD-02; views with counts, header Filter, search, group by, sort, bulk bar, export, import hotels, pager |
| AD-02 | Property Form | Form (extended) | property-administration/ad-02-property-form/ | Done – four new sections: Plan and contract, Tenant and access, Key contacts, Aviv account team + section strip; 18 new edit pages `p-<code>.html` |
| AD-04 | Modules & Licence | Menu mapping (rebuilt) | property-administration/ad-04-modules-and-licence/ | Done – by hotel (25 rows, one switch pop-up per hotel `#h-<code>`), by plan, exceptions, original Aviv group grid |
| SA-01 | Command Centre | Main screen | super-admin/sa-01-command-centre/ | Done |
| SA-02 | Onboarding Pipeline | Main screen | super-admin/sa-02-onboarding-pipeline/ | Done – 7-stage board, provision pop-up |
| SA-03 | Plans & Billing | Main screen | super-admin/sa-03-plans-and-billing/ | Done – plans, subscriptions, invoices, rules |
| SA-04 | Support Inbox | Main screen | super-admin/sa-04-support-inbox/ | Done – hotels' Help & Support tickets (CM-04) arrive here |
| SA-05 | Ticket | Main screen (one page per ticket) | super-admin/sa-05-ticket/t-sup-<nnnn>.html (10 tickets) | Done – conversation, SLA timers, hotel card, details, linked, actions |
| SA-06 | Support Setup | Setup | super-admin/sa-06-support-setup/ | Done – categories, priorities and SLA, queues and routing, hours and on-call, canned replies, escalation, automatic messages |
| SA-07 | Remote Sessions | Main screen | super-admin/sa-07-remote-sessions/ | Done – consent-based support access |
| SA-08 | Fleet Health | Main screen | super-admin/sa-08-fleet-health/ | Done |
| SA-09 | Releases | Main screen | super-admin/sa-09-releases/ | Done – rings, rollout plan, checklist |
| SA-10 | Broadcasts | Main screen | super-admin/sa-10-broadcasts/ | Done |
| SA-X01 … SA-X10, BIL-X01/X02 | Background processes | System notes (`<details class="hk-sys">`) | on the screens they serve | Done |

## Demo story (business date 22-10-2026)
25 hotels of 7 customer groups (Aviv Hotels 7, Coastal Crown Resorts 3, Himalaya Retreats 2, Heritage Palace Collection 3, Metro Stay Hotels 4, Lakeview Hospitality 2, independents 4): 17 live, 4 onboarding, 2 trial, 1 suspended (Shimla), 1 closed (Varkala). 1,198 rooms live, MRR ₹4.20 L. Plans Essential ₹180 / Professional ₹260 / Enterprise ₹340 per room per month. Release 26.10.2, next 26.11.0 on 12 Nov. Open tickets 8 (SUP-0419 Candolim Booking.com feed, SUP-0421 Andheri shift close, SUP-0423 Kochi e-mail …). Product-company staff: Sameer Ali (Super Administrator), Vinod Sunny (L2, as in LG-01), Imran Ali (L3), Aditi Shah (L1), Priya Thomas (account manager), Nikhil Bose (onboarding). The data lives in `sa_data.py` of the kit; the seven Aviv hotels use the real values of their AD-02 forms.

## Decisions
- Scale for 100 – 200 hotels: directory views with counts, filters behind the header Filter button, search, group by, sort, bulk bar, pager with page size, the fleet drawn as one tile per hotel, a heat-map row per hotel. The demo shows 25 hotels (no invented rows).
- Customer-side tickets are raised on CM-04 (Help & Support); SA-04 is where they are received and handled. Remote access (CM-P13) lands in SA-07.
- The product company's console uses its own top bar (user Sameer Ali, "All hotels", console notifications).

## Open
- A running ticket number series, plan prices and SLA values are demo values; the GM / product team confirms them.
- Reports (fleet summary, SLA report) are not built yet – the screens export through the shared `data-doc` controls.

## Round 2 (user 2026-11-19) – the big dashboard and the company's own screens
Research and ideas: `docs/SA_RESEARCH.md`. Kit additions in `../live screens_ARCHIVE/sa-builders-2026-11-19/`: `sa_data2.py` (all figures derived from the hotel list), `sa_viz.py` (SVG / CSS chart helpers), `p_sa_d … p_sa_h.py`, `build_sa2.py [codes]`; styles `css/aviv/superadmin2.css` (prefix `sx-`). Sidebar groups now: `so` Overview · `sa` Property Admin · `sb` Plans & Money · `ss` Support Desk · `sn` Our Company · `sr` Releases (sanav.py, nav.js, theme-studio.js updated; ~1,900 pages re-synced).
| Code | Name | Page | Status |
|---|---|---|---|
| SA-01 | Command Centre (rebuilt) | super-admin/sa-01-command-centre/ | Done – hero, 9 anchored sections: needs you, revenue & users (MRR chart, users donut, revenue per user, module use), hotels & billing (average billing, fill, plan mix), bookings & channels (OTA ranking, places), support & problems (tickets per day, who raises most, longest unsolved + who is working), team (presence, marketing progress, polls), subscriptions, aging, payment health, fleet map |
| SA-11 | Hotel Users | sa-11-hotel-users/ (+ h-<code>.html × 25) | Done – seats vs plan, extra users, waiting for first users, recent changes; per hotel: switch a user on / off, unlock, reset, add user |
| SA-12 | Create First Users | sa-12-create-first-users/ | Done – redesigned 2026-11-20 as "Team Studio": hero with hotel switcher, live seat cards (role → access dots), channel tiles, live invitation preview (e-mail / WhatsApp / SMS / link, 4 languages), glass bar with live seat count; own CSS `sa-12-create-first-users.css` |
| SA-13 | Subscriptions | sa-13-subscriptions/ (+ q-<id>.html × 10) | Done – proposals (draft / sent / opened / accepted / declined / expired, aging), plan catalogue incl. custom plans, bring a hotel into a plan, types and life cycle; each proposal: price, approval, history and **Email the proposal** preview (To, Cc, Bcc, send by e-mail / WhatsApp / SMS / link / PDF, attachments, tracking, send later) |
| SA-14 | Policies | sa-14-policies/ | Done – 10 policies with rules, acceptance, review dates, alert rules (WT-01…09), discount approval ladder, new-policy editor |
| SA-15 | Customer Aging | sa-15-customer-aging/ | Done – journey ribbons for every hotel, days with us, receivables by age, cohorts, onboarding age |
| SA-16 | Collections & Payment Health | sa-16-collections-and-payment-health/ | Done – travelling clean / pay late / cheque returned, returned cheques, reminder ladder, payment methods |
| SA-17 | Revenue & Growth | sa-17-revenue-and-growth/ | Done – MRR 12 months, growth movement, customers, states, forecast, unit economics |
| SA-18 | Marketing | sa-18-marketing/ | Done – campaigns with tasks / budget, team effort, funnel, lead sources, calendar |
| SA-19 | Team & Workload | sa-19-team-and-workload/ | Done – 17 staff with live presence, on / off switch, workload, today |
| SA-20 | Team Polls | sa-20-team-polls/ | Done – CSS-only voting (choose one, good / bad, rating), closed results, new poll |
| SA-21 | Market & Channels | sa-21-market-and-channels/ | Done – nine sources ranked by points of fill, by hotel, places, insights |
| SA-22 | Ticket Intelligence | sa-22-ticket-intelligence/ | Done – problem records with owner presence, volume, who raises, open tickets by age, team now |
Demo numbers added: 1,969 users (1,565 active), 106 extra users above plan limits, fleet fill 76 %, 13,876 bookings / ₹16.96 Cr room revenue in 30 days, 7 problem records, 10 proposals, 10 policies, 8 campaigns, 5 polls, cheque returns at Manali / Shimla / Varkala. Votes, switches and sends are static (no backend); see the API notes in SA_RESEARCH.md.

### SA-01 layout v3 (user 2026-11-19, same day)
The dashboard was too long and some cards had blank space. It is now a **compact hero** (title, one line, six one-row figures, about 130 px) and **eight CSS tabs** – Overview (business pulse with rings, needs you, live feed, four insight cards, bookings by source, support now, fleet map), Revenue & users, Hotels (fill-against-bill bubble chart), Channels, Support, Team, Subscriptions, Aging & money – with no section headings. Cards stretch to their row and fill it (`.sx-dash` rules in `superadmin2.css`: rank lists / lists / bars share the free height, one-line rows with `.sx-clamp`, tile rows never leave one tile alone). Source: `p_sa_d3.py` in the kit (`build_sa2.py` uses it; `p_sa_d.py` is the old long page). Screenshots for checking: render copies with one tab checked in headless Chrome (1366 and 1920 wide).

### SA-01 layout v4 (user 2026-11-19, later the same day) – calm dashboard
v3 was still too crowded (8 tabs, ~35 cards, repeated figures). SA-01 is now **one screen, no tabs, 7 cards**: greeting + two actions, four figures (Live hotels, Monthly revenue, Open tickets, Overdue), *Needs you* (5 items) beside the revenue chart, *Hotel health* (one stacked bar, with users and fleet fill) beside *Coming up* (4 renewals / trials / go-lives), and one row of three small cards (Support this week, Money waiting, Bookings by source). Everything else is reached from the sidebar and each card's "see all" link (SA-11 … SA-22). Source `p_sa_d4.py` in the kit (`build_sa2.py` uses it; `p_sa_d3.py` is the old tabbed page). Styles: end of `css/aviv/superadmin2.css`, class `.sx-calm` (24 px card padding, 20 px gaps, phone rules inside max-width 760 px). Rule for later changes: add a figure only if the owner acts on it today; detail belongs on its own screen.

SA-01 v4 update (user 2026-11-19): "Coming up" removed; added Users, Proposals in flight, Support team today and How full the hotels are. Layout: 4 figures · Needs you + Revenue · Hotel health + Users + Bookings by source · Support this week + Money waiting + Support team today · Proposals in flight + How full the hotels are (10 cards).

SA-01 v4 update 2 (user 2026-11-19): "Needs you" and "Support team today" removed; Top customers, Who raises the most tickets, Longest unsolved problems and Most used modules added. Layout: 4 figures · Revenue + Top customers · Hotel health + Users + Bookings by source · Support this week + Money waiting + Who raises tickets · Proposals + How full the hotels · Longest unsolved + Most used modules (12 cards).

SA-01 v4 update 3 (user 2026-11-19): Monthly revenue chart and Most used modules removed; Average billing per hotel, Which places book most, How long hotels have been with us and Where new leads come from added. Layout: 4 figures · Top customers + Average billing · Hotel health + Users + Bookings by source · Support this week + Money waiting + Who raises tickets · Proposals + How full the hotels · Longest unsolved + Places · Hotel age + Lead sources (14 cards).

SA-01 v4 update 4 (user 2026-11-19): no blank space inside cards – Hotel health legend and hotel-age card now fill their height (oldest two hotels added), "How full the hotels are" is one list of six, titles shortened ("Most tickets raised"). Measured: every card ends with normal padding only.

SA-01 v4 update 5 (user 2026-11-19): Users and Bookings by source – ring 150 px on top, legend below with the same type size and spacing as Hotel health; the three cards of that row are one height (396 px). Phone: no overflow.

SA-01 v4 update 6 (user 2026-11-19): "Support this week" replaced by "Revenue by plan" (revenue per active user for Essential / Professional / Enterprise, users above plan).

SA-01 v4 update 7 (user 2026-11-19): "Revenue by plan" replaced by "Leads to hotels" (sales funnel, this quarter).

### Premium forms (user 2026-11-20)
AD-02 and every form pop-up / form card of the console use `css/aviv/superadmin-forms.css` (see BUILD_LOG 2026-11-20). New SA pages with forms must link it after `refresh.css`; AD-02-style pages add `sf-main` to `<main>`.

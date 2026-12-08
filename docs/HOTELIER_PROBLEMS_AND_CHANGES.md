# Hotelier problems, document gaps and every change made – 2026-10-26

Scope: the Reservation (RS) and Reservation Setup (RSS) static screens. HTML + CSS only; nothing was removed from the project, only added or re-arranged. Rebuild with `sh docs/tools/rebuild-static.sh`.

## 1. What was read
* **`05. PMS_Reservation_and_Setup_Revision_1_1.pdf`** (37 pages, Revision 1.1, 22 Oct 2026) – read in full: correction register C01–C12, setup flow, reservation states, inventory rules INV01–04, rates / policy / tax rules RAT01, POL01–02, TAX01, payments PAY01–03, approvals APR01, security SEC01–02, groups GRP01, waitlist WTL01, partial cancellation CAN01, no-show NSH01, channels INT01–03, shared-configuration table, core reservation field contract, setup field contract, decision register D01–D10, acceptance scenarios AT01–AT30, and the screen / sub-screen / dialog / process / output catalogues.
* **Online sources** – 12 searches on hotel-operations problems. The results were mostly vendor blogs and a few surveys (listed in §3), so they show the problems as vendors and trade bodies describe them. **Not every article on the internet was read**; this is a broad sample, not a complete survey.

## 2. Gaps found in the project against the PDF – and what was added

| PDF rule / field | Where it is now |
|---|---|
| Separate lifecycle, guarantee, payment, enquiry states (C08) | RS-07 "Status at a glance"; RS-05 Billing "Guarantee status" (Pending / Satisfied / Waived / Not required); RS-10 guarantee tile |
| Booking version / stale proposals (APR01, AT22) | RS-07 (version), RS-08 (old → proposed table, version, "checked again before applied"), RS-20 (Superseded / Expired, version when asked) |
| Agreed terms kept at confirmation (RAT02) | RS-07 "Agreed terms" card (currency, rate plan, components, override, collected by, net revenue after commission); RS-05 summary (policy versions stored) |
| Per-room-line status (CAN01) | RS-07 Rooms & rates "Room lines" table; RS-12 "Rooms staying active" |
| Exact times in property time zone (INV, POL01) | RS-05 date echo (IST), free-cancellation deadline; RSS-12 deadline basis, no-show cut-off; RSS-14 time zone and business-date fields; RS-13 cut-off 02:00 IST |
| External ID uniqueness, message order (INT01, AT25–26) | RS-05 booking channel + external reservation ID; RS-23 message version, "delivered once"; RSS-15 ordering rule |
| Publication / acknowledgement states, last good sync, outstanding changes (INT02) | RS-23 "Channel health" panel and sync log (Acknowledged / Failed + Retry) |
| Payment events once, allocation, provider ref, reconciliation (PAY01–03, AT14–16) | RS-10: allocate-to, provider reference, guarantee evidence, "Reconciliation check" table; refund states Requested → Approved → Processing → Succeeded / Failed |
| Partial advance does not guarantee (POL02, AT13) | RS-10, RS-05, RSS-13 ("Part payment … stays Pending", smallest amount, deadline, waiver) |
| Group deducting block, pickup, cut-off, return of cancelled members (GRP01, D05, AT17–18) | RS-14 "Contract terms" (block type, exact cut-off, rooming-list due, attrition, member-cancel rules, payment responsibility) with the "20 rooms held, not 25" sum; RS-15 import mode, match key, no-duplicate rule |
| Waitlist priority, validity, timed offer hold, status set (WTL01, AT20) | RS-16 priority, valid until, acceptable room types, contact, offer policy, hold time; statuses Active / Offered / Converted / Expired / Removed |
| No-show cut-off, late arrival, evidence, reinstatement checks (NSH01, AT21) | RS-13 evidence list, late-arrival exception, remaining-nights choice, reinstate checks table, price to use |
| Maintenance overlaps and room conflicts (INV02, AT06–07) | RS-09 "Needs another room · maintenance" list + rules; RS-17 notes (drag checks, hatched bars, clean vs sellable) |
| Inventory commitments (INV03) | RS-04 "How is rooms left counted?" under every room type |
| Tentative holds explicit, expire once (D02, INV04) | **Auto release** (see §4) on RS-05, RS-07, RS-01, RS-02 (optional timed hold), RSS-14 |
| Capacity checks, child age reference, extra bed (AT10) | RS-05 capacity message per room type, child ages "on the arrival date" |
| Consent only where applicable, delivery outcome kept (core contract) | RS-05 consent block; RS-11 consent / sender / language / "sent once" |
| Setup field contract: room type, room, meal, tax, rate plan, restrictions, inventory, policies, add-ons, channel mapping, numbering, approval limits | New "Added in Revision 1.1" blocks inside the existing forms (RSS-03a, 04a, 05, 06a, 07a, 09, 10, 11, 12, 13, 15, 16, 17, 20, 21, 22, 23, 24, 25, 26) – see `docs/tools/generators/setup_extra.py` |
| Tax: inclusive / exclusive, rounding, jurisdiction, which date decides (TAX01, C10) | RSS-06a fields; RSS-02 finance fields |
| Rate coverage across the selling horizon (C05, AT12) | RSS-08 "Coverage check" |
| Room count reconciliation 92 vs 85 (C07, D01) | RSS-04 counts note (physical / active / sellable) + RSS-04a effective dates |
| Decision register D01–D10 kept visible; acceptance scenarios AT01–AT30 | RSS-14: "Decisions the hotel still has to make" (with a Record-decision form) and "Release checks" (all 30 scenarios) |
| Select / approval rules: no self-approval, substitute, expiry (APR01, D08) | RSS-25 form; RS-20 notes |
| Conflict state shown (AT01) | RS-05 "Preview: room just sold" dialog |
| Report name | RS-R12 "Tentative / option expiry" → "Tentative / auto release" |

The Marriott / Bonvoy references in the PDF belong to another property (The Fern Kochi); they were **not** copied – Aviv Club and the Aviv names stay.

## 3. Hotelier problems found online, and the answer added

| Problem reported | Source (vendor / trade) | What the project now does |
|---|---|---|
| Double bookings and wrong availability when PMS and channels get changes at different times; manual edits on OTA sites; slow sync | [Smartness](https://www.smartness.com/en/blog/channel-manager-sync-errors-overbooking), [Hotelogix](https://blog.hotelogix.com/5-major-guest-complaints-that-a-cloud-pms-can-resolve/), [AxisRooms](https://blog.axisrooms.com/avoid-hotel-overbooking/) | RS-23 channel health (last good update, changes waiting, Retry), "PMS is the source of truth" note, duplicate-delivery and out-of-order rules; RS-05 "room just sold" conflict; RS-04 shows how rooms left is counted |
| Slow lookup, many clicks, long training, staff leaving over the PMS (Cloudbeds report: 38% said it influenced leaving) | [Hospitality Net](https://www.hospitalitynet.org/news/4125379.html), [Hotel Business](https://hotelbusiness.com/study-poor-hotel-tech-is-affecting-employee-retention/) | RS-01 **Quick booking** card (walk-in / phone), RS-06 extra filters, dates spelled out on RS-05, plain-language hints on every new field |
| One person handles bookings, check-ins, rooms and reports; errors rise | [Hotelogix](https://blog.hotelogix.com/technologies-to-simplify-the-hotels-front-office-tasks/) | RS-01 **Shift handover notes**; RS-05 request owner, "needed by", progress; RS-20 substitute approver |
| Fragmented guest data; preferences lost | [ASI](https://anandsystems.com/en/the-asi-blog/10-hotel-problems-caused-by-not-using-a-modern-pms) | RS-05 guest alert, preferences carried into bookings, RS-18 privacy controls |
| No-shows with no deposit = zero revenue; chargebacks need proof; OTA terms may differ from the hotel's | [Chargeflow](https://www.chargeflow.io/blog/hotel-no-show-chargebacks), [Hotelogix](https://blog.hotelogix.com/hotel-chargebacks/), [SevenRooms](https://sevenrooms.com/en/blog/reduce-handle-hotel-no-shows/) | RS-13 evidence list; RS-05 "guest accepted the policy" (how, when); "payment collected by" (hotel / OTA / virtual card); OTA terms stored with the booking; advance reminders and release if advance not received |
| Tentative / option bookings that are never released | [Reservit](https://help.reservit.com/EN/how-to-make-a-tentative-booking-with-a-release-dat), [SetupMyHotel SOP](https://setupmyhotel.com/hotel-sop-standard-operating-procedures/front-office-sop/sop-reservations-releasing-tentative-and-non-guaranteed-bookings) | Auto release (72 hours preset), release if advance not paid by a date, late-arrival hold, release time for non-guaranteed bookings (RSS-14) – all configurable |
| Group blocks run on spreadsheets; rooming list, deposits and finance drift apart | [Roommaster](https://www.roommaster.com/blog/hotel-group-booking-software), [Oracle OPERA](https://docs.oracle.com/en/industries/hospitality/opera-cloud/23.1/ocsuh/t_managing_blocks_reservation_deposits_and_cancellations.htm) | RS-14 contract terms (attrition, cut-off, billing split), RS-15 import mode and duplicate rule |
| Date / month mix-ups, missed cancellation deadlines on phone and agent bookings | [AxisRooms](https://blog.axisrooms.com/common-hotel-booking-mistakes), [DMCQuote](https://dmcquote.com/blog/post/common-b2b-hotel-portal-mistakes-cost-agencies-money) | RS-05 spells the dates with weekday and month and shows the exact free-cancellation deadline |
| India: DPDP Act – consent per purpose, no pre-ticked boxes, children, data going to OTAs / gateways | [Revinate](https://www.revinate.com/blog/india-data-privacy-law-hotels-dpdp-act-guest-marketing/), [Bar & Bench](https://www.barandbench.com/view-point/privacy-clauses-at-check-in-how-data-laws-are-reshaping-hotel-contracts) | RS-05 and RS-18 consent (never pre-ticked, how / when / who), guardian consent, retention choice, download / deletion request, ID-document access role |
| India: GST e-invoice for company bills | [Hotelogix](https://hotelogix.com/hotelogix-releases-einvoice-support-for-indian-market) | RS-05 e-invoice flag + place of supply; RS-19 billing rules; RSS-02 e-invoice field |
| India: reception takes about 40% of business (walk-ins and phone); staff message guests from personal WhatsApp | [PhocusWire](https://www.phocuswire.com/Indias-hotel-receptionists-take-more-bookings-than-the-OTAs), [CampaignHQ](https://blog.campaignhq.co/hotel-guest-communication-whatsapp-email-playbook-2026/) | Quick booking; RS-11 and RSS-21 "sent from the hotel business number, never a staff phone", each event sent once |
| Staffing and cost pressure | [AHLA 2026 survey](https://www.ahla.com/node/5205) | Fewer clicks and shared notes (above); no feature depends on extra staff |

Gaps the research did **not** cover (so nothing was added from it): Form C / foreign-guest registration rules, virtual-card chargeback liability, rate-parity enforcement, direct-booking cost data. Check these with the hotel's finance and compliance people.

## 4. The user's earlier request (same day)
* RS-05: *Option date* → **Auto release**, preset 72 hours, active when Status = Tentative; rate fetched when the room category changes; meal plan, price, discount and extras editable (see `docs/BUILD_LOG.md`).

## 5. Design flaws found and fixed
Found by a screenshot review of all 48 pages plus an automatic overflow check. Fixed:
* **RS-04 search bar** – a crowded one-line strip with labels beside tiny boxes → a two-row card with labels above, equal boxes, Meal plan and Rate plan added, one Search button, a short note. Per-night prices now list each night on its own line ("Sat 24 Oct ₹8,799"); "GST 18% + 18%" now reads "GST 18%".
* **Tables wider than the page** (last column cut off): RS-03 (11 → 8 columns), RS-10 (table and payment form now stacked), RS-15, RSS-07; padding rule for wide tables.
* **Filter bars** – buttons grouped on the right, nothing left alone on a row, filters with a button or badge no longer overlap the title buttons (RSS-08).
* **RS-11** document preview rows overlapping; **RS-12 / RS-08** form rows with no gap; **RS-15** clipped phone numbers and "Booked" badges; RS-08 changes panel compact labels.
* Select text running under the chevron; "1 nights / 1 adults / 1 guests / 2 night(s)" wording everywhere (automatic `postfix.py`).
* Hard-coded "arrival is in 2 days" now computed.

## 6. Limits to remember
* Static pages cannot recalculate: totals, the Summary and the fetched rate follow the sample defaults; the backend must calculate, run the release / refund / sync jobs, and enforce every rule above on the server.
* RSS-01 (Setup Home) is a JavaScript page and was left unchanged; the decision register and release checks are on RSS-14 instead.
* Nothing here has been tested by the hotel. The decision register D01–D10 is **open** by design.

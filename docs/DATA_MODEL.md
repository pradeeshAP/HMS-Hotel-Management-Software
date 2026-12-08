# Data model – Aviv PMS (Reservation Setup + Reservation)

Source of truth in code: `js/domain/schemas.js` (rules), `js/domain/models.js` (editor types, generated from the schemas), `js/domain/validators.js` (field rules and booking rules), `js/domain/integrity.js` (whole-database check).
The demo data is built by `js/data/seed.js` from `js/data/seed/*.js` with a seeded random generator – the same business date always gives exactly the same data.
**Run the check any time:** `dev.html` → *Check data* (schemas, references, totals, rooms, inventory).

## Conventions
- **Money** is integer paise (`799900` = ₹7,999). Never decimals. Shown with `formatMoney()` (Indian grouping).
- **Dates** are `YYYY-MM-DD` strings in the hotel's business calendar; **date-times** are ISO strings with `+05:30`.
- **Ids** are readable strings: `rt-wgr`, `R-101`, `FK10234`, `GP-0001`, `AC-001`, `EQ-26-27-0001`, `GRP-0001`, `PAY-00012`, `RC-26-27-00012` …
- Optional fields are left out (not `null`). Unknown fields are rejected.
- Every collection is an array of records; pages reach them only through `js/services/`.

## Collections (70)
| Area | Collections |
|---|---|
| Property & rooms | `property`, `blocks`, `floors`, `roomFeatures`, `roomTypes`, `rooms`, `outOfOrderPeriods` |
| Meals, taxes, rates | `mealPlans`, `taxSlabs`, `ratePlans`, `rateCalendar`, `seasons`, `specialDates`, `restrictions`, `overbookingLimits`, `pricingRules` |
| Policies & parameters | `cancellationPolicies` (includes the no-show charge), `depositPolicies` (advance / guarantee), `reservationParameters` |
| Distribution | `sources`, `segments`, `channels`, `channelMappings` |
| Extras & lists | `outlets`, `addOns`, `packages`, `vipLevels`, `preferenceCodes`, `titles`, `countries`, `states`, `specialRequestCodes`, `reasonCodes` |
| Documents & money | `messageTemplates`, `numberSeries`, `paymentModes`, `currencies`, `exchangeRates` |
| People | `users`, `roles`, `permissions`, `approvalLimits` |
| Guests & accounts | `guests` (GuestProfile), `accounts` (companies / agents / government / airline), `contracts` |
| Bookings | `enquiries`, `reservations`, `reservationRooms`, `reservationNights`, `sharers`, `billingInstructions`, `reservationAddOns`, `specialRequests`, `notes`, `attachments` |
| Money on bookings | `payments`, `paymentLinks`, `refunds`, `cancellations` |
| Groups & waitlist | `groups`, `groupBlocks`, `waitlist` |
| Approvals & channels | `approvalRequests`, `messageLogs`, `channelMessages`, `channelSyncLogs` |
| Inventory | `inventoryDays` |
| Common | `auditLog`, `notifications`, `demo` |

Front Desk has no screens in this phase: `rooms.status` (`ready`, `dirty`, `occupied`, `out-of-order`) and the booking statuses `checked-in` / `checked-out` exist only so availability and room assignment look real.

## Rules the data keeps
1. **Reservation statuses:** `tentative` (option date set) · `confirmed` · `guaranteed` (a guarantee type: card, advance, company, agent) · `checked-in` · `checked-out` · `cancelled` · `no-show`.
2. **Inventory per room type per night** (`inventoryDays`): `free = total − outOfOrder − sold − groupUnpicked`; `sellable = free + overbooking allowance`. *Sold* counts room lines of bookings that are tentative, confirmed, guaranteed, checked-in or checked-out; cancelled and no-show give the room back. Check-out day is free again. An out-of-order period blocks every night from its start date to its end date, **both included**. Group blocks hold `rooms − released − picked` until members are picked. Free is never negative (the integrity check fails otherwise).
3. **Rooms** are never assigned to two stays on the same night, always match the room type of the line, and are never assigned while out of order.
4. **Rates:** only the base plan (`BAR-CP`) stores prices (`rateCalendar`: `rate1` single, `rate2` double). Every other plan is **derived**: base rate ± meal-plan difference per person, then −% / +₹. A stored cell on a derived plan is a manual override. Third adults pay the plan's extra-adult charge; children up to 11 are free (max 2), older children or a third young child count as adults.
5. **GST** on the room tariff per room per night, slab and rate from `taxSlabs` by the price actually charged (after discount) and the stay date: ≤ ₹7,500 → 5% (2.5 + 2.5), above → 18% (9 + 9). Other-state parties pay IGST. CGST is rounded to the paisa and SGST is the remainder, so CGST + SGST always equals the tax.
6. **Booking totals:** `subtotal` = Σ nights net + add-ons; `taxTotal` = Σ nights tax + add-on tax; `total` = both; `paid` = received payments − paid refunds; `balance = total − paid`. For **cancelled / no-show** bookings `total` is the penalty charged (a negative balance means a refund is due).
7. **Numbers:** booking numbers `FK10001…` are in creation order; receipt numbers `RC-<financial year>-nnnnn` run without gaps in time order; `numberSeries.next` always continues after the highest number used.
8. **Audit:** every demo booking, enquiry and approval has a create entry; setup changes show old → new values.
9. **Passwords / OTP are not stored.** The mock sign-in (Stage 03) uses fixed demo credentials.

## The demo data (business date = the computer's date; numbers for 22 Oct 2026)
92 rooms (48 Garden Deluxe, 40 Deluxe, 3 Classic Suites, 1 Premium Suite on 5 floors) · 11 rate plans · 365 days of stored base prices (+45 days of history) ·
400 guests (22% foreign, 10 VIP, 3 blacklisted, one deliberate duplicate) · 30 companies and agents with 10 contracts · 245 bookings in every status (18 arrivals today, 60 rooms occupied, 12 departures, 3 out-of-order periods) ·
2 groups (wedding with 22 rooms/night, conference in Periyar Hall with 35 rooms/night) · 26 enquiries · sold-out suites with a waitlist · 8 approval requests (3 waiting) · 105 channel messages (2 failed, 1 queued) · 10 users in 8 roles with approval limits · 14 message templates · 443 audit entries.
Prices, commissions, meal values, extra-adult charge, add-on tax rates and festival dates are **sample values** (marked in the data) for the hotel to replace in Reservation Setup.

# Journey walk-through (headless Chrome)

Run 2026-10-27T04:14 · site http://localhost:5500

## 1. Booked guest – RS-07 → FD-03 → FD-07 → FD-08 → FD-14 → FD-15 → FD-16

- ✅ RS-07 offers Check in (Front Desk)
- ✅ FD-03 step 1 submit → next
- ✅ FD-03 step 2 submit → next
- ✅ FD-03 step 4 submit → next
- ✅ FD-03 step 5 submit → next
- ✅ FD-03 step 6 submit → next
- ✅ FD-03 step 7 finish → FD-07 after state
- ✅ FD-07 → guest panel → Folio (FD-08)
- ✅ FD-08 Post charge pop-up → posted toast
- ✅ FD-15 step 1 (bill review) FK10187
- ✅ FD-15 step 2 (settlement) FK10187
- ✅ FD-15 step 3 (invoice & key) FK10187
- ✅ FD-15 step 4 (feedback) FK10187
- ✅ FD-14-2 after state + invoice
- ✅ FD-16 invoice → FD-O03

## 2. Foreign / OCI guest – Form III

- ✅ FD-03 for Mr Lukas Keller goes through step 3 (Form III)
- ✅ FD-20 overdue arrival report → mark submitted → FD-20-3
- ✅ FD-15 foreign guest notes Form III
- ✅ FD-20-2 departure → mark submitted
- ✅ FD-O08 data sheet

## 3. Walk-in

- ✅ FD-04 availability → room 204
- ✅ FD-04-2 guest details
- ✅ FD-03 steps 2…7 for the walk-in → FD-07 after state
- ✅ Walk-in has a folio, a bill and a check-out

## 4. Group

- ✅ FD-02 group row → FD-05
- ✅ FD-05-2 room allocation
- ✅ Group master folio

## 5. Online check-in

- ✅ FD-29 list
- ✅ FD-P50 verification → FD-03

## 6. Queue

- ✅ FD-02 Add to queue → FD-02-2 after state
- ✅ Queue list shows the waiting guests
- ✅ Their bags are in FD-24

## 7. During the stay

- ✅ FD-07 → Move room (FD-09) → confirm → FD-07 toast
- ✅ FD-10 extend → save → FD-07 toast
- ✅ Request, message, wake-up, trace entries
- ✅ Paid-out → voucher
- ✅ Foreign exchange → certificate
- ✅ Transport / tour → slip; loyalty; visitor; locker; luggage

## 8. Company billing

- ✅ FD-15 step 2 company transfer pop-up (FK10104)
- ✅ FD-17 pending + transferred
- ✅ FD-17-2 transferred → invoice

## 9. Bill correction

- ✅ FD-16 credit note → FD-O04
- ✅ FD-16 re-open (same day) → FD-07 toast
- ✅ FD-34 closed folio sheet
- ✅ FD-16-3 cancel IRN / retry

## 10. Cashier

- ✅ FD-18 open shift → activity (counter 2)
- ✅ Activity (counter 1) shows expected cash ₹6,080
- ✅ Close shift: blind count → counted
- ✅ Close shift: short count → reason → closed → report
- ✅ FD-36 cash book closing = ₹6,080; handover slip

## 11. Night audit

- ✅ FD-21 console: 5 blocking checks, step bar
- ✅ FD-21 step-02-checkout: Fix → fd-15-check-out-settlement.html#
- ✅ FD-21 step-03-room-status: Fix → fd-06-room-board.html#FD-P33
- ✅ FD-21 step-04-expected-arrivals: Fix → fd-03-check-in.html#
- ✅ FD-21 step-06-pending-bills: Fix → fd-08-guest-folio.html#FD-P09
- ✅ FD-21 step-08-open-paymasters: Fix → fd-08-guest-folio.html#PM-
- ✅ FD-21 step-09-cashiers-card-batch: Fix → fd-18-cashier-shift-close.html
- ✅ RS-13 / RS-08 / RS-09 fixes exist
- ✅ Process (FD-P54) → finish → FD-37 → post → history

## 12. Registers

- ✅ FD-23 return / ship / dispose → closed
- ✅ FD-23 entry
- ✅ FD-24 release
- ✅ FD-25 surrender L-07; FD-15 step 3 warning
- ✅ FD-26 exit, FD-27 acknowledge + entry

## 13. Setup effect + common screens

- ✅ FDS-01 cards open their screens
- ✅ FD-P18 late check-out uses the slab
- ✅ CM-03 address book → contact
- ✅ CM-04 raise ticket; CM-05 password; CM-06 launcher
- ✅ FD-22 report viewer runs a report
- ✅ RS-01 tiles → FD-02 / FD-14

**70 steps · 0 problems**

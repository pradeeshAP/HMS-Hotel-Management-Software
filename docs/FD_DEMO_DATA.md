# FD demo data – one consistent story (brief A2)

> Every Front Desk screen uses exactly these records. They are **derived from the same demo seed as the Reservation screens** (`docs/tools/generators/seed.json`, built from `js/data/seed.js`), so names, rooms, dates and amounts agree with RS-01 … RS-23. The generators read the seed through `docs/tools/fd/fd_data.py` (Front Desk) and `docs/tools/fd/fds_data.py` (Setup). Update this file whenever a generator adds a record.

## 1. Fixed facts
| Item | Value |
|---|---|
| Hotel | The Aviv Kochi · Bristow Road, Willingdon Island, Kochi 682 003, Kerala · **GSTIN 32AACCE1226H1Z9** (state code 32) · 92 rooms (GDR 48, PDR 40, DLS 3, PRS 1) |
| Business date | **Thu 22 Oct 2026** (clock on the top bar 09:42; the night audit of 22 Oct runs at 02:00 on 23 Oct) |
| Shell user | Anita Menon (Reservation Manager) · approvers: Meera Pillai (Front Office Manager), Vikram Nair (General Manager) |
| Front desk staff | Sneha Joseph (agent / cashier, Counter 1, Morning shift 07:00–15:00, opened 07:02, float ₹5,000), Rahul Varma (agent, Evening), Thomas Kurian (night auditor) |
| Counters | Counter 1 (open), Counter 2 (closed) – Setup facts in `fds_data.py` |
| Times / money | Check-in 15:00, check-out 12:00, grace 30 min; early check-in before 06:00 full night, 06:00–10:00 half day; late check-out until 16:00 half day, 16:00–18:00 75 % (to confirm), after 18:00 full night. GST per room per night: ≤ ₹7,500 → 5 % (2.5 + 2.5), above → 18 % (9 + 9). Extra bed ₹1,500 + 18 %. Money is stored in integer paise, shown ₹1,23,456.00 |
| Numbering | Registration card `GRC-2026-000001`; invoice `FKC-INV-2026-27-000001`; credit note `FKC-CN-2026-27-000001`; receipts `RC-26-27-xxxxx` (as in the seed); bookings `FK1xxxx` |
| Limits (GM approval PDF) | Allowance: desk up to 5 %, FOM/duty manager up to 15 %, above GM · refund: FOM up to ₹10,000, above GM · paid-out: desk up to ₹2,000 · cash difference: supervisor up to ₹500 · void same day: FOM · re-open: FOM same day, GM after · credit note: GM · high-balance alert ₹1,00,000 (to confirm) |

## 2. Arrivals today – 18 reservations (RS-01 shows 18)
Source: reservations with `arrival = 2026-10-22`. FD roles (an overlay – nothing here changes the Reservation screens):
| Booking | Guest | Role in the story |
|---|---|---|
| FK10216 | Mrs Swathi Shah | **VIP** (PDR, 1 night, paid in full, card) – check-in journey of the demo; after check-in she is in FD-07 with a “Checked in” toast |
| FK10067 | Mr Lukas Keller (CH) | **Foreign guest**: passport + visa, Form III due within 24 h (FD-20) |
| FK10096 | Mr Hans Mueller (DE) | **OCI cardholder** family, 2 rooms (302, 111) |
| FK10121 | Ms Noura Al Saud (SA) | Foreign guest 2 (tentative → needs guarantee) |
| FK10034 | Ms Pooja Naidu | **Company / agent billed** (AC-018), room 106 |
| FK10239 | Mr Rahul George | Agent billed (AC-027), room 205 (not ready) |
| FK10197 | Mr Rahul Philip | **Online check-in** (pre-registered) – room 401 |
| FK10089 | Dr Shruti Mehta | Online check-in (pre-registered, EP) |
| FK10006 | Mr Ravi Kapoor | **Room not ready → Queue** (room 505 still occupied until 12:00) |
| FK10013 | Mrs Athira Namboothiri | Queue (room 517 occupied until 12:00), tentative |
| FK10091 | Mr Srinivas Mehta | Queue (room 305 occupied until 12:00) |
| FK10039 | Mr Dileep Panicker | 3 rooms, family party |
| group | **GRP-0003** | Group of 4 rooms (overlay in `docs/tools/generators/lib.py`, added when FD-05 is built; RS-14 shows it too) |
| others | FK10015, 10022, 10074, 10146, 10201, 10233 | ordinary arrivals |
| walk-in | “Ms Anjali Menon” (created in the demo by FD-04) | appears only in the *after* state of FD-04 → FD-03 → FD-07 (toast + highlighted row); the Reservation pages are not changed |

## 3. In-house (48 reservations) and departures today (8)
Source: reservations with `status = checked-in` (48 = RS-01 “In house”), departures = `departure = 2026-10-22` (8 = RS-01 “Departures today”: FK10102, 10104, 10108, 10123, 10142, 10172, 10187, 10193). Folio postings are generated deterministically from the reservation nights (room + CGST/SGST per night), plus F&B, laundry, spa, transfer, a paid-out, an allowance and a transfer for the featured folios; payments come from the seed (`payments`). Routing: company-billed folios (FK10029 AC-004, FK10042 AC-010, FK10161 + FK10165 AC-012) pay room + tax through the company window, extras through the guest window. One folio above its credit limit: FK10159 Dr Ayesha Chatterjee. Foreign guests in house (Form III arrival filed or due): Dubois (FR), Fraser (GB), Lindberg (SE), Al Mansoori (AE), Al Farsi (AE), Hughes (GB) ×2, Anderson (CA), Rossi (IT), Moreau (FR), Schneider (DE – departs today, departure report due).

## 4. Rooms
92 rooms from `rooms` (floors 1–5). Statuses derived: occupied (61 rooms of in-house bookings; 13 are due out today), vacant clean/inspected (23), vacant dirty (7), out of order 1 (room 214, 19–26 Oct, AC compressor), out of service 1 (318, TV fault – FD overlay).

## 5. Other registers (all defined – Python modules in `docs/tools/fd/`)
| Area | Module | Key records |
|---|---|---|
| Requests, messages, wake-ups, traces, log book (8 today + 3 older), Form III, paymasters | `fd_regs.py` | 11 requests / complaints, 5 messages, 8 wake-up calls, 6 traces, 12 Form III records (1 arrival overdue, 1 departure due), PM-001 … PM-005 |
| Check-out plan of the 8 departures, invoices, credit notes, IRN, paymaster invoices | `fd_bill.py` | pending outlet postings (FK10187, FK10123, FK10102), express-eligible FK10104 / FK10193 / FK10142, late check-out FK10172 until 15:00, invoices `INV/26-27/003800…` today, 35 closed folios of October, 8 B2B e-invoices (1 failed, 1 cancelled), `CN/26-27/000117` and `000118` |
| Cash: shift, cash book, exchange | `fd_cash.py` | shift `SH-0422-M` Counter 1, float ₹5,000, cash ₹35,000, card ₹77,558.95, UPI ₹58,277.18, paid-outs ₹5,120, exchange EUR 300 = ₹28,800 → expected cash ₹6,080 = cash-book closing; exchange `FX/26-27/0001` (GBP 200 credited to FK10031) and `0002` (EUR 300 cash, FK10170) |
| Lost & found, luggage, lockers, visitors, log book | `fd_reg2.py` | `LF-2026-0101…0110` (6 stored, 4 closed) + lost reports `LR-2026-0028 / 0029` (renumbered 2026-11-01 to fit the Lost & Found register: items 0001–0100 were found Jan–Sep), `LG-0001…0010` (5 in storage), lockers L-01…L-20 (L-03 / L-07 / L-14 in use, L-09 out of order, L-12 no size), visitors `VP-0001…0012` (2 inside) |
| Advance deposits | `g_fd_m.py` | 83 advances: 39 held, 39 applied at check-in, 3 refunded, 2 forfeited |
| Night audit preview | `g_fd_p.py` | 5 blocking checks open; tonight 69 rooms of 91 sellable (76 %), room revenue ₹5,92,002.95 + GST |
| Account posting | `g_fd_q.py` | journal of 21 Oct, debit = credit |

## 6. Consistency rules the generators assert
nights × rate + GST per night = folio room lines; folio totals = invoice totals; shift totals = sum of payments of the shift; dashboard counts (FD-01) = list counts (FD-02, FD-07, FD-14 …); the counts on Setup Home (FDS-01) = the rows of the setup screens.

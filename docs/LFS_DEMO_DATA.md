# LFS demo data – Lost & Found Setup (2026-11-01)

Custodian **Sunita Rao** (Executive Housekeeper); Security Manager Anil Das; Front Office Manager Meera Pillai; GM Vikram Nair; System Administrator Rahul Menon. Items on Front Desk FD-23: LF-2026-0105 … 0010 (next number LF-2026-0113). Source: `../live screens_ARCHIVE/lfs-builders-2026-11-01/`.

## Categories

| Category | Value class | Retention | Default storage | Default disposal | Witness | Status |
|---|---|---|---|---|---|---|
| Electronics | Valuable | 180 days | Valuables safe | Hand to police | No | Active |
| Mobile phone | Valuable | 180 days | Valuables safe | Hand to police | No | Active |
| Jewellery | Valuable | 180 days | Valuables safe | Hand to police | Yes | Active |
| Watch | Valuable | 180 days | Valuables safe | Hand to police | No | Active |
| Cash | Valuable | 180 days | Valuables safe | Hand to police | Yes | Active |
| Cards / documents | Valuable | 90 days | Valuables safe | Destroy | Yes | Active |
| Passport / ID | Valuable | 30 days | Valuables safe | Hand to police | Yes | Active |
| Clothing | General | 90 days | Store room bins by month | Donate | No | Active |
| Bag / luggage | General | 90 days | Store room bins by month | Donate | No | Active |
| Spectacles | General | 90 days | Store room bins by month | Donate | No | Active |
| Medicines | Perishable | 72 hours | Perishables shelf | Destroy | No | Active |
| Toys | General | 90 days | Store room bins by month | Donate | No | Active |
| Perishable | Perishable | 24 hours | Perishables shelf | Destroy | No | Active |
| Other | General | 90 days | Store room bins by month | Donate | No | Active |
| Books & magazines | General | 90 days | Store room bins by month | Donate | No | Inactive |

## Locations

| Location | Type | Access roles | Two-person | Status |
|---|---|---|---|---|
| Store room bin – Jan | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Feb | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Mar | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Apr | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – May | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Jun | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Jul | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Aug | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Sep | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Oct | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Nov | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Store room bin – Dec | Bin | Executive Housekeeper, Housekeeping desk | No | Active |
| Valuables safe | Safe | Executive Housekeeper, Security, Front Office Manager | Yes | Active |
| Perishables shelf | Shelf | Executive Housekeeper, Housekeeping desk | No | Active |
| Front desk hold (48 h) | Desk hold | Front desk, Front Office Manager | No | Active |
| Luggage room 1 – old L&F shelf | Shelf | Front desk | No | Inactive |

## Disposal methods

| Method | Allowed categories | Recipient | Approval |
|---|---|---|---|
| Donate | Clothing, Bag / luggage, Spectacles, Toys, Other | Snehalayam Charitable Trust, Kochi (to confirm) | Executive Housekeeper |
| Destroy | Cards / documents, Medicines, Perishable, Other | – | Executive Housekeeper |
| Hand to police | Electronics, Mobile phone, Jewellery, Watch, Cash, Passport / ID | Harbour Police Station, Willingdon Island | GM |
| Give to finder | Clothing, Toys, Other | – | GM |
| Return to hotel stock | Bag / luggage, Other | – | Executive Housekeeper |

## Verification and courier

General items: description match · valuables: description and photo ID · third-party release on (letter + ID) · front desk hold 48 h · courier charge: guest pays by payment link · handling fee ₹0.00.

| Courier | Tracking URL |
|---|---|
| Blue Dart | https://www.bluedart.com/tracking |
| DTDC | https://www.dtdc.in/tracking.asp |
| India Post Speed Post | https://www.indiapost.gov.in/ |
| DHL Express (international) | https://www.dhl.com/in-en/home/tracking.html |

## Templates and numbering

Templates: Item found; Ready to collect; Courier options & payment link; Shipped (tracking); Not found – each in email, WhatsApp and SMS. Item numbers LF-YYYY-nnnn (next LF-2026-0113), lost reports LR-YYYY-nnnn (next LR-2026-0030), tag: standard label 50 × 25 mm with QR.

## After-states

- LFS-02 `#added` – Keys & key cards (Valuable, 90 days, Valuables safe, Destroy).
- LFS-03 `#added` – Bulky items cage (Shelf).
- LFS-04 `#added` – Hand to embassy / consulate (Passport / ID, GM).
- LFS-05 / LFS-06 `#saved`; LFS-06 `#preview` – WhatsApp ‘Item found’ for LF-2026-0107 (Mr Sanjay Joseph, room 411, FK10018) and tag LF-2026-0113.

## Audit log (LFS-X01)

- 21 Oct 16:20 · Sunita Rao · LFS-02 · Medicines retention 24 h → 72 h (guest contacted first)
- 20 Oct 11:05 · Anil Das · LFS-03 · Valuables safe access roles + Front Office Manager
- 19 Oct 15:40 · Meera Pillai · LFS-05 · Front desk hold 24 h → 48 h
- 16 Oct 10:10 · Meera Pillai · LFS-06 · WhatsApp version of ‘Courier options’ shortened
- 12 Oct 09:30 · Sunita Rao · LFS-02 · Books & magazines made inactive (merged into Other)

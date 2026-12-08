#!/usr/bin/env python3
"""Give the Export button of a screen a filter pop-up (2026-11-04 change round). Idempotent.

Pressing Export now opens "Export <screen>" with the dates, the kind of rows and the filters that make sense for that
screen (arrivals, departures, bookings made in a period, agents / corporates ...) and a format; nothing is exported
without the user choosing what. Pages are listed in CONFIG below; add a page there and run the script again.

    python tools/add-export-options.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def ic(n, s=15):
    return (f'<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<use href="/assets/icons/sprite.svg#{n}"/></svg>')

def sel(label, options):
    o = "".join(f"<option{' selected' if i == 0 else ''}>{x}</option>" for i, x in enumerate(options))
    return f'<label class="field"><span class="field__label">{label}</span><select class="field__input field__input--select">{o}</select></label>'

def date(label, value):
    return f'<label class="field"><span class="field__label">{label}</span><input class="field__input num" type="date" value="{value}"></label>'

FORMAT = sel("Format", ["Excel (.xlsx)", "CSV", "PDF"])
AGENTS = ["All agents and corporates", "Cochin Marine Services Ltd (CMS)", "Malabar Spice Exports Pvt Ltd (MSE)", "Periyar Infotech Solutions (PIS)", "Kerala Holidays & Tours", "Backwater Trails DMC"]
SOURCES = ["All sources and channels", "Aviv mobile app", "Aviv website", "Booking.com", "Expedia", "MakeMyTrip / Goibibo", "Agoda", "Phone", "E-mail", "Walk-in", "Travel agent", "Corporate"]
ROOMTYPES = ["All room types", "GDLX · Garden Deluxe Room", "PDLX · Pool Deluxe Room", "DLXS · Deluxe Suite", "PRMS · Premium Suite"]

CONFIG = {
    "reservation/rs-06-reservation-search-list": dict(
        code="RS-06", title="Export reservations", desc="Choose the dates and which bookings go into the file – arrivals, departures, bookings made in a period, agents and corporates.",
        fields=[sel("What to export", ["All bookings in these dates", "Arrivals", "Departures", "In house", "Bookings made (created) in these dates", "Cancellations", "No-shows", "Tentative and waitlist"]),
                sel("Dates apply to", ["Arrival date", "Departure date", "Stay date (any night in the range)", "Booking date", "Cancellation date"]),
                date("From", "2026-10-22"), date("To", "2026-10-31"),
                sel("Status", ["All statuses", "Confirmed", "Guaranteed", "Tentative", "In house", "Checked out", "Cancelled", "No-show", "Waitlist"]),
                sel("Agent / corporate", AGENTS), sel("Source / channel", SOURCES), sel("Room type", ROOMTYPES),
                sel("Meal plan", ["All meal plans", "EP", "CP", "MAP", "AP"]), sel("Booked by", ["Anyone", "Anita Mohan", "Rahul Vijay", "Sneha Joseph", "Thomas Kurian"]),
                sel("Columns", ["As shown on screen", "All columns", "Front-desk sheet (booking, guest, room, ETA, balance)", "Accounts sheet (booking, company, rate, advance, balance)"]), FORMAT]),
    "setup/rss-04-rooms": dict(
        code="RSS-04", title="Export rooms", desc="Pick the rooms that go into the file.",
        fields=[sel("Room type", ROOMTYPES), sel("Floor", ["All floors", "First", "Second", "Third", "Fourth", "Fifth"]), sel("Status", ["Active and inactive", "Active only", "Inactive only"]),
                sel("Bed type", ["All bed types", "King", "Twin"]), sel("Columns", ["As shown on screen", "All columns including features"]), FORMAT]),
    "setup/rss-08-rate-calendar": dict(
        code="RSS-08", title="Export the rate calendar", desc="Rates and restrictions for the dates, room types and rate plans you choose.",
        fields=[date("From", "2026-10-22"), date("To", "2026-12-31"), sel("Room type", ROOMTYPES),
                sel("Rate plan", ["All rate plans", "BAR-CP", "BAR-EP", "BAR-MAP", "BAR-AP", "ADV15", "CORP", "AGENT", "GROUP"]),
                sel("Include", ["Rates only", "Rates and restrictions (min stay, closed, CTA / CTD)", "Rates, restrictions and inventory"]),
                sel("Occupancy", ["Single, double and triple", "Single", "Double", "Triple"]), FORMAT]),
    "front-desk/fd-16-invoices-credit-notes": dict(
        code="FD-16", title="Export invoices and credit notes", desc="Dates, document type, who is billed and GST type.",
        fields=[sel("Show", ["Invoices and credit notes", "Tax invoices only", "Credit notes only", "Draft documents"]), sel("Dates apply to", ["Invoice date", "Check-out date", "Arrival date"]),
                date("From", "2026-10-01"), date("To", "2026-10-22"), sel("Billed to", ["Guest and company", "Guest", "Company / agent"]), sel("Company / agent", AGENTS),
                sel("GST type", ["All", "CGST + SGST", "IGST (other state)", "No GST (exempt / foreign)"]), sel("Status", ["All", "Issued", "Cancelled", "Reissued"]), FORMAT]),
    "front-desk/fd-37-account-posting": dict(
        code="FD-37", title="Export account postings", desc="Dates, charge codes and rooms for the file.",
        fields=[date("From", "2026-10-22"), date("To", "2026-10-22"), sel("Charge code group", ["All", "Room", "Food and beverage", "Spa", "Laundry", "Transport", "Taxes", "Payments"]),
                sel("Room / folio", ["All folios", "In-house folios", "Departed folios", "Master / group folios"]), sel("Posted by", ["Anyone", "Reception", "Night audit", "Restaurant POS", "Housekeeping"]),
                sel("Show", ["Posted entries", "Posted and voided entries"]), FORMAT]),
}
# front-desk setup lists: simple status + format
for code, slug in [("FDS-02", "fds-02-room-status-settings"), ("FDS-03", "fds-03-room-features-floors-blocks"), ("FDS-06", "fds-06-id-document-rules"), ("FDS-08", "fds-08-charge-codes"),
                   ("FDS-09", "fds-09-allowance-paid-out-codes"), ("FDS-12", "fds-12-payment-modes-cards-card-machines"), ("FDS-16", "fds-16-devices-printers"),
                   ("FDS-17", "fds-17-guest-request-complaint-types"), ("FDS-19", "fds-19-front-desk-reason-codes"), ("FDS-26", "fds-26-concierge-transport-setup"),
                   ("FDS-29", "fds-29-finance-posting-mapping")]:
    CONFIG[f"front-desk-setup/{slug}"] = dict(code=code, title="Export this list", desc="Choose which rows and columns go into the file.",
        fields=[sel("Rows", ["All rows", "Active only", "Inactive only"]), sel("Changed", ["Any time", "In the last 7 days", "In the last 30 days", "Since the last export"]),
                sel("Columns", ["As shown on screen", "All columns"]), FORMAT])

ANCHOR = re.compile(r'<a class="(btn[^"]*)" href="[^"]*"((?: [a-z-]+="[^"]*")*)>(\s*<svg[^>]*>\s*<use href="/assets/icons/sprite\.svg#download"/>\s*</svg>)\s*(Export[^<]*)</a>')

def modal(code, cfg):
    mid = f"{code}-export"
    body = '<div class="s-grid2">' + "".join(cfg["fields"]) + "</div>"
    return (f'<div class="modal modal--md" id="{mid}" data-code="{mid}" role="dialog" aria-modal="true" aria-labelledby="{mid}-t">'
            f'<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a><div class="modal__box">'
            f'<div class="modal__head"><div><h2 class="modal__title" id="{mid}-t">{cfg["title"]}</h2><p class="modal__desc">{cfg["desc"]}</p></div>'
            f'<a class="modal__close" href="#" aria-label="Close">{ic("x", 18)}</a></div><div class="modal__body">{body}</div>'
            f'<div class="modal__foot"><a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">{ic("download")}Export</a></div></div></div>')

done = 0
for folder, cfg in CONFIG.items():
    p = ROOT / folder / "index.html"
    if not p.exists():
        print("missing", folder); continue
    t = p.read_text(encoding="utf-8")
    mid = f'{cfg["code"]}-export'
    if f'id="{mid}"' in t:
        continue
    n = 0
    def repl(m):
        global n
        n += 1
        attrs = re.sub(r' data-opens="[^"]*"', "", m.group(2))
        return f'<a class="{m.group(1)}" href="#{mid}"{attrs} data-opens="{mid}">{m.group(3)}{m.group(4)}</a>'
    t2 = ANCHOR.sub(repl, t)
    if not n:
        print("no Export button in", folder); continue
    marker = "<!-- Help box"
    pos = t2.index(marker) if marker in t2 else t2.index("</main>")
    t2 = t2[:pos] + modal(cfg["code"], cfg) + "\n          " + t2[pos:]
    p.write_text(t2, encoding="utf-8", newline="")
    done += 1
print(f"Export pop-up added on {done} pages")

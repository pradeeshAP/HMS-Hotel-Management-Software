import re
from pathlib import Path

ROOT = Path(r"D:\PMS (OR) HMS\live screens")
page = ROOT / "common/cm-06-home-launcher/index.html"
text = page.read_text(encoding="utf-8")

ICON = '<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{n}"/></svg>'

def ic(n, s=20):
    return ICON.format(n=n, s=s)

GROUPS = [
    ("Guest journey", "Bookings, arrivals, rooms and events", [
        ("Reservations", "bed", "/reservation/rs-01-reservation-dashboard/", "RS-01", "Bookings, availability, groups, reports"),
        ("Front Desk", "door", "/front-desk/fd-01-front-desk-home/", "FD-01", "Arrivals, check-in, folios, check-out"),
        ("Housekeeping", "broom", "/housekeeping/hk-01-housekeeping-dashboard/", "HK-01", "Room status, cleaning, inspections"),
        ("Banquets & Events", "calendar-range", "/banquets-and-events/bq-01-banquet-dashboard/", "BQ-01", "Enquiries, venues, event bookings"),
    ]),
    ("Food and beverage", "Outlets, kitchens and the minibar", [
        ("Restaurant POS", "utensils", "/restaurant-pos/rt-01-pos-home/", "RT-01", "Tables, orders, bills, room service"),
        ("Kitchen Display", "monitor", "/kitchen-display/kt-01-kds-sign-in-and-station/", "KT-01", "Station tickets and the expo pass"),
        ("Minibar", "minibar", "/minibar/mb-01-minibar-dashboard/", "MB-01", "Room minibar checks and postings"),
    ]),
    ("Back of house", "Supplies, upkeep and the stores", [
        ("Laundry", "layers", "/laundry/la-01-laundry-dashboard/", "LA-01", "Guest and house laundry"),
        ("Linen & Amenities", "package", "/linen-and-amenities/ln-01-linen-and-amenities-dashboard/", "LN-01", "Linen par, issues and amenities"),
        ("Lost & Found", "archive", "/lost-and-found/lf-01-lost-and-found-dashboard/", "LF-01", "Found items and guest reports"),
        ("Engineering", "wrench", "/engineering-and-maintenance/mt-01-engineering-dashboard/", "MT-01", "Work orders and assets"),
        ("Purchase", "clipboard-list", "/purchase/pr-01-purchase-dashboard/", "PR-01", "Requisitions and purchase orders"),
        ("Stores & Inventory", "warehouse", "/stores-and-inventory/st-01-stores-dashboard/", "ST-01", "Receipts, issues and stock"),
        ("Cost Control", "percent", "/cost-control/cc-01-cost-control-dashboard/", "CC-01", "Recipes, costing and variances"),
    ]),
    ("Finance and people", "Money, tax and the team", [
        ("Finance", "wallet", "/receivables-payables-and-banking/fn-01-finance-dashboard/", "FN-01", "Receivables, payables and banking"),
        ("General Ledger", "book-open", "/general-ledger/ac-01-gl-dashboard/", "AC-01", "Vouchers, ledgers and statements"),
        ("Tax & Compliance", "receipt", "/tax-and-compliance/tx-01-tax-dashboard/", "TX-01", "GST registers and returns"),
        ("HR & Payroll", "users", "/hr-and-payroll/hr-01-hr-dashboard/", "HR-01", "Employees, attendance and payroll"),
    ]),
    ("Management", "Pricing, insight and approvals", [
        ("Revenue Management", "trending-up", "/revenue-management/rv-01-revenue-dashboard/", "RV-01", "Rates, forecasts and pick-up"),
        ("Analytics & Reports", "bar-chart", "/analytics-and-reports/an-01-report-library/", "AN-01", "Every report in one library"),
        ("MIS & Budgeting", "gauge", "/mis-and-budgeting/ms-01-mis-dashboard/", "MS-01", "Budgets, actuals and MIS packs"),
        ("My Dashboard & Approvals", "shield-check", "/dashboards-and-approvals/da-01-my-dashboard/", "DA-01", "Requests waiting for you"),
        ("Owner App", "star", "/owner-app-and-multi-property/ow-01-owner-home/", "OW-01", "Group view for owners"),
    ]),
    ("Setup and administration", "Configure the hotel and the system", [
        ("Reservation Setup", "sliders", "/setup/rss-01-setup-home-checklist/", "RSS-01", "Hotel, rooms, rates, policies"),
        ("Front Desk Setup", "cog", "/front-desk-setup/fds-01-front-desk-setup-home/", "FDS-01", "Charge codes, limits, night audit"),
        ("User & Access", "key", "/user-and-access-management/lg-01-super-admin-home/", "LG-01", "Users, roles and permissions"),
        ("Property Administration", "building", "/property-administration/ad-01-properties/", "AD-01", "Properties and their settings"),
        ("Integrations", "link", "/integrations/in-01-integration-catalogue/", "IN-01", "Channels, payments, messaging"),
        ("System & Audit", "shield", "/system-and-audit/sy-01-system-dashboard/", "SY-01", "Health, audit trail, backups"),
    ]),
]

def tile(name, icon, href, code, desc):
    return (
        f'<a class="hm-t" href="{href}" data-leads-to="{code}">\n'
        f'                  <span class="hm-t__ic">{ic(icon, 20)}</span>\n'
        f'                  <span class="hm-t__tx"><strong>{name}</strong><span>{desc}</span></span>\n'
        f'                  <span class="hm-t__go" aria-hidden="true">{ic("arrow-right", 14)}</span>\n'
        f'                </a>'
    )

menu = []
for i, (title, sub, tiles) in enumerate(GROUPS, 1):
    body = "\n                ".join(tile(*t) for t in tiles)
    menu.append(
        f'''<section class="hm-grp" data-code="CM-06-g{i}" aria-labelledby="hm-g{i}">
              <div class="hm-grp__h">
                <h2 id="hm-g{i}">{title}</h2>
                <p>{sub}</p>
              </div>
              <div class="hm-grp__tiles">
                {body}
              </div>
            </section>'''
    )

new_main = f'''<section class="hm-hero" data-code="CM-06-greeting">
            <div class="hm-hero__txt">
              <span class="hm-hero__kicker">The Aviv Kochi · Bristow Road, Willingdon Island</span>
              <h1 class="hm-hero__t">Good morning, Anita</h1>
              <p class="hm-hero__s">Welcome back. Choose a section below to begin your day.</p>
              <div class="hm-hero__btns">
                <span class="code-chip" title="Screen code">CM-06</span>
                <a class="btn" href="#CM-P09">
                  {ic("building", 16)}Change property</a>
                <a class="btn" href="/common/cm-03-address-book/" data-leads-to="CM-03">
                  {ic("book-open", 16)}Address book</a>
                <a class="btn" href="/common/cm-04-help-support/" data-leads-to="CM-04">
                  {ic("help-circle", 16)}Help</a>
              </div>
            </div>
            <div class="hm-hero__art" aria-hidden="true">
              <span class="hm-ring hm-ring--1"></span>
              <span class="hm-ring hm-ring--2"></span>
              <span class="hm-ring hm-ring--3"></span>
              <span class="hm-hero__mark">{ic("leaf", 40)}</span>
            </div>
          </section>
          <div class="hm-menu" data-code="CM-06-tiles">
            {chr(10).join("            " + m if idx else m for idx, m in enumerate(menu))}
          </div>
          '''

start = text.index('<section class="card fd-hello" data-code="CM-06-greeting">')
end = text.index('<div class="modal modal--sm" id="CM-P09"')
text = text[:start] + new_main + text[end:]
page.write_text(text, encoding="utf-8", newline="")
print("CM-06 rebuilt")

"""2026-12-04 breadcrumb fixes (user: Reservations > Guests > Guest Profile, and the same kind of gaps).
Edits only the <nav class="breadcrumb"> block of each page."""
import glob, re

NAV = re.compile(r'<nav class="breadcrumb"[^>]*>.*?</nav>', re.S)
CHEV = '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-right"/></svg>'
changed = {}

def edit(path, fn):
    t = open(path, encoding="utf-8").read()
    m = NAV.search(t)
    if not m:
        return
    nav = fn(m.group(0))
    if nav != m.group(0):
        open(path, "w", encoding="utf-8", newline="").write(t[:m.start()] + nav + t[m.end():])
        changed[path] = 1

def insert_before_current(href, label):
    def fn(nav):
        if f'href="{href}"' in nav:
            return nav
        c = nav.index('aria-current="page"')
        s = nav.rfind('<li>', 0, c)          # the <li> of the current page
        ws = re.search(r'(\s*)$', nav[:s]).group(1)
        return nav[:s] + f'<li>{CHEV}<a href="{href}">{label}</a></li>' + ws + nav[s:]
    return fn

def relabel(href, old, new):
    return lambda nav: nav.replace(f'<a href="{href}">{old}</a>', f'<a href="{href}">{new}</a>')

# 1. Guest profiles: Reservations > Guests > Guest Profile
for p in glob.glob("reservation/rs-18-guest-profile/gp-*.html"):
    edit(p, insert_before_current("/reservation/rs-18-guest-profile/", "Guests"))

# 2. RS-15 Update Rooming: Reservations > Groups > Rooming List > Update Rooming
edit("reservation/rs-15-rooming-list/upload.html", insert_before_current("/reservation/rs-15-rooming-list/", "Rooming List"))

# 3. FD-40 Room Allocation lives in the Front Desk menu
for p in glob.glob("front-desk/fd-40-room-allocation/*.html"):
    edit(p, lambda nav: nav.replace('<a href="/reservation/rs-01-reservation-dashboard/">Reservations</a>',
                                    '<a href="/front-desk/fd-01-front-desk-home/">Front Desk</a>'))

# 4. Sales sits inside the Reservations menu: Reservations > Sales > ... on every Sales page
for p in glob.glob("sales/*/*.html"):
    def add_res(nav):
        if "rs-01-reservation-dashboard" in nav:
            return nav
        return re.sub(r'(<li><a href="/common/cm-06-home-launcher/">Home</a></li>)',
                      r'\1<li>' + CHEV + '<a href="/reservation/rs-01-reservation-dashboard/">Reservations</a></li>', nav, count=1)
    edit(p, add_res)

# 5. crumb labels that differ from the menu label of the screen they open
for p in glob.glob("*/*/*.html"):
    edit(p, lambda nav: relabel("/front-desk/fd-37-account-posting/", "Account Posting", "Business Report")(
                        relabel("/housekeeping/hk-12-guest-service-status/", "Guest Service", "Guest Service Request")(
                        relabel("/front-desk/fd-17-company-billing-city-ledger-transfer/", "Company Billing (City Ledger Transfer)", "Company Billing")(
                        relabel("/laundry/la-02-guest-laundry-orders/", "Delivery &amp; Billing", "Guest Laundry")(nav)))))

print(len(changed), "pages changed")
for k in sorted(changed)[:5]: print(" ", k)

import re, sys
sys.path.insert(0, r"C:\Users\prade\AppData\Local\Temp\claude\32055b4bb70b3c64\fcc29286-80be-4e9a-a7c3-377277f7bdfc\scratchpad")
from rskit import *

PAGE = ROOT / "setup/rss-02-hotel-details/index.html"
t = PAGE.read_text(encoding="utf-8")
if "RSS-02-T10" in t:
    print("already patched"); sys.exit(0)

BAR_CP_SGL = {"GDLX": 7999, "PDLX": 8499, "DLXS": 15999, "PRMS": 24000}
MEAL_PP = {"EP": 0, "CP": 799, "MAP": 1899, "AP": 2849}
TYPES = [("GDLX", "Garden Deluxe Room"), ("PDLX", "Pool Deluxe Room"), ("DLXS", "Deluxe Suite"), ("PRMS", "Premium Suite")]
def rack(ty, plan, occ):
    return BAR_CP_SGL[ty] - 799 + 1500 * (occ - 1) + MEAL_PP[plan] * occ
def inp(v, label):
    return f'<input class="field__input num rg-in" type="text" inputmode="numeric" value="{rupees(v)[1:]}" aria-label="{esc(label)}">'

rows = ""
for ty, nm in TYPES:
    for plan in ("EP", "CP", "MAP", "AP"):
        rows += (f'<tr><td class="dt__td nw" data-label="Room type" data-w2 data-t><span class="code-chip">{ty}</span> {nm}</td><td class="dt__td nw" data-label="Meal plan" data-w2>{plan}</td>'
                 + "".join(f'<td class="dt__td" data-label="{lab}" data-w2>{inp(rack(ty, plan, o), f"{ty} {plan} {lab}")}</td>' for o, lab in ((1, "Single (SGL)"), (2, "Double (DBL)"), (3, "Triple (TPL)")))
                 + f'<td class="dt__td dt__td--right num nw" data-label="Extra adult (bed + meals)" data-w2 data-m>{rupees(1500 + MEAL_PP[plan])}</td></tr>')
grid = ('<div class="s-scroll rss02-gridscroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Rack rate grid</caption><thead><tr>'
        '<th scope="col">Room type</th><th scope="col">Meal plan</th><th scope="col">Single (SGL)</th><th scope="col">Double (DBL)</th><th scope="col">Triple (TPL)</th><th scope="col" class="dt__th--right">Extra adult (bed + meals)</th></tr></thead>'
        f'<tbody>{rows}</tbody></table></div>')

def chk(label, on=True, name=""):
    return f'<label class="arl-col"><input type="checkbox"{" checked" if on else ""}>{label}</label>'
def sw(label, on=True):
    return f'<label class="sw"><input type="checkbox" role="switch"{" checked" if on else ""}><span class="sw__track"></span>{label}</label>'
def fld(label, ctl, hint="", fw=""):
    return f'<div class="field"{fw}><label class="field__label">{label}</label>{ctl}{f"<span class=field__hint>{hint}</span>" if hint else ""}</div>'
def select(opts):
    o = "".join(f"<option{' selected' if i == 0 else ''}>{x}</option>" for i, x in enumerate(opts))
    return f'<div class="field__wrap"><select class="field__input field__input--select">{o}</select></div>'
def num(v, suf=""):
    return f'<div class="field__wrap"><input class="field__input num" type="text" value="{v}">{f"<span class=field__suffix>{suf}</span>" if suf else ""}</div>'

SEASONS = [("Summer", "1 Apr – 30 Jun", "90 %"), ("Monsoon", "1 Jul – 30 Sep", "80 %"), ("Winter", "1 Oct – 20 Dec · 11 Jan – 31 Mar", "100 % (base)"), ("High peak", "21 Dec – 10 Jan · Onam week", "135 %")]
season_rows = "".join(f'<tr><td class="dt__td" data-label="Season" data-w2 data-t><b>{n}</b></td><td class="dt__td" data-label="Dates" data-w2>{d}</td><td class="dt__td dt__td--right num" data-label="Factor on the rack rate" data-w2>{f}</td></tr>' for n, d, f in SEASONS)
season_tbl = ('<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Seasons of the hotel</caption><thead><tr><th scope="col">Season</th><th scope="col">Dates</th>'
              f'<th scope="col" class="dt__th--right">Factor on the rack rate</th></tr></thead><tbody>{season_rows}</tbody></table></div>')

card_grid = (
    '<section class="card" data-code="RSS-02-90"><h2 class="s-card-title">Rate grid</h2>'
    '<p class="field__hint rss02-lead">The rack rate of every room type, meal plan and occupancy – set once when the hotel is created. Rate plans, company rates, group rates and the channel manager all start from this grid.</p>'
    '<div class="rss02-chips"><span class="rss02-chips__l">Occupancies</span>' + chk("Single (SGL)") + chk("Double (DBL)") + chk("Triple (TPL)") + chk("Extra bed")
    + '<span class="rss02-chips__l">Meal plans</span>' + chk("EP") + chk("CP") + chk("MAP") + chk("AP") + '</div>'
    '<div class="s-grid3">'
    + fld("Rack rate is quoted", select(["Per room per night, by occupancy and meal plan", "Per person per night"]))
    + fld("Extra bed (₹ per night)", num("1,500"), "Charged for a third adult or a child above 11", ' data-fw="s"')
    + fld("Child 6 – 11 without a bed", select(["Meals only (half the meal rate)", "Free", "Fixed amount"]), "", ' data-fw="s"')
    + fld("Weekend uplift (Friday, Saturday)", num("10", "%"), "On top of the season factor", ' data-fw="s"')
    + fld("Round rates to", select(["Nearest ₹5", "Nearest ₹10", "Nearest ₹1"]), "", ' data-fw="s"')
    + fld("Rates are shown", select(["Before GST", "Including GST"]), "GST slab follows the price charged: 5 % up to ₹7,500, 18 % above", ' data-fw="s"')
    + '</div><h3 class="rss02-sub">Seasons used by every rate grid</h3>' + season_tbl
    + '<p class="field__hint">Season dates are kept in <a href="/setup/rss-09-seasons-and-special-dates/" data-leads-to="RSS-09">Seasons and Special Dates</a>. Company, agent and group grids take their season dates from here and can add their own date ranges.</p>'
    '<h3 class="rss02-sub">Rack rate grid · Winter (base season)</h3>' + grid +
    '<div class="s-actions s-actions--start"><a class="btn" href="/setup/rss-08-rate-calendar/" data-leads-to="RSS-08">Open the rate calendar</a><a class="btn" href="/setup/rss-07-rate-plans/" data-leads-to="RSS-07">Rate plans</a>'
    '<a class="btn" href="#">' + ic("upload", 15) + 'Upload a rate sheet</a><a class="btn" href="#">' + ic("download", 15) + 'Download the grid</a></div></section>')

CH = [("Booking.com", "BAR-CP", "+0 %", "15 %", "08:15", "ready", "check-circle", "In sync"), ("Expedia", "BAR-CP", "+0 %", "18 %", "08:15", "ready", "check-circle", "In sync"),
      ("MakeMyTrip / Goibibo", "BAR-CP", "−2 %", "17 %", "08:10", "ready", "check-circle", "In sync"), ("Agoda", "BAR-CP", "+0 %", "16 %", "08:15", "tentative", "clock", "Parity check"),
      ("Cleartrip", "BAR-EP", "+0 %", "15 %", "07:45", "ready", "check-circle", "In sync"), ("Aviv website and mobile app", "Member rate", "−5 %", "–", "08:15", "ready", "check-circle", "In sync"),
      ("Corporate booking page", "Company rate grids", "per account", "–", "08:00", "ready", "check-circle", "In sync")]
ch_rows = "".join(
    f'<tr><td class="dt__td" data-label="Send" data-sel><input type="checkbox" checked aria-label="Send to {n}"></td><td class="dt__td nw" data-label="Channel" data-w2 data-t><b>{n}</b></td>'
    f'<td class="dt__td nw" data-label="Rate plan sent" data-w2>{p}</td><td class="dt__td dt__td--right nw" data-label="Adjustment" data-w2>{a}</td><td class="dt__td dt__td--right nw" data-label="Commission" data-w2>{c}</td>'
    f'<td class="dt__td nw" data-label="Last pushed" data-w2>{l}</td><td class="dt__td" data-label="Status" data-s>{pill(k, i, s)}</td></tr>' for n, p, a, c, l, k, i, s in CH)
ch_tbl = ('<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Channels that receive the hotel\'s rates</caption><thead><tr>'
          '<th scope="col"></th><th scope="col">Channel</th><th scope="col">Rate plan sent</th><th scope="col" class="dt__th--right">Adjustment</th><th scope="col" class="dt__th--right">Commission</th><th scope="col">Last pushed</th><th scope="col">Status</th></tr></thead>'
          f'<tbody>{ch_rows}</tbody></table></div>')
card_cm = (
    '<section class="card" data-code="RSS-02-91"><h2 class="s-card-title">Channel manager connectivity</h2>'
    '<p class="field__hint rss02-lead">The channel manager carries the hotel\'s rates, availability and restrictions to the OTAs and brings their bookings back (RS-23). Mapping of room and rate codes is in <a href="/setup/rss-16-channel-mapping/" data-leads-to="RSS-16">Channel Mapping</a>.</p>'
    '<div class="s-grid3">'
    + fld("Channel manager", select(["Derbysoft", "SiteMinder", "RateGain", "eZee Centrix", "None – update OTAs by hand"]))
    + fld("Property ID at the channel manager", '<input class="field__input" type="text" value="ZKC-KOCHI-001">', "Given by the channel manager", "")
    + fld("Connection", '<div class="rss02-status">' + pill("ready", "check-circle", "Connected") + '<span class="field__hint">Last sync 22 Oct 08:15</span></div>')
    + fld("How often rates go out", select(["As soon as a rate changes", "Every 15 minutes", "Every hour", "Once a day at 02:00"]), "", ' data-fw="s"')
    + fld("Send rates for the next", num("365", "days"), "", ' data-fw="s"')
    + fld("Rates sent are", select(["Before GST", "Including GST"]), "OTAs add their own tax display", ' data-fw="s"')
    + '</div><div class="rss02-sws">' + sw("Send rates") + sw("Send availability") + sw("Send restrictions (min stay, closed, CTA / CTD)") + sw("Bring OTA bookings back into the Channel Booking Queue") + '</div>'
    '<h3 class="rss02-sub">Channels that receive the rates</h3>' + ch_tbl +
    '<p class="field__hint">Rates for one company or agent are set on that account in <a href="/reservation/rs-19-company-travel-agent-account/" data-leads-to="RS-19">Corporate</a> (rate grid by season, meal plan and occupancy) and are sent only to the booking pages or channels ticked there.</p>'
    '<div class="s-actions s-actions--start"><a class="btn" href="#">' + ic("refresh", 15) + 'Test the connection</a><a class="btn" href="#">' + ic("send", 15) + 'Push all rates now</a>'
    '<a class="btn" href="/reservation/rs-23-channel-booking-queue/" data-leads-to="RS-23">View the sync log</a></div></section>')

panel = (f'<section class="stabs__panel" data-code="RSS-02-T10" aria-label="Rates &amp; distribution">{card_grid}{card_cm}</section>\n                ')

# start-page card (Operations tab)
def opt(name, title, text, on=False):
    return (f'<label class="rss02-opt"><input type="radio" name="start-page"{" checked" if on else ""}><span class="rss02-opt__b"><b>{title}</b><span>{text}</span></span></label>')
card_start = (
    '<section class="card" data-code="RSS-02-92"><h2 class="s-card-title">Start page after sign-in</h2>'
    '<p class="field__hint rss02-lead">What every user sees right after signing in. Information stays inside the screens that need it, so the start page can stay calm.</p>'
    '<div class="rss02-opts">'
    + opt("start", "Welcome page", "A greeting and the module menu in sections – no figures, no lists (recommended)", True)
    + opt("start", "Blank page", "Only the top bar and the side menu")
    + opt("start", "Reservation dashboard", "Arrivals, departures and in-house figures (RS-01)")
    + opt("start", "The screen the user used last", "Opens where the user stopped yesterday")
    + '</div><div class="rss02-sws">' + sw("Let each user choose their own start page in My Profile") + sw("Show a greeting with the user's name") + '</div></section>\n                  ')

# ---- apply
t = t.replace('<input type="radio" name="h2" id="h2-8" aria-label="Systems">', '<input type="radio" name="h2" id="h2-8" aria-label="Systems"><input type="radio" name="h2" id="h2-r" aria-label="Rates &amp; distribution">', 1)
t = t.replace('<label for="h2-8">Systems</label>', '<label for="h2-8">Systems</label>\n                <label for="h2-r">Rates &amp; distribution</label>', 1)
i = t.index('<section class="stabs__panel" data-code="RSS-02-T9"')
t = t[:i] + panel + t[i:]
j = t.index('<section class="card" data-code="RSS-02-75">')
t = t[:j] + card_start + t[j:]
PAGE.write_text(t, encoding="utf-8", newline="")

css = ROOT / "setup/rss-02-hotel-details/rss-02-hotel-details.css"
c = css.read_text(encoding="utf-8")
c += """

/* ── 2026-11-04: start page, rate grid, channel manager ── */
.rss02-lead { margin: -4px 0 14px; max-width: 78ch; }
.rss02-sub { margin: 18px 0 8px; font-family: var(--font-display); font-size: 16px; font-weight: 500; }
.rss02-chips { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin-bottom: 14px; }
.rss02-chips__l { margin: 0 4px 0 10px; color: var(--ink-3); font-size: 12px; font-weight: 600; }
.rss02-chips__l:first-child { margin-left: 0; }
.rss02-gridscroll { max-height: 440px; }
.rss02-status { display: flex; align-items: center; gap: 10px; min-height: 40px; }
.rss02-sws { display: flex; flex-wrap: wrap; gap: 10px 24px; margin: 14px 0; }
.rg-in { width: 104px; text-align: right; }
.rss02-opts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
.rss02-opt {
  position: relative;
  display: flex;
  align-items: flex-start;
  gap: 12px;
  padding: 12px 14px;
  border-radius: var(--r-lg);
  background: var(--surface);
  box-shadow: inset 0 0 0 1px var(--line);
  cursor: pointer;
}
.rss02-opt input { margin-top: 3px; accent-color: var(--br-600); }
.rss02-opt__b { display: grid; gap: 2px; }
.rss02-opt__b span { color: var(--ink-3); font-size: 12.5px; line-height: 1.45; }
.rss02-opt:has(input:checked) { background: color-mix(in srgb, var(--br-500) 10%, var(--surface)); box-shadow: inset 0 0 0 2px var(--br-600); }
@media (max-width: 760px) { .rss02-opts { grid-template-columns: 1fr; } .rg-in { width: 100%; } }
"""
css.write_text(c, encoding="utf-8", newline="")
print("RSS-02 patched")

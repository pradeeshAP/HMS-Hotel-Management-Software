# handover_hero_relay.py – 2026-11-16 G: premium Shift Handover hero for RS-28, FD-39, RT-12, HK-24, MT-15.
# Adds icons to the four hero figures and a "shift relay" track (outgoing shift -> handover -> incoming shift)
# under the hero text. Shift times are read from the page's own crew table. Safe to run twice.
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
PAGES = ["reservation/rs-28-shift-handover", "front-desk/fd-39-shift-handover", "restaurant-pos/rt-12-shift-handover",
         "housekeeping/hk-24-shift-handover", "engineering-and-maintenance/mt-15-shift-handover"]
NOW = 9 * 60 + 42  # business time 09:42 used across the demo


def ic(name, size=18):
    return (f'<svg class="icon" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<use href="/assets/icons/sprite.svg#{name}"/></svg>')


def mins(t):
    h, m = t.split(":")
    return int(h) * 60 + int(m)


KPI_ICONS = {"open notes": ("clipboard-list", ""), "waiting for an acknowledgement": ("timer", "is-warn"),
             "escalated": ("bell-ring", "is-bad"), "resolved today": ("check-circle", "is-good")}

for p in PAGES:
    f = ROOT / p / "index.html"
    s = f.read_text(encoding="utf-8")
    if "hnd-relay" in s:
        print(p, "already done"); continue
    # crew times
    morning = re.search(r'data-label="Shift" data-w2>Morning (\d\d:\d\d) – (\d\d:\d\d)', s)
    evening = re.search(r'data-label="Shift" data-w2>Evening (\d\d:\d\d) – (\d\d:\d\d)', s)
    m0, m1 = morning.group(1), morning.group(2)
    e0, e1 = evening.group(1), evening.group(2)
    crew_next = len(re.findall(r'data-label="Shift" data-w2>Evening', s))
    pct = round((NOW - mins(m0)) * 100 / (mins(m1) - mins(m0)))
    left = mins(m1) - NOW
    left_txt = f"{left // 60} h {left % 60:02d} min"

    # figures with icons
    def kpi(m):
        b, label = m.group(2), m.group(3)
        name, cls = KPI_ICONS[label]
        cls = cls or ""
        return f'<li{" class=" + chr(34) + cls + chr(34) if cls else ""}><span class="hnd-kpis__i">{ic(name)}</span><b>{b}</b><span>{label}</span></li>'
    s, n = re.subn(r'<li( class="is-(?:warn|bad)")?><b>(\d+)</b>(open notes|waiting for an acknowledgement|escalated|resolved today)</li>', kpi, s)
    assert n == 4, (p, n)

    relay = (
        f'<div class="hnd-relay" role="img" aria-label="Morning shift {m0} to {m1}, handover at {m1} in {left_txt}, then the evening shift {e0} to {e1}">'
        f'<div class="hnd-relay__leg is-now"><span class="hnd-relay__ic">{ic("sun")}</span><span><b>Morning shift</b><small>{m0} – {m1} · on duty</small></span></div>'
        f'<div class="hnd-relay__track" style="--p:{pct}%"><span class="hnd-relay__fill"><i>09:42</i></span>'
        f'<span class="hnd-relay__baton">{ic("arrow-left-right", 16)}</span>'
        f'<span class="hnd-relay__at">Handover {m1} · in {left_txt}</span></div>'
        f'<div class="hnd-relay__leg is-next"><span class="hnd-relay__ic">{ic("moon")}</span><span><b>Evening shift</b><small>{e0} – {e1} · {crew_next} taking over</small></span></div>'
        f'</div>')
    s, n = re.subn(r'(<p class="hnd-hero__lead">.*?</p>)(</div>)', lambda m: m.group(1) + relay + m.group(2), s, count=1, flags=re.S)
    assert n == 1, p
    f.write_text(s, encoding="utf-8", newline="")
    print(p, "ok", pct, left_txt)

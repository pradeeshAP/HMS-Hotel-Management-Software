"""Click round 2026-11-05, part 1: RSS-02 register buttons that did nothing now open a form.
Idempotent; each pop-up carries data-flow="add-form". The date field is a copy of the page's own calendar."""
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[3]
CHEV = '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
CLOSE = '<svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg>'


def dpk_block(t):
    """The first calendar on the page, as one balanced <div class="dpk">…</div>."""
    i = t.index('<div class="dpk">')
    depth, pos = 0, i
    for m in re.finditer(r"<div\b|</div>", t[i:]):
        depth += 1 if m.group(0) != "</div>" else -1
        if depth == 0:
            pos = i + m.end()
            break
    return t[i:pos]


def field(mid, n, f, t):
    fid = f"{mid}-f{n}"
    req = ' <span class="field__req">*</span>' if f.get("req") else ""
    label = f'<label class="field__label" for="{fid}">{f["label"]}{req}</label>'
    hint = f'<span class="field__hint">{f["hint"]}</span>' if f.get("hint") else ""
    kind = f.get("type", "text")
    if kind == "select":
        opts = "".join(f"<option>{o}</option>" for o in f["options"])
        c = f'<div class="field__wrap"><select class="field__input field__input--select" id="{fid}"><option value="" selected>Select…</option>{opts}</select>{CHEV}</div>'
    elif kind == "date" and '<div class="dpk">' not in t:
        c = f'<input class="field__input" id="{fid}" type="date">'
    elif kind == "date":
        b = dpk_block(t)
        old = re.search(r'id="([^"]+)"', b).group(1)
        # every id and radio name inside the copy must be new, or it would drive the original calendar
        names = set(re.findall(r'\b(?:id|name)="([^"]+)"', b))
        for x in sorted(names, key=len, reverse=True):
            b = re.sub(rf'(\b(?:id|name|for|popovertarget)=")({re.escape(x)})(")', lambda m: f"{m.group(1)}{fid}-{m.group(2)}{m.group(3)}", b)
        b = b.replace(f'id="{fid}-{old}"', f'id="{fid}"')
        c = b
    elif kind == "textarea":
        c = f'<textarea class="field__input" id="{fid}" rows="3"></textarea>'
    else:
        c = f'<input class="field__input" id="{fid}" type="{kind}" placeholder="{f.get("ph", "")}">'
    return f'<div class="field">{label}{c}{hint}</div>'


def modal(mid, title, desc, save, fields, t):
    body = "".join(field(mid, i, f, t) for i, f in enumerate(fields, 1))
    return (
        f'<div class="modal" id="{mid}" data-flow="add-form" role="dialog" aria-modal="true" aria-labelledby="{mid}-t">'
        '<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a>'
        '<div class="modal__box"><div class="modal__head"><div>'
        f'<h2 class="modal__title" id="{mid}-t">{title}</h2><p class="modal__desc">{desc}</p></div>'
        f'<a class="modal__close" href="#" aria-label="Close">{CLOSE}</a></div>'
        f'<div class="modal__body"><div class="s-grid2">{body}</div></div>'
        f'<div class="modal__foot"><a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#flow-done">{save}</a></div>'
        "</div></div>"
    )


# the role list of RSS-24
ROLES = ["General Manager", "Admin", "Front Office Manager", "Reservation Manager", "Reservation Agent", "Revenue Manager", "Sales Manager", "Accounts"]
OWNERS = ROLES
RSS02 = {
    "Add facility": ("rss02-add-facility", "Add facility", "A new line in the Facilities register.", "Save facility", [
        dict(label="Name", req=1, ph="For example Rooftop Pool"),
        dict(label="Category", req=1, type="select", options=["Food and drink", "Wellness", "Meeting space", "Recreation", "Guest service"]),
        dict(label="Location", ph="For example Ground floor, lobby wing"),
        dict(label="Hours", ph="For example 07:00 to 22:00, or Oct to Mar"),
        dict(label="Owner", type="select", options=OWNERS),
    ]),
    "Add contact": ("rss02-add-contact", "Add contact", "A new line in the Contact directory.", "Save contact", [
        dict(label="Role", req=1, type="select", options=ROLES),
        dict(label="Name", req=1, ph="Full name"),
        dict(label="Email", type="email", ph="name@avivkochi.example"),
        dict(label="Phone", type="tel", ph="+91 484 000 0000"),
        dict(label="Coverage", type="select", options=["Daily", "Weekdays", "Weekends", "On call"]),
        dict(label="Escalation", type="select", options=["Level 1", "Level 2", "Level 3"]),
    ]),
    "Add registration": ("rss02-add-registration", "Add registration", "A new line in the Registration register.", "Save registration", [
        dict(label="Type", req=1, type="select", options=["GST certificate", "Fire safety", "FSSAI licence", "Trade licence", "Pollution control", "Liquor licence", "Tourism classification"]),
        dict(label="Reference", req=1, ph="Certificate or licence number"),
        dict(label="Authority", ph="Issuing department"),
        dict(label="Expiry", type="date"),
        dict(label="Owner", type="select", options=OWNERS),
        dict(label="Status", type="select", options=["Valid", "To add", "Expiring", "Expired"]),
    ]),
    "Add system": ("rss02-add-system", "Add system", "A new line in the Systems register.", "Save system", [
        dict(label="System", req=1, ph="For example Door lock system"),
        dict(label="Provider", ph="Vendor name"),
        dict(label="External ID", ph="The system's own reference for this hotel"),
        dict(label="Owner", type="select", options=OWNERS),
        dict(label="State", type="select", options=["Simulated", "Connected", "Not connected"]),
        dict(label="Evidence", ph="Test reference or document name"),
    ]),
}


def main():
    p = ROOT / "setup/rss-02-hotel-details/index.html"
    t = p.read_text(encoding="utf-8")
    add = ""
    for label, (mid, title, desc, save, fields) in RSS02.items():
        if f'id="{mid}"' in t:
            continue
        rx = re.compile(r'<button class="btn" type="button">(\s*<svg\b(?:(?!</button>).)*?</svg>' + re.escape(label) + r")</button>", re.S)
        t, n = rx.subn(lambda m: f'<a class="btn" href="#{mid}">{m.group(1)}</a>', t)
        assert n == 1 or f'href="#{mid}"' in t, label
        add += modal(mid, title, desc, save, fields, t)
    if add:
        k = t.index('<div class="modal modal--sm" id="flow-done"')
        t = t[:k] + add + t[k:]
        p.write_text(t, encoding="utf-8", newline="")
    print("RSS-02 done", bool(add))


if __name__ == "__main__":
    main()

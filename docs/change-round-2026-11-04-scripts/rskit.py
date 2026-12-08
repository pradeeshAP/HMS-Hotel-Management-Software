"""Small page kit for the 2026-11-04 reservation round (kept in scratchpad, not part of the app).

make_page() clones the shell (sidebar, top bar, help box) of the Service View page (RS-24)
and swaps title, code, stylesheet and <main>. Content helpers return plain HTML strings.
"""
import html
import re
from pathlib import Path

ROOT = Path(r"D:\PMS (OR) HMS\live screens")
TEMPLATE = ROOT / "reservation/rs-24-service-view/index.html"

esc = html.escape


def ic(name, s=16):
    return (f'<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<use href="/assets/icons/sprite.svg#{name}"/></svg>')


def pill(kind, icon, label):
    return f'<span class="pill pill--{kind}">{ic(icon, 13)}{esc(label)}</span>'


def rupees(n):
    """Indian digit grouping, whole rupees or with paise."""
    neg = n < 0
    n = abs(n)
    whole = int(n)
    frac = round((n - whole) * 100)
    s = str(whole)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    out = "₹" + s + (f".{frac:02d}" if frac else "")
    return "-" + out if neg else out


def crumbs(trail, current):
    items = ['<li><a href="/common/cm-06-home-launcher/">Home</a></li>']
    for href, label in trail:
        items.append(f'<li>{ic("chevron-right", 14)}<a href="{href}">{label}</a></li>')
    items.append(f'<li>{ic("chevron-right", 14)}<span aria-current="page">{current}</span></li>')
    return ('<nav class="breadcrumb" aria-label="Breadcrumb"><ol>' + "".join(items) + '</ol></nav>')


def hfilter(fid, fields, close_label="Close"):
    """fields: list of (icon, label, kind, name, value/options). kind: select | text | date."""
    out = []
    for icon, label, kind, name, val in fields:
        if kind == "select":
            opts = "".join(f'<option{" selected" if i == 0 else ""}>{esc(o)}</option>' for i, o in enumerate(val))
            ctl = f'<select class="hf-f__c" name="{name}">{opts}</select>' + \
                  f'<svg class="icon hf-f__chev" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
        elif kind == "date":
            ctl = f'<input class="hf-f__c" type="date" name="{name}" value="{val}">'
        else:
            ctl = f'<input class="hf-f__c" type="text" name="{name}" placeholder="{esc(val)}">'
        out.append(f'<label class="hf-f"><span class="hf-f__l">{ic(icon, 12)}{esc(label)}</span>{ctl}</label>')
    return (
        f'<div class="hctl">'
        f'<label class="hfilter__btn" for="{fid}" title="Show or hide the filters">{ic("filter")}<span>Filter</span>'
        f'<i class="hfilter__dot" aria-hidden="true"></i>{ic("chevron-down")}</label>'
        f'<input class="hfilter__tg" type="checkbox" id="{fid}" aria-label="Show filters">'
        f'<div class="hfilter" role="search" aria-label="Filters"><span class="hfilter__hic" title="Filters">{ic("filter")}</span>'
        f'<div class="hfilter__grid">{"".join(out)}</div>'
        f'<div class="hfilter__acts"><button class="hfilter__clear" type="reset" title="Clear all filters">{ic("refresh", 14)}<span>Clear</span></button>'
        f'<label class="hfilter__done" for="{fid}">{ic("check", 14)}{close_label}</label></div>'
        f'</div></div>'
    )


def search_box(sid, placeholder):
    return (f'<div class="hsearch"><input class="hsearch__input" id="{sid}" type="search" name="q" placeholder="{esc(placeholder)}" '
            f'aria-label="{esc(placeholder)}" autocomplete="off"><label class="hsearch__ic" for="{sid}" title="Search">{ic("search", 17)}'
            f'<span class="sr-only">Search</span></label></div>')


def header(code, title, filters_html, actions_html, trail, search_html=""):
    return (
        '<header class="page-header"><div class="page-header__top">' + crumbs(trail, title) + '</div>'
        '<div class="page-header__row"><div class="page-header__text">'
        f'<h1 class="page-header__title">{title}</h1></div>'
        f'<span class="code-chip" title="Screen code">{code}</span>'
        f'<div class="page-header__filters">{search_html}{filters_html}</div>'
        f'<div class="page-header__actions">{actions_html}</div></div></header>'
    )


def btn(label, href="#", icon=None, primary=False, extra=""):
    cls = "btn btn--primary" if primary else "btn"
    i = ic(icon, 16) if icon else ""
    return f'<a class="{cls}{" ph-ic" if icon and not primary else ""}" href="{href}"{extra}>{i}{label}</a>'


def tiles(items):
    out = []
    for icon, label, value in items:
        out.append(f'<div class="st-tile"><span class="st-tile__ic">{ic(icon)}</span>'
                   f'<span class="st-tile__l">{label}</span><span class="st-tile__v"><b class="st-tile__n">{value}</b></span></div>')
    return f'<section class="st-tiles" data-n="{len(items)}" aria-label="Summary">{"".join(out)}</section>'


def table(headers, rows, caption, cls="dt__table", wrap_cls="s-scroll", numeric=(), first_title=True, hug=False):
    """headers: list of labels; rows: list of lists of cell HTML (already escaped where needed).
    numeric: header indexes right-aligned."""
    th = "".join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body = []
    for r in rows:
        tds = []
        for i, c in enumerate(r):
            extra = ""
            if i == 0 and first_title:
                extra = " data-t"
            c_cls = "dt__td" + (" dt__td--right" if i in numeric else "")
            tds.append(f'<td class="{c_cls}" data-label="{esc(headers[i])}" data-w2{extra}>{c}</td>')
        body.append("<tr>" + "".join(tds) + "</tr>")
    hugc = " dt--hug" if hug else ""
    return (f'<div class="{wrap_cls}"><table class="{cls}{hugc}"><caption class="sr-only">{esc(caption)}</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>')


def modal(mid, title, desc, body, foot, size="lg"):
    return (f'<div class="modal modal--{size}" id="{mid}" data-code="{mid}" role="dialog" aria-modal="true" aria-labelledby="{mid}-t">'
            f'<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a>'
            f'<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="{mid}-t">{title}</h2>'
            f'<p class="modal__desc">{desc}</p></div><a class="modal__close" href="#" aria-label="Close">{ic("x", 18)}</a></div>'
            f'<div class="modal__body">{body}</div><div class="modal__foot">{foot}</div></div></div>')


def helpbox(code, what, opened_from, leads_to, note):
    return ('<details class="helpbox"><summary>' + ic("help", 18) + f' Help for this screen <span class="code-chip">{code}</span></summary>'
            '<dl class="helpbox__body">'
            f'<dt>What it is for</dt><dd>{what}</dd><dt>Opened from</dt><dd>{opened_from}</dd>'
            f'<dt>Leads to</dt><dd>{leads_to}</dd><dt>Note</dt><dd>{note}</dd></dl></details>')


def make_page(code, title, slug, folder, nav_code, main_inner, css_text):
    """Write reservation/<folder>/index.html + <folder>.css from the RS-24 shell."""
    src = TEMPLATE.read_text(encoding="utf-8")
    css_name = f"{folder}.css"
    src = src.replace("<title>Service View · Aviv PMS</title>", f"<title>{title} · Aviv PMS</title>")
    src = src.replace('href="rs-24-service-view.css"', f'href="{css_name}"')
    src = src.replace('data-screen="RS-24" data-code="RS-24"', f'data-screen="{code}" data-code="{code}"')
    # move the active marker in the sidebar
    src = re.sub(r'(<a class="nav__item) is-active("[^>]*data-nav="RS-24")[^>]*aria-current="page"', r'\1\2', src)
    src = re.sub(r'(<a class="nav__item)("[^>]*data-nav="%s"[^>]*?)(>)' % re.escape(nav_code),
                 r'\1 is-active\2 aria-current="page"\3', src, count=1)
    start = src.index('<main class="app__content"')
    end = src.index("</main>") + len("</main>")
    main = f'<main class="app__content" id="main" data-code="{code}" tabindex="-1">\n{main_inner}\n        </main>'
    src = src[:start] + main + src[end:]
    outdir = ROOT / "reservation" / folder
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "index.html").write_text(src, encoding="utf-8", newline="")
    (outdir / css_name).write_text(css_text, encoding="utf-8", newline="")
    return outdir

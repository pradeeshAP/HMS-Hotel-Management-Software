#!/usr/bin/env python3
"""Add the CSS-only pager (rows per page 10 / 15 / 20 / 25 / 30 + page buttons) to the listing tables of the given pages.

    python tools/add-table-pager.py <page.html> [<page.html> ...]
    python tools/add-table-pager.py --refresh <page.html>     # rebuild the pagers after rows were added or removed

A table is a <div class="pgw"><div class="s-scroll"><table class="srt …">…</table></div></div>; the pager <nav class="pg"> is
written after the s-scroll div. The styles are in css/aviv/aviv.css (.pg*); a list with 10 rows or fewer gets a switched-off pager.
"""
import math, re, sys, pathlib

ICON = '<svg class="icon" width="{n}" height="{n}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{i}"/></svg>'
SIZES = (10, 15, 20, 25, 30)
PGW = re.compile(r'(<div class="pgw">\s*<div class="s-scroll[^"]*"[^>]*>\s*<table\b.*?</table>\s*</div>)(\s*<nav class="pg\b.*?</nav>)?(\s*</div>)', re.S)


def pager(total, uid):
    off = total <= 10
    cl, cr = ICON.format(n=16, i="chevron-left"), ICON.format(n=16, i="chevron-right")
    sets = ""
    for s in SIZES:
        pages = max(1, math.ceil(total / s))
        pid = lambda p: f"pg{uid}r{s}p{p}"
        radios = "".join(
            f'<input class="pg-in" type="radio" name="pg{uid}r{s}" id="{pid(p)}"{" checked" if p == 1 else ""}>'
            f'<label class="pg-n" for="{pid(p)}" aria-label="Page {p}">{p}</label>' for p in range(1, pages + 1))
        info = "".join(f'<span>Showing <b>{(p-1)*s+1}–{min(p*s, total)}</b> of {total}</span>' for p in range(1, pages + 1))
        prev = "".join(f'<span class="pg-arr is-off">{cl}</span>' if p == 1 else f'<label class="pg-arr" for="{pid(p-1)}" title="Previous page">{cl}</label>' for p in range(1, pages + 1))
        nxt = "".join(f'<span class="pg-arr is-off">{cr}</span>' if p == pages else f'<label class="pg-arr" for="{pid(p+1)}" title="Next page">{cr}</label>' for p in range(1, pages + 1))
        sets += f'<div class="pg-set pg-set--{s}">{radios}<span class="pg-info">{info}</span><span class="pg-prev">{prev}</span><span class="pg-next">{nxt}</span></div>'
    opts = "".join(f'<option value="{s}"{" selected" if s == 10 else ""}>{s}</option>' for s in SIZES)
    title = ' title="All rows fit on one page – paging switches on when the list has more than 10 rows"' if off else ""
    return (f'<nav class="pg{" pg--off" if off else ""}" aria-label="Table pages"{title}>'
            f'<label class="pg-rpp"><span>Rows per page</span><select class="pg-rpp__c"{" disabled" if off else ""}>{opts}</select>{ICON.format(n=14, i="chevron-down")}</label>'
            f'{sets}</nav>')


def process(path, refresh):
    raw = pathlib.Path(path).read_bytes()
    html = raw.decode("utf-8")
    n = [0]

    def sub(m):
        body, old, end = m.group(1), m.group(2), m.group(3)
        if old and not refresh:
            return m.group(0)
        tb = re.search(r"<tbody\b.*?</tbody>", body, re.S)
        rows = len(re.findall(r"<tr\b", tb.group(0))) if tb else 0
        if rows == 0:
            return m.group(0)
        n[0] += 1
        return body + pager(rows, n[0]) + end

    out = PGW.sub(sub, html)
    if out != html:
        pathlib.Path(path).write_bytes(out.encode("utf-8"))
    print(f"{path}: {n[0]} table(s) paged")


if __name__ == "__main__":
    args = sys.argv[1:]
    refresh = "--refresh" in args
    for a in [x for x in args if x != "--refresh"]:
        process(a, refresh)

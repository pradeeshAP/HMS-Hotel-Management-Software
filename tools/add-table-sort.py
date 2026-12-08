"""Make listing tables sortable without script (see "Sortable tables (.srt)" at the end of css/aviv/aviv.css).

For every <table> with one header row and at least three body rows it
  * adds class "srt" and the column template (--srt-cols) to the table,
  * wraps each header text in two labels + two hidden radios (A→Z, Z→A),
  * gives every body row its rank in each sortable column (--k0, --k1 …).
Columns without a header text (tick boxes, row buttons) are not sortable; a table marked data-nosort
(e.g. a date grid) is left alone.

Safe to run again: tables that already carry "srt" are left alone, unless --refresh is given
(then their sort markup is removed first and rebuilt – use it after editing the rows of a table).

    python tools/add-table-sort.py                 # every page
    python tools/add-table-sort.py front-desk/fd-02-arrivals/index.html --refresh
"""
import html
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = ("dev-tools", "docs", "PMS_Claude_Code_Build_Prompts", "tools", "assets", "css", "js")
# printed documents (bills, invoices, slips, templates) are not lists
SKIP_PAGE = re.compile(r"[\\/](?:fd|fds|hk|hks|las|la|rs|rss)-o\d\d-")
MONTHS = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
TITLES = re.compile(r"^(mr|mrs|ms|dr|prof|mx|miss|master)\.?\s+", re.I)

TABLE = re.compile(r"<table\b[^>]*>.*?</table>", re.S)
TAG = re.compile(r"<[^>]+>")


def text_of(fragment):
    t = re.sub(r"<(svg|select|template|style)\b.*?</\1>", " ", fragment, flags=re.S)
    t = re.sub(r'<span class="sr-only">.*?</span>', " ", t, flags=re.S)
    t = TAG.sub(" ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def parse_value(t):
    """(kind, value) for one cell text."""
    if not t or t in ("–", "-", "—"):
        return ("empty", None)
    m = re.search(r"₹\s?(-?[\d,]+(?:\.\d+)?)", t)
    if m and t.index("₹") < 4:
        neg = t.lstrip().startswith(("−", "-")) and t.index("₹") <= 2
        v = float(m.group(1).replace(",", ""))
        return ("num", -v if neg else v)
    m = re.match(r"^(?:[A-Z][a-z]{2},?\s+)?(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?(?:\s+(\d{4}))?", t)
    if m and m.group(2).lower() in MONTHS:
        y = int(m.group(3) or 2026)
        try:
            d = date(y, MONTHS[m.group(2).lower()], int(m.group(1)))
        except ValueError:
            d = None
        if d:
            rest = t[m.end():]
            tm = re.match(r"\s*[·,]?\s*(\d{1,2}):(\d{2})", rest)
            mins = int(tm.group(1)) * 60 + int(tm.group(2)) if tm else 0
            return ("num", d.toordinal() * 1440 + mins)
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        return ("num", date(int(m.group(1)), int(m.group(2)), int(m.group(3))).toordinal() * 1440)
    m = re.match(r"^(\d{1,2}):(\d{2})\b", t)
    if m:
        return ("num", int(m.group(1)) * 60 + int(m.group(2)))
    m = re.match(r"^[−-]?\s?[\d,]*\d(?:\.\d+)?", t)
    if m:
        raw = m.group(0).replace("−", "-").replace(" ", "").replace(",", "")
        try:
            return ("num", float(raw))
        except ValueError:
            pass
    return ("text", TITLES.sub("", t).lower())


def ranks(values):
    kinds = [k for k, _ in values if k != "empty"]
    if not kinds:
        return None
    main = "num" if kinds.count("num") >= len(kinds) / 2 else "text"

    def key(kv):
        k, v = kv
        if k == "empty":
            return (2, "")
        if main == "num":
            return (0, v) if k == "num" else (1, str(v))
        return (0, str(v))

    order = sorted(set(key(v) for v in values))
    pos = {k: i + 1 for i, k in enumerate(order)}
    return [pos[key(v)] for v in values]


def cells(row):
    return re.findall(r"<t([dh])\b([^>]*)>(.*?)</t\1>", row, re.S)


def unsort(table):
    """Remove earlier sort markup so the table can be rebuilt."""
    table = re.sub(r'<input class="srt-i[^>]*>', "", table)
    table = re.sub(r'<label class="srt-l srt-l--d"[^>]*>.*?</label>', "", table, flags=re.S)
    table = re.sub(r'<label class="srt-l srt-l--a"[^>]*>(.*?)</label>', r"\1", table, flags=re.S)
    table = re.sub(r'\s?--k\d+:\d+;?', "", table)
    table = re.sub(r' style="\s*"', "", table)
    table = re.sub(r'(<table\b[^>]*?) style="--srt-cols:[^"]*"', r"\1", table)
    table = re.sub(r'(<table\b[^>]*class="[^"]*?)\s?\bsrt\b', r"\1", table, count=1)
    return table


def add_style(open_tag, decl):
    if " style=" in open_tag:
        return re.sub(r' style="([^"]*)"', lambda m: ' style="' + (m.group(1).rstrip("; ") + "; " if m.group(1).strip() else "") + decl + '"', open_tag, count=1)
    return open_tag[:-1] + f' style="{decl}">'


def sortable(table, uid):
    head = re.search(r"<thead\b[^>]*>(.*?)</thead>", table, re.S)
    body = re.search(r"<tbody\b[^>]*>(.*?)</tbody>", table, re.S)
    if not head or not body or "<table" in table[6:]:
        return None
    head_rows = re.findall(r"<tr\b.*?</tr>", head.group(1), re.S)
    if len(head_rows) != 1 or re.search(r"(rowspan|colspan)=", head.group(1)):
        return None
    rows = list(re.finditer(r"(<tr\b[^>]*>)(.*?)</tr>", body.group(1), re.S))
    if len(rows) < 3 or re.search(r"(rowspan|colspan)=", body.group(1)):
        return None
    ths = list(re.finditer(r"(<th\b[^>]*>)(.*?)</th>", head_rows[0], re.S))
    n = len(ths)
    if n < 2 or n > 32:
        return None
    grid = [cells(r.group(2)) for r in rows]
    if any(len(g) != n for g in grid):
        return None

    cols, keys = [], {}
    for i, th in enumerate(ths):
        label = text_of(th.group(2))
        empty = not label
        cols.append("max-content" if empty else "auto")
        if empty:
            continue
        r = ranks([parse_value(text_of(g[i][2])) for g in grid])
        if r and len(set(r)) > 1:
            keys[i] = r
    if not keys:
        return None

    # header: two radios + two labels per sortable column
    new_head_row = head_rows[0]
    for i, th in reversed(list(enumerate(ths))):
        if i not in keys:
            continue
        inner = th.group(2).strip()
        name = text_of(inner)
        a, d = f"{uid}-{i}a", f"{uid}-{i}d"
        cell = (f'{th.group(1)}<input class="srt-i srt-a{i}" type="radio" name="{uid}" id="{a}" aria-label="Sort by {html.escape(name)}, lowest or A first">'
                f'<input class="srt-i srt-d{i}" type="radio" name="{uid}" id="{d}" aria-label="Sort by {html.escape(name)}, highest or Z first">'
                f'<label class="srt-l srt-l--a" for="{a}">{inner}</label>'
                f'<label class="srt-l srt-l--d" for="{d}" aria-hidden="true">{inner}</label></th>')
        new_head_row = new_head_row[:th.start()] + cell + new_head_row[th.end():]
    new_head = head.group(0).replace(head_rows[0], new_head_row, 1)

    # body: rank custom properties on every row
    parts, last = [], 0
    b = body.group(1)
    for ri, r in enumerate(rows):
        decl = ";".join(f"--k{i}:{keys[i][ri]}" for i in sorted(keys))
        parts.append(b[last:r.start()])
        parts.append(add_style(r.group(1), decl) + r.group(2) + "</tr>")
        last = r.end()
    parts.append(b[last:])
    new_body = body.group(0).replace(b, "".join(parts), 1)

    out = table[:head.start()] + new_head + table[head.end():body.start()] + new_body + table[body.end():]
    open_tag = re.match(r"<table\b[^>]*>", out).group(0)
    tag = open_tag
    if 'class="' in tag:
        tag = tag.replace('class="', 'class="srt ', 1)
    else:
        tag = tag[:-1] + ' class="srt">'
    tag = add_style(tag, "--srt-cols:" + " ".join(cols))
    return tag + out[len(open_tag):]


def process(path, refresh=False):
    s = path.read_text(encoding="utf-8")
    count = [0]
    stem = re.sub(r"[^a-z0-9]", "", path.parent.name.split("-")[0] + path.parent.name.split("-")[1] if "-" in path.parent.name else path.parent.name)
    used = set(re.findall(r'name="(st\w+?)"', s))

    def fix(m):
        t = m.group(0)
        if re.match(r"<table\b[^>]*\bdata-nosort\b", t):
            return t
        is_srt = re.match(r'<table\b[^>]*class="[^"]*\bsrt\b', t)
        if is_srt and not refresh:
            return t
        if is_srt:
            t = unsort(t)
        uid = f"st{stem}{count[0]}"
        while uid in used:
            count[0] += 1
            uid = f"st{stem}{count[0]}"
        new = sortable(t, uid)
        if new is None:
            return t
        used.add(uid)
        count[0] += 1
        return new

    out = TABLE.sub(fix, s)
    if out != s:
        path.write_text(out, encoding="utf-8", newline="\n")
    return count[0]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    refresh = "--refresh" in sys.argv
    files = [ROOT / a for a in args] if args else sorted(ROOT.glob("**/*.html"))
    total = 0
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        if rel.split("/")[0] in SKIP_DIRS or SKIP_PAGE.search("/" + rel):
            continue
        n = process(f, refresh)
        if n:
            print(f"{rel}: {n} table(s)")
            total += n
    print(f"sortable tables made: {total}")


if __name__ == "__main__":
    main()

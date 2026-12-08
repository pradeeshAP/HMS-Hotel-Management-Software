"""Prepare every table for the phone card view (see "Phone: tables become cards" in css/aviv/responsive.css).

On a phone (≤ 760 px) a table is shown as a list of cards – one card per row, every value with its
column name above it – so nothing scrolls sideways. This script only adds attributes; the laptop view
does not change (all the card rules sit inside the phone media query):

  * data-mc on the table            – the table takes part in the card view
                                      (data-mc="grid" for matrices of many short columns, e.g. day grids)
  * data-label="…" on each cell     – the column name, shown above the value
  * data-t on the title cell        – the first cell with text: the card's heading
  * data-s on the first status cell – a cell holding a status pill, shown beside the heading
  * data-a on action cells          – cells with buttons, shown as the card's footer
  * data-sel on tick-box-only cells – the row's selection tick box, shown in the card corner
  * data-w on long values            – the value takes the whole card width (e-mail, long names)
  * data-w2 on medium values        – two places in a matrix card (four-per-row grid)
  * data-e on empty cells            – left out of the card (a row with only a heading is a group heading)
  * data-m on less important cells  – hidden until "More details" is ticked (tables with many columns)
  * an <input class="mc-more">      – the "More details" switch, first child of the title cell
                                      (display: none outside the phone view)

Tables without a one-row <thead>, nested tables and tables marked data-nocards are left alone.
Run it after tools/add-table-sort.py (that script rewrites the header cells).

    python tools/add-mobile-cards.py                      # every page
    python tools/add-mobile-cards.py front-desk/fd-02-arrivals/index.html --refresh
"""
import html
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = ("docs", "PMS_Claude_Code_Build_Prompts", "tools", "dev-tools", "assets", "css", "js")

# columns that stay visible on a collapsed card (besides the heading, status and actions)
KEY_COLUMN = re.compile(r"status|state|balance|amount|total|net\b|due|room|arrival|departure|date|guest|name|qty|quantity|value|result|type|time|when", re.I)
VISIBLE_FIELDS = 5          # at most this many other fields before "More details"
MORE_SWITCH = '<input class="mc-more" type="checkbox" aria-label="Show all details">'

TABLE = re.compile(r"<table\b(?P<attrs>[^>]*)>(?P<body>(?:(?!<table\b).)*?)</table>", re.S)
ROW = re.compile(r"<tr\b[^>]*>(?P<cells>.*?)</tr>", re.S)
CELL = re.compile(r"<(?P<tag>td|th)\b(?P<attrs>[^>]*)>(?P<inner>.*?)</(?P=tag)>", re.S)
TAGS = re.compile(r"<[^>]+>")


def text_of(fragment):
    """Visible text of an HTML fragment (sort labels and screen-reader text count once)."""
    first_label = re.search(r'<label class="srt-l srt-l--a"[^>]*>(.*?)</label>', fragment, re.S)
    if first_label:
        fragment = first_label.group(1)
    return " ".join(html.unescape(TAGS.sub(" ", fragment)).split())


def colspan(attrs):
    m = re.search(r"""colspan=["']?(\d+)""", attrs)
    return int(m.group(1)) if m else 1


def strip_cards(table_html):
    """Remove what an earlier run added (for --refresh)."""
    table_html = table_html.replace(MORE_SWITCH, "")
    table_html = re.sub(r' data-(?:label="[^"]*"|t|s|a|sel|m|e|w|w2)(?=[\s>])', "", table_html)
    return re.sub(r' data-mc(?:="grid")?(?=[\s>])', "", table_html)


def header_labels(body):
    """Column names from a one-row <thead>, expanded over colspans; None when there is no such header."""
    head = re.search(r"<thead\b[^>]*>(.*?)</thead>", body, re.S)
    if not head or len(re.findall(r"<tr\b", head.group(1))) != 1:
        return None
    labels = []
    for c in CELL.finditer(head.group(1)):
        labels += [text_of(c.group("inner"))] * colspan(c.group("attrs"))
    return labels


def choose_hidden(labels, action):
    """Indexes of the columns that wait behind "More details" (only for tables with many columns)."""
    named = [i for i, l in enumerate(labels) if l]
    if len(named) <= VISIBLE_FIELDS + 2:
        return set()
    keep = set(named[:2]) | action
    for i in named[2:]:
        if len(keep - action) >= VISIBLE_FIELDS + 2:
            break
        if KEY_COLUMN.search(labels[i]):
            keep.add(i)
    for i in named:                       # top up with the next columns in order
        if len(keep - action) >= VISIBLE_FIELDS + 2:
            break
        keep.add(i)
    return set(named) - keep


def mark_row(cells_html, labels, hidden):
    """Add the card attributes to the cells of one row and return the new row html."""
    out, pos, col, first_text, status_done = [], 0, 0, None, False
    cells = list(CELL.finditer(cells_html))
    for c in cells:
        out.append(cells_html[pos:c.start()])
        tag, attrs, inner = c.group("tag"), c.group("attrs"), c.group("inner")
        span = colspan(attrs)
        txt = text_of(inner)
        extra = ""
        if span == 1 and col < len(labels):
            label = labels[col]
            only_tick = not txt and re.search(r'<input\b[^>]*type="checkbox"', inner)
            has_button = re.search(r'class="[^"]*\bbtn\b|<button\b', inner)
            # text of the cell apart from its buttons (a cell of buttons only is an action cell)
            other_text = text_of(re.sub(r'<(a|button)\b[^>]*class="[^"]*\bbtn\b[^>]*>.*?</\1>|<button\b.*?</button>', "", inner, flags=re.S))
            # a cell with nothing in it, or only a dash, is left out of the card
            empty = (not txt or txt in {"-", "–", "—", "‒"}) and not re.search(r"<(input|select|textarea|img|svg|i)\b|\bpill\b", inner)
            if empty:
                extra += " data-e"
            elif only_tick:
                extra += " data-sel"
            elif has_button and (not label or re.search(r"action|open", label, re.I) or not other_text):
                extra += " data-a"
            else:
                if label:
                    extra += f' data-label="{html.escape(label, quote=True)}"'
                # long values (e-mail addresses, long names) take the whole width of the card
                # (what the cell shows – the options of a list are not counted)
                shown = text_of(re.sub(r"<(?:select|datalist|textarea)[ >].*?</(?:select|datalist|textarea)>|<label[^>]*sr-only[^>]*>.*?</label>|<span[^>]*sr-only[^>]*>.*?</span>", "", inner, flags=re.S))
                # a list whose chosen entry is long (a tax class, a vendor) needs the whole width as well
                sel_opt = re.search(r"<option[^>]*selected[^>]*>(.*?)</option>", inner, re.S) or re.search(r"<select[^>]*>\s*<option[^>]*>(.*?)</option>", inner, re.S)
                chosen = text_of(sel_opt.group(1)) if sel_opt else ""
                if len(chosen) >= 16:
                    extra += " data-w"
                elif len(shown) >= 70 or "@" in shown or re.search(r"\S{20,}", shown):
                    extra += " data-w"
                # in a four-per-row matrix, a long column name or value takes two places
                elif len(label or "") >= 7 or len(shown) >= 8:
                    extra += " data-w2"
                if first_text is None and txt:
                    first_text = len(out)
                    extra += " data-t"
                elif not status_done and re.search(r'class="[^"]*\bpill\b', inner) and len(txt) <= 40:
                    extra += " data-s"
                    status_done = True
                elif col in hidden:
                    extra += " data-m"
        out.append(f"<{tag}{attrs}{extra}>{inner}</{tag}>")
        pos = c.end()
        col += span
    out.append(cells_html[pos:])
    if first_text is not None and hidden and out[first_text].startswith("<td"):
        open_end = out[first_text].index(">") + 1
        out[first_text] = out[first_text][:open_end] + MORE_SWITCH + out[first_text][open_end:]
    return "".join(out)


def convert(table_match):
    attrs, body = table_match.group("attrs"), table_match.group("body")
    if "data-nocards" in attrs:
        return table_match.group(0)
    labels = header_labels(body)
    if not labels or len(labels) < 2:
        return table_match.group(0)
    # action columns: an empty or "Action(s)" header over cells with buttons
    rows_html = re.search(r"<tbody\b[^>]*>.*?</tbody>", body, re.S)
    button_cols = set()
    for r in list(ROW.finditer(rows_html.group(0) if rows_html else ""))[:5]:
        col = 0
        for c in CELL.finditer(r.group("cells")):
            if re.search(r'class="[^"]*\bbtn\b|<button\b', c.group("inner")):
                button_cols.add(col)
            col += colspan(c.group("attrs"))
    action = {i for i in button_cols if i < len(labels) and (not labels[i] or re.search(r"action|open", labels[i], re.I))}
    hidden = choose_hidden(labels, action)
    short = sum(1 for l in labels if 0 < len(l) <= 6)
    kind = ' data-mc="grid"' if len(labels) >= 9 and short >= 0.6 * len(labels) else " data-mc"

    def fix_section(sec):
        return re.sub(r"(<tr\b[^>]*>)(.*?)(</tr>)", lambda r: r.group(1) + mark_row(r.group(2), labels, hidden) + r.group(3), sec.group(0), flags=re.S)

    body = re.sub(r"<(tbody|tfoot)\b[^>]*>.*?</\1>", fix_section, body, flags=re.S)
    return f"<table{attrs}{kind}>{body}</table>"


def each_table(s, fn):
    """Apply fn to every table, innermost first. A converted inner table is parked behind a placeholder
    so that the table around it (an item list inside a row, for example) can be converted as well."""
    parked = []

    def park(m):
        parked.append(fn(m))
        return f"\x00{len(parked) - 1}\x00"

    while True:
        s, k = TABLE.subn(park, s)
        if not k:
            break
    while "\x00" in s:
        s = re.sub(r"\x00(\d+)\x00", lambda m: parked[int(m.group(1))], s)
    return s


def process(path, refresh=False):
    s = path.read_text(encoding="utf-8")
    if "<table" not in s:
        return 0
    original = s
    if refresh:
        s = each_table(s, lambda m: strip_cards(m.group(0)))
    n = 0

    def one(m):
        nonlocal n
        if re.search(r"\sdata-mc(?:[\s=]|$)", m.group("attrs")):
            return m.group(0)
        new = convert(m)
        if new != m.group(0):
            n += 1
        return new

    s = each_table(s, one)
    if s != original:
        for attempt in range(5):          # Windows may hold a file for a moment (search indexer, antivirus)
            try:
                path.write_text(s, encoding="utf-8", newline="\n")
                break
            except OSError:
                if attempt == 4:
                    raise
                time.sleep(0.5)
    return n


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    refresh = "--refresh" in sys.argv
    pages = [ROOT / a for a in args] if args else [p for p in ROOT.rglob("*.html") if p.relative_to(ROOT).parts[0] not in SKIP_DIRS]
    total = files = 0
    for p in pages:
        k = process(p, refresh)
        total += k
        files += bool(k)
    print(f"tables prepared for phone cards: {total} on {files} pages")


if __name__ == "__main__":
    main()

"""RPM-02 Review Inbox (round 2026-11-16 G): 12 columns -> 8 so the table fits the page without a sideways scroll.
Website + rating become one "Review" cell, the topics sit under the review text, the reply status under the status
and the assignee under the time left. Sort keys (--kN on each row) are kept; merged columns sort by their main key.
Run once; it skips a page that already has the compact layout. Afterwards:
    python tools/add-mobile-cards.py <page> --refresh
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PAGES = sorted((ROOT / "reputation-manager/rpm-02-review-inbox").glob("*.html"))


def relabel(th, text):
    return re.sub(r'(<label class="srt-l[^"]*" for="[^"]*"(?: aria-hidden="true")?>)[^<]*(</label>)', lambda m: m.group(1) + text + m.group(2), th)


def split_cells(row):
    head = re.match(r'(<tr[^>]*>)', row).group(1)
    body = row[len(head):-len('</tr>')]
    cells = re.findall(r'<td([^>]*)>(.*?)</td>(?=<td|$)', body, re.S)
    return head, cells


def do(path):
    s = path.read_text(encoding="utf-8")
    if "rpm-inbox--c" in s:
        print("skip", path.name)
        return
    m = re.search(r'<table class="([^"]*rpm-inbox[^"]*)"[^>]*>.*?</table>', s, re.S)
    table = m.group(0)
    ths = re.findall(r'<th scope="col">.*?</th>', re.search(r'<thead>.*?</thead>', table, re.S).group(0), re.S)
    assert len(ths) == 12, (path, len(ths))
    new_ths = [ths[0], relabel(ths[2], "Review"), ths[3], relabel(ths[4], "Review date"),
               relabel(ths[5], "Review text · topics"), ths[7], relabel(ths[9], "Time left · owner"), ths[11]]
    thead = '<thead><tr>' + ''.join(new_ths) + '</tr></thead>'

    def row(mr):
        head, cells = split_cells(mr.group(0))
        assert len(cells) == 12, (path, len(cells))
        c = [x[1] for x in cells]
        attr = lambda i: re.sub(r'\sdata-(?:label|t|s|a|sel|w|w2|e|m)(?:="[^"]*")?', '', cells[i][0])
        rs = '' if re.fullmatch(r'\s*(<span class="fd-muted">)?—(</span>)?\s*', c[8]) else f'<span class="rpm-rs">{c[8]}</span>'
        owner = re.sub(r'<[^>]+>', '', c[10]).strip()
        owner = '' if owner in ('—', '') else f'<span class="fd-sub">{c[10]}</span>'
        out = [
            (attr(0), c[0]),
            (attr(1), f'<span class="rpm-rv">{c[1]}<span class="rpm-rv__r">{c[2]}</span></span>'),
            (attr(3), c[3]),
            (attr(4), c[4]),
            (attr(5), f'{c[5]}<span class="rpm-topics">{c[6]}</span>'),
            (attr(7), f'{c[7]}{rs}'),
            (attr(9), f'{c[9]}{owner}'),
            (attr(11), c[11]),
        ]
        return head + ''.join(f'<td{a}>{v}</td>' for a, v in out) + '</tr>'

    tbody = re.sub(r'<tr style="--k1.*?</tr>', row, re.search(r'<tbody>.*?</tbody>', table, re.S).group(0), flags=re.S)
    new = re.sub(r'<thead>.*?</thead>', lambda _: thead, table, count=1, flags=re.S)
    new = re.sub(r'<tbody>.*?</tbody>', lambda _: tbody, new, count=1, flags=re.S)
    new = new.replace(m.group(1), m.group(1) + ' rpm-inbox--c', 1)
    path.write_text(s.replace(table, new), encoding="utf-8", newline="")
    print("done", path.name)


for p in (PAGES if len(sys.argv) < 2 else [Path(a) for a in sys.argv[1:]]):
    do(p)

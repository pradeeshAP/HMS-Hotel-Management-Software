"""Round 2026-11-16 G: RPM-03 Review details without empty space.
The four tabs (Review / Guest & Stay / History / Notes) left a short column beside the tall reply panel, so the
page had a large blank area. They become cards that are all visible at once:
    Review (text, liked / disliked, topics)            | Reply panel (sticky)
    Guest & stay            | Internal notes           |
    Activity (history)                                 |
Also: a sentence the review marks as bad is no longer listed under "Liked" (and the other way round).
Run once on reputation-manager/rpm-03-review-details/rv-*.html (skips pages already converted).
"""
import glob
import re

ICON = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{}"/></svg>'


def head(title, icon, extra=""):
    return f'<div class="rpm-blk__h"><h2 class="rpm-blk__t">{ICON.format(icon)}{title}</h2>{extra}</div>'


def fix_liked(pane):
    orig = re.search(r'<p class="rpm-orig">(.*?)</p>', pane, re.S)
    if not orig:
        return pane
    bad = {re.sub(r"\W+", " ", t).strip().lower() for t in re.findall(r'<mark class="rpm-bad">(.*?)</mark>', orig.group(1))}
    good = {re.sub(r"\W+", " ", t).strip().lower() for t in re.findall(r'<mark class="rpm-good">(.*?)</mark>', orig.group(1))}
    none = '<span class="fd-muted">Nothing mentioned</span>'

    def liked(m):
        k = re.sub(r"\W+", " ", m.group(2)).strip().lower()
        return m.group(1) + (none if k in bad else m.group(0)[len(m.group(1)):])

    def disliked(m):
        k = re.sub(r"\W+", " ", m.group(2)).strip().lower()
        return m.group(1) + (none if k in good else m.group(0)[len(m.group(1)):])

    pane = re.sub(r'(<b>Liked:</b> )<mark class="rpm-good">(.*?)</mark>', liked, pane)
    pane = re.sub(r'(<b>Disliked:</b> )<mark class="rpm-bad">(.*?)</mark>', disliked, pane)
    return pane


def convert(path):
    s = open(path, encoding="utf-8", newline="").read()
    if "rpm-blk" in s:
        return False
    a = s.index('<div class="rpm-rtabs"')
    b = s.index('<aside class="card rpm-rp"')
    block = s[a:b]
    starts = [block.index(f'<div class="rpm-pane rpm-pane--{i}"') for i in (1, 2, 3, 4)]
    panes = []
    for k, st in enumerate(starts):
        en = starts[k + 1] if k < 3 else len(block)
        chunk = block[st:en]
        inner = chunk[chunk.index(">") + 1:]
        if k < 3:
            assert inner.endswith("</div>"), (path, k)
            inner = inner[:-6]
        else:  # pane 4 is followed by the closes of .rpm-rtabs and .rpm-det__l
            assert inner.endswith("</div></div></div>"), path
            inner = inner[:-18]
        panes.append(inner)
    p1, p2, p3, p4 = panes
    sw = re.search(r'<label class="sw rpm-trans">.*?</label>', p1, re.S).group(0)
    p1 = p1.replace(sw, "")
    p1 = re.sub(r'<h3 class="rps-h3">Matched booking</h3><p class="rpm-q">.*?</p>', "", p1, flags=re.S)
    p1 = fix_liked(p1)
    p1 = p1.replace('<h3 class="rps-h3">Topics</h3>', '<h3 class="rpm-blk__s">Topics</h3>')
    p2 = p2.replace('<div class="card rpm-sub-card">', '<div class="rpm-gs">')
    left = (
        f'<section class="card rpm-blk rpm-blk--rv" data-code="RPM-03-1">{head("Review", "message-square", sw)}{p1}</section>'
        f'<div class="rpm-blk2"><section class="card rpm-blk rpm-blk--gs" data-code="RPM-03-2">{head("Guest &amp; stay", "user")}<div class="rpm-gsw">{p2}</div></section>'
        f'<section class="card rpm-blk rpm-blk--nt" data-code="RPM-03-5">{head("Internal notes", "pen-line")}{p4}</section></div>'
        f'<section class="card rpm-blk rpm-blk--hi" data-code="RPM-03-4">{head("Activity", "history")}{p3}</section>'
        "</div>"
    )
    s = s[:a] + left + s[b:]
    open(path, "w", encoding="utf-8", newline="").write(s)
    return True


n = sum(convert(p) for p in sorted(glob.glob("reputation-manager/rpm-03-review-details/rv-*.html")))
print("converted", n)

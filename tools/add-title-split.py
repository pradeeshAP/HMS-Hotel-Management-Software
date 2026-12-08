"""tools/add-title-split.py [--check]

Splits a long page title at its first " – " (or " · ") into a short main part and a detail part, so the phone
view can show the short title big and the detail under it in small quiet text (the words are all kept):

    Statement of Account – Kerala Tourism Development Corp.
 -> Statement of Account<span class="pt-more"><span class="pt-sep"> – </span>Kerala Tourism Development Corp.</span>

On the laptop the two spans have no style, so the title looks exactly as before. The phone rules (.pt-more, .pt-sep)
are in css/aviv/responsive.css. Safe to run again: titles that already have .pt-more are skipped.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"docs", "tools", "dev-tools", "assets", "css", "js", "PMS_Claude_Code_Build_Prompts", ".git", ".claude", ".vscode"}
H1 = re.compile(r'(<h1 class="page-header__title"[^>]*>)([^<]*)(</h1>)')
SEPS = (" – ", " · ")
MIN_LEN = 24
MIN_MAIN = 4


CODE_TAIL = re.compile(r"^(.{4,}?) ((?:[A-Z]{1,5}-)?[A-Za-z0-9]*\d[A-Za-z0-9-]*)$")


def split_title(text):
    # "Purchase Requisition PR-2026-00404" -> name + code (a last word with digits)
    m = CODE_TAIL.match(text.strip())
    if m and len(text.strip()) >= MIN_LEN and " – " not in text and " · " not in text and "-" in m.group(2):
        return f'{m.group(1)}<span class="pt-more"><span class="pt-sep"> </span>{m.group(2)}</span>'
    best = None
    for sep in SEPS:
        i = text.find(sep)
        if i >= MIN_MAIN and (best is None or i < best[0]):
            best = (i, sep)
    if not best or len(text.strip()) < MIN_LEN:
        return None
    i, sep = best
    main, detail = text[:i], text[i + len(sep):]
    if not detail.strip():
        return None
    return f'{main}<span class="pt-more"><span class="pt-sep">{sep}</span>{detail}</span>'


def main():
    check = "--check" in sys.argv
    n = files = 0
    for p in ROOT.rglob("*.html"):
        if p.relative_to(ROOT).parts[0] in SKIP:
            continue
        s = p.read_text(encoding="utf-8")
        if 'class="page-header__title"' not in s:
            continue

        def sub(m):
            nonlocal n
            new = split_title(m.group(2))
            if new is None:
                return m.group(0)
            n += 1
            return m.group(1) + new + m.group(3)

        t = H1.sub(sub, s, count=1)
        if t != s:
            files += 1
            if not check:
                p.write_text(t, encoding="utf-8", newline="\n")
    print(("would split" if check else "split"), n, "titles on", files, "pages")


if __name__ == "__main__":
    main()

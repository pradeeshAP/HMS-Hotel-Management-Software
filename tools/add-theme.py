"""Add the theme layer (Theme Studio + horizontal menu) to every page (idempotent).

Adds to each page:
  before the first stylesheet:   <script src="/js/theme/theme-boot.js"></script>              (applies the saved theme before the page paints)
  after the responsive sheet:    <link rel="stylesheet" href="/css/aviv/theme.css">
                                 <script src="/js/theme/theme-studio.js" defer></script>     (Theme Studio, handle, horizontal menu)
Run it again after adding new pages.

usage: python tools/add-theme.py [--check]
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {"docs", "PMS_Claude_Code_Build_Prompts", "tools", ".git", ".claude", "node_modules"}
RESP = re.compile(r'([ \t]*)<link rel="stylesheet" href="/css/aviv/responsive.css">(\r?\n)')
FIRST = re.compile(r'([ 	]*)<link rel="stylesheet" href="')
MARK = "/css/aviv/theme.css"


def pages():
    for p in ROOT.rglob("*.html"):
        if SKIP.intersection(p.relative_to(ROOT).parts):
            continue
        yield p


def main():
    check = "--check" in sys.argv
    added = already = skipped = 0
    for p in pages():
        with open(p, encoding="utf-8", newline="") as fh:
            text = fh.read()
        if MARK in text:
            already += 1
            continue
        m = RESP.search(text)
        if not m:
            skipped += 1
            print("no responsive.css link:", p.relative_to(ROOT))
            continue
        ind, nl = m.group(1), m.group(2)
        block = (
            ind + '<link rel="stylesheet" href="/css/aviv/theme.css">' + nl
            + ind + '<script src="/js/theme/theme-studio.js" defer></script>' + nl
        )
        text = text[: m.end()] + block + text[m.end():]
        first = FIRST.search(text)  # the boot script goes in front of every stylesheet, so it never waits for them
        if first:
            text = text[: first.start()] + first.group(1) + '<script src="/js/theme/theme-boot.js"></script>' + nl + text[first.start():]
        added += 1
        if not check:
            with open(p, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
    print(f"added {added}, already {already}, skipped {skipped}" + (" (check only)" if check else ""))
    if check and added:
        sys.exit(1)


main()

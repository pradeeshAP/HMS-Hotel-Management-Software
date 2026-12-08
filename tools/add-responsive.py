"""Add the phone / tablet layer to every static page (idempotent).

Adds to each page that has the static shell (aside.sidebar + header.topbar):
  - <link rel="stylesheet" href="/css/aviv/responsive.css"> after the last screen stylesheet
  - the menu switch: a checkbox (#nav-toggle) as the first child of .app,
    a menu button in the top bar, a close button in the sidebar brand and a backdrop after the sidebar.
All of it is hidden above 1024px, so the laptop view does not change.

usage: python tools/add-responsive.py [--check]
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {"docs", "PMS_Claude_Code_Build_Prompts", "tools", ".git", ".claude"}
LINK = '<link rel="stylesheet" href="/css/aviv/responsive.css">'
ICON = '<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{n}"/></svg>'
TOGGLE = '<input class="navtoggle" type="checkbox" id="nav-toggle" aria-label="Menu">'
MENU = '<label class="topbar__menu" for="nav-toggle" title="Menu" aria-hidden="true">' + ICON.format(s=22, n="menu") + "</label>"
CLOSE = '<label class="sidebar__close" for="nav-toggle" title="Close the menu" aria-hidden="true">' + ICON.format(s=20, n="x") + "</label>"
SCRIM = '<label class="nav-scrim" for="nav-toggle" aria-hidden="true"></label>'


def pages():
    for p in ROOT.rglob("*.html"):
        if SKIP.intersection(p.relative_to(ROOT).parts):
            continue
        yield p


def patch(text):
    """Return (new text, list of missing parts)."""
    missing = []
    if LINK not in text:
        links = list(re.finditer(r'[ \t]*<link rel="stylesheet" href="[^"]+"(?! media="print")>\n', text))
        if links:
            last = links[-1]
            indent = re.match(r"[ \t]*", last.group(0)).group(0)
            text = text[: last.end()] + indent + LINK + "\n" + text[last.end():]
        else:
            missing.append("stylesheet")
    if 'class="sidebar"' not in text or 'class="topbar"' not in text:
        return text, missing + ["static shell"]
    if TOGGLE not in text:
        m = re.search(r'([ \t]*)<div class="app">\n', text)
        if m:
            text = text[: m.end()] + m.group(1) + "  " + TOGGLE + "\n" + text[m.end():]
        else:
            missing.append("app")
    if 'class="topbar__menu"' not in text:
        m = re.search(r'([ \t]*)<header class="topbar">\n', text)
        if m:
            text = text[: m.end()] + m.group(1) + "  " + MENU + "\n" + text[m.end():]
        else:
            missing.append("topbar")
    if 'class="sidebar__close"' not in text:
        m = re.search(r'<div class="sidebar__brand">.*?</a>\n', text, re.S)
        if m:
            indent = re.search(r"\n([ \t]*)</a>\n$", m.group(0)).group(1)
            text = text[: m.end()] + indent + CLOSE + "\n" + text[m.end():]
        else:
            missing.append("brand")
    if 'class="nav-scrim"' not in text:
        m = re.search(r"([ \t]*)</aside>\n", text)
        if m:
            text = text[: m.end()] + m.group(1) + SCRIM + "\n" + text[m.end():]
        else:
            missing.append("aside")
    return text, missing


def main():
    check = "--check" in sys.argv
    changed = 0
    problems = []
    for p in sorted(pages()):
        old = p.read_text(encoding="utf-8")
        new, missing = patch(old)
        if missing:
            problems.append(f"{p.relative_to(ROOT)}: {', '.join(missing)}")
        if new != old:
            changed += 1
            if not check:
                p.write_text(new, encoding="utf-8", newline="\n")
    print(("would change" if check else "changed"), changed, "pages")
    for line in problems:
        print("  no", line)


if __name__ == "__main__":
    main()

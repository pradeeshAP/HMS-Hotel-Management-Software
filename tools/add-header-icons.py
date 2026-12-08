"""tools/add-header-icons.py [--check]

Marks the page-header buttons that become icon-only on a phone (their icon says what they do):
  class "ph-ic"    on a secondary button (not .btn--primary) whose icon is download, upload, printer, refresh,
                   pencil / pen-line, eye, history or trash;
  class "ph-icons" on the .page-header__actions box when every button in it is such an icon button
                   (the phone view then puts the icons on the line of the search / filter icons).
The words stay in the markup (screen readers read them); on the laptop the classes have no style.
Rules: css/aviv/responsive.css ("Phone round 2026-11-04"). Safe to run again.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"docs", "tools", "dev-tools", "assets", "css", "js", "PMS_Claude_Code_Build_Prompts", ".git", ".claude", ".vscode"}
ICONS = {"download", "upload", "printer", "refresh", "pencil", "pen-line", "eye", "history", "trash"}
BOX = re.compile(r'<div class="page-header__actions([^"]*)">(.*?)</div>', re.S)
BTN = re.compile(r'<(a|button)\b([^>]*)>(.*?)</\1>', re.S)


def mark(box_match):
    cls, inner = box_match.group(1), box_match.group(2)
    if re.search(r"<(div|details|summary|form|label)\b", inner):
        return box_match.group(0)
    btns = list(BTN.finditer(inner))
    if not btns:
        return box_match.group(0)
    all_icon = True
    out, pos = [], 0
    for m in btns:
        tag, attrs, body = m.group(1), m.group(2), m.group(3)
        cm = re.search(r'class="([^"]*)"', attrs)
        classes = cm.group(1).split() if cm else []
        icon = re.search(r"sprite\.svg#([\w-]+)", body)
        ok = bool(icon) and icon.group(1) in ICONS and "btn--primary" not in classes and "btn" in classes
        if ok and "ph-ic" not in classes:
            attrs = attrs.replace(cm.group(0), 'class="' + " ".join(classes + ["ph-ic"]) + '"')
        if not ok:
            all_icon = False
        out.append(inner[pos:m.start()] + f"<{tag}{attrs}>{body}</{tag}>")
        pos = m.end()
    out.append(inner[pos:])
    new_inner = "".join(out)
    if all_icon and "ph-icons" not in cls:
        cls += " ph-icons"
    return f'<div class="page-header__actions{cls}">{new_inner}</div>'


def main():
    check = "--check" in sys.argv
    pages = marked = 0
    for p in ROOT.rglob("*.html"):
        if p.relative_to(ROOT).parts[0] in SKIP:
            continue
        s = p.read_text(encoding="utf-8")
        if "page-header__actions" not in s:
            continue
        t = BOX.sub(mark, s, count=1)
        if t != s:
            pages += 1
            marked += t.count("ph-ic") - s.count("ph-ic")
            if not check:
                p.write_text(t, encoding="utf-8", newline="\n")
    print(("would mark" if check else "marked"), marked, "icon buttons on", pages, "pages")


if __name__ == "__main__":
    main()

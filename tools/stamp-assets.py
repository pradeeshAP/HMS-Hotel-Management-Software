"""Stamp the shared stylesheets and theme scripts with a content version, for fast loading.

usage:  python tools/stamp-assets.py            (stamp every page; run before every upload)
        python tools/stamp-assets.py --check    (only report pages that are not up to date; exit 1 if any)

What it does
  * every  href="/css/aviv/<name>.css"  and  src="/js/theme/<name>.js"  in every page gets
    ?v=<first 10 characters of the file's SHA-1>, e.g. /css/aviv/aviv.css?v=3f2a9c01be
  * the scripts that theme-studio.js loads itself (select-search, doc-export, status-format) get the same stamp
    inside theme-studio.js
  * theme-studio.js is loaded with "async" (not "defer"), so the menu is built as soon as the sidebar has arrived

Why
  web.config (Azure) and .htaccess (Hostinger) let browsers keep /css/ and /js/theme/ for a year, so a page
  no longer re-asks the server for ~15 files on every click. A changed file gets a new ?v= stamp, so the
  browser fetches the new file at once - but only if this tool has been run after the change.
  Screen stylesheets inside the screen folders are not stamped; they are re-checked on every load as before.

Only files whose text changes are written. Safe to run any number of times.
"""
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "MY WORK", "docs", "node_modules", "tools", "__pycache__", "PMS_Claude_Code_Build_Prompts"}
REF = re.compile(r'((?:href|src)=")(/(?:css/aviv/[A-Za-z0-9_.-]+\.css|js/theme/[A-Za-z0-9_.-]+\.js))(?:\?v=[0-9a-f]*)?(")')
STUDIO_TAG = re.compile(r'(<script src="/js/theme/theme-studio\.js(?:\?v=[0-9a-f]*)?")\s+defer(\s*>)')
CHILD = re.compile(r'(s\.src = ")(/js/theme/[A-Za-z0-9_.-]+\.js)(?:\?v=[0-9a-f]*)?(")')

_hash = {}


def stamp(url):
    if url not in _hash:
        p = os.path.join(ROOT, url.lstrip("/").replace("/", os.sep))
        try:
            with open(p, "rb") as f:
                _hash[url] = hashlib.sha1(f.read()).hexdigest()[:10]
        except OSError:
            _hash[url] = None  # missing file: leave the reference as it is
    return _hash[url]


def fix_studio(check):
    """stamp the child scripts inside theme-studio.js first - its own hash depends on them"""
    p = os.path.join(ROOT, "js", "theme", "theme-studio.js")
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    new = CHILD.sub(lambda m: m.group(1) + m.group(2) + ("?v=" + stamp(m.group(2)) if stamp(m.group(2)) else "") + m.group(3), s)
    if new != s:
        if check:
            return 1
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(new)
    return 0


def main():
    check = "--check" in sys.argv
    stale = fix_studio(check)
    if stale:
        print("js/theme/theme-studio.js: child scripts not stamped")
    pages = changed = 0
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if not name.endswith(".html"):
                continue
            p = os.path.join(dirpath, name)
            with open(p, encoding="utf-8", errors="surrogateescape", newline="") as f:
                s = f.read()
            if "/css/aviv/" not in s and "/js/theme/" not in s:
                continue
            pages += 1

            def rep(m):
                h = stamp(m.group(2))
                return m.group(1) + m.group(2) + ("?v=" + h if h else "") + m.group(3)

            new = REF.sub(rep, s)
            new = STUDIO_TAG.sub(r"\1 async\2", new)
            if new != s:
                changed += 1
                if check:
                    print("not up to date:", os.path.relpath(p, ROOT))
                    continue
                with open(p, "w", encoding="utf-8", errors="surrogateescape", newline="") as f:
                    f.write(new)
    verb = "need stamping" if check else "updated"
    print(f"{pages} pages checked, {changed} {verb}")
    if check and (changed or stale):
        sys.exit(1)


if __name__ == "__main__":
    main()

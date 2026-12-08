"""List pages whose breadcrumb skips the list / parent screen they belong to.
A non-index page in a screen folder whose current crumb differs from the
folder's index current crumb is a detail page: its trail must link the
folder's index. Prints: folder | page | index label | page label | trail."""
import os, re, sys, collections

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
NAV = re.compile(r'<nav class="breadcrumb"[^>]*>(.*?)</nav>', re.S)
LINK = re.compile(r'<a href="([^"]*)">([^<]*)</a>')
CUR = re.compile(r'<span aria-current="page">([^<]*)</span>')
SKIP = {"docs", "dev-tools", "MY WORK", "node_modules", ".git", "tools", "assets", "css", "js", "sample-designs"}

def crumbs(path):
    try:
        t = open(path, encoding="utf-8").read()
    except Exception:
        return None
    m = NAV.search(t)
    if not m:
        return None
    nav = m.group(1)
    c = CUR.search(nav)
    return LINK.findall(nav), (c.group(1).strip() if c else "")

out = collections.defaultdict(list)
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [d for d in dns if d not in SKIP]
    if "index.html" not in fns:
        continue
    idx = crumbs(os.path.join(dp, "index.html"))
    if not idx:
        continue
    url = "/" + os.path.relpath(dp, ROOT).replace("\\", "/") + "/"
    for f in fns:
        if not f.endswith(".html") or f == "index.html":
            continue
        c = crumbs(os.path.join(dp, f))
        if not c:
            continue
        links, cur = c
        if cur == idx[1]:
            continue  # a tab of the same screen
        if any(h.split("#")[0].split("?")[0] in (url, url + "index.html") for h, _ in links):
            continue
        out[url].append((f, idx[1], cur, " > ".join(n for _, n in links)))

for url in sorted(out):
    rows = out[url]
    f, il, cur, trail = rows[0]
    print(f"{url}\t{len(rows)} pages\tindex='{il}'\te.g. {f}: '{cur}'\ttrail: {trail}")

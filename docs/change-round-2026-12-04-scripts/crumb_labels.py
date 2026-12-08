"""For every breadcrumb link, compare its label with the current crumb of the page it opens.
Prints unique (label -> target label) pairs with counts and an example page."""
import os, re, collections, html
NAV = re.compile(r'<nav class="breadcrumb"[^>]*>(.*?)</nav>', re.S)
LINK = re.compile(r'<a href="([^"]*)">([^<]*)</a>')
CUR = re.compile(r'<span aria-current="page">([^<]*)</span>')
SKIP = {"docs", "dev-tools", "MY WORK", "node_modules", ".git", "tools", "assets", "css", "js"}
cache = {}
def cur_of(url):
    p = url.split("#")[0].split("?")[0]
    if not p.startswith("/"): return None
    f = "." + p + ("index.html" if p.endswith("/") else "")
    if f in cache: return cache[f]
    v = None
    if os.path.isfile(f):
        m = NAV.search(open(f, encoding="utf-8").read())
        if m:
            c = CUR.search(m.group(1)); v = c.group(1).strip() if c else None
    cache[f] = v; return v
pairs = collections.defaultdict(list)
for dp, dns, fns in os.walk("."):
    dns[:] = [d for d in dns if d not in SKIP]
    for f in fns:
        if not f.endswith(".html"): continue
        p = os.path.join(dp, f)
        m = NAV.search(open(p, encoding="utf-8").read())
        if not m: continue
        for h, n in LINK.findall(m.group(1))[1:]:
            tl = cur_of(h)
            if tl and html.unescape(tl) != html.unescape(n.strip()):
                pairs[(n.strip(), tl, h)].append(p)
for (n, tl, h), ps in sorted(pairs.items(), key=lambda x: -len(x[1])):
    print(f"{len(ps):4}  '{n}' -> {h} titled '{tl}'   e.g. {ps[0]}")

#!/usr/bin/env python3
"""KT document, step 1: turns docs/flow-audit/rules-rss.txt into a list of screenshot jobs.

For every Reservation Setup field: one job for the setup screen itself (where you type it) and one job
for every screen that shows it (only links that tools/flow-verify.py finds on the page).
Writes _build/jobs.json.   Run: python docs/kt-reservation-setup/_build/jobs.py
"""
import json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[3]
FA = ROOT / "docs" / "flow-audit"
OUT = pathlib.Path(__file__).resolve().parent

P = json.load(open(FA / "pages.json", encoding="utf8"))


def hay(p, sc):
    o = " | ".join(x for f in p["fields"] for x in f["options"])
    f = " | ".join(f["label"] for f in p["fields"])
    if sc == "f":
        return f
    if sc == "c":
        return " | ".join(h for t in p["tables"] for h in t["headers"])
    if sc == "o":
        return o
    return p["text"] + " | " + o + " | " + f + " | " + " | ".join(str(x["value"]) for x in p["fields"] if x["value"])


def nice_title(p):
    t = p["title"].split(" · ")[0].strip()
    return t


screens = {}
for p in P:
    s = screens.setdefault(p["screen"], {"code": p["code"], "pages": [], "title": ""})
    s["pages"].append(p)
    if p["path"].endswith("/index.html") and not s["title"]:
        s["title"] = nice_title(p)
        s["code"] = p["code"]
for k, s in screens.items():
    if not s["title"]:
        s["title"] = nice_title(s["pages"][0])
    # index.html first, then the shorter paths
    s["pages"].sort(key=lambda p: (not p["path"].endswith("/index.html"), len(p["path"]), p["path"]))


def url_of(path):
    return "/" + (path[: -len("index.html")] if path.endswith("/index.html") else path)


jobs, fields = [], []
n = 0
for raw in (FA / "rules-rss.txt").read_text(encoding="utf-8").splitlines():
    if not raw.strip() or raw.startswith("#"):
        continue
    code, field, targets, scope, rx = [x.strip() for x in raw.split(" | ", 4)]
    r = re.compile(rx, re.I)
    n += 1
    fid = f"{code.lower()}-{n:03d}"
    src_key = next(k for k in screens if k.startswith(code.lower() + "-"))
    src = screens[src_key]
    fields.append({"id": fid, "code": code, "field": field, "rx": rx, "scope": scope,
                   "src_screen": src_key, "src_title": src["title"], "targets": []})
    jobs.append({"id": fid + "--src", "kind": "src", "label": field, "rx": rx,
                 "urls": [url_of(p["path"]) for p in src["pages"]][:6]})
    for t in [x.strip() for x in targets.split(",")]:
        keys = sorted(k for k in screens if k.startswith(t))
        hit = None
        for k in keys:
            pages = [p for p in screens[k]["pages"] if any(r.search(hay(p, sc)) for sc in scope)]
            if pages:
                hit = (k, pages)
                break
        if not hit:
            fields[-1]["targets"].append({"prefix": t, "found": False,
                                         "screen": keys[0] if keys else None,
                                         "code": screens[keys[0]]["code"] if keys else t.upper(),
                                         "title": screens[keys[0]]["title"] if keys else ""})
            continue
        k, pages = hit
        jid = f"{fid}--{k.split('-')[0]}-{k.split('-')[1]}"
        fields[-1]["targets"].append({"prefix": t, "found": True, "screen": k, "code": screens[k]["code"],
                                      "title": screens[k]["title"], "job": jid})
        jobs.append({"id": jid, "kind": "tgt", "label": field, "rx": rx, "scope": scope,
                     "urls": [url_of(p["path"]) for p in pages][:4]})

json.dump({"jobs": jobs, "fields": fields,
           "screens": {k: {"code": v["code"], "title": v["title"]} for k, v in screens.items()}},
          open(OUT / "jobs.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(fields), "fields,", len(jobs), "jobs,", sum(1 for f in fields for t in f["targets"] if not t["found"]), "links not on the screen yet")

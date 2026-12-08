#!/usr/bin/env python3
"""Dead-end audit, reverse direction: dropdown options on operating screens that no setup screen holds.
usage: python tools/flow-reverse.py   writes docs/flow-audit/reverse-after.txt (needs docs/flow-audit/pages.json)
"""
import collections, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
P = json.load(open(ROOT / "docs/flow-audit/pages.json", encoding="utf8"))
SETUP = {p["module"] for p in P if p["module"].endswith("-setup") or p["module"] in ("setup", "property-administration", "integrations", "user-and-access-management", "system-and-audit")}


def n(x):
    return re.sub(r"[^a-z0-9]+", " ", x.lower()).strip()


txt = " " + " | ".join(n(p["text"]) + " " + " ".join(n(o) for f in p["fields"] for o in f["options"]) + " " + " ".join(n(f["value"]) for f in p["fields"] if f["value"]) for p in P if p["module"] in SETUP) + " "
GEN = re.compile(r"^(all\b|any\b|select\b|choose\b|none\b|no\b|yes\b|other\b|today|tomorrow|yesterday|this |last |next |\d|custom|excel|csv|pdf|active|inactive|open|closed|pending|approved|rejected|male|female|show|hide|by |not |on\b|off\b|hol$|–|-|—|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|mon|tue|wed|thu|fri|sat|sun)", re.I)
SKIP = re.compile(r"^(room|guest|booking|employee|staff|month|year|period|from|to|rows|sort|date|time|format|columns|attendant|technician|vendor|account|item|recipient|target|payee|supervisor|assigned|who|by|status|show|view|nights?|agent|company)\b", re.I)
grp = collections.OrderedDict()
for p in P:
    if p["module"] in SETUP or p["module"] == "common":
        continue
    for f in p["fields"]:
        if f["type"] != "select" or len(f["options"]) < 2:
            continue
        lab = re.sub(r"\s+(All|ALL|Any)\b.*", "", f["label"])[:30]
        if SKIP.search(lab):
            continue
        miss = [o for o in f["options"] if o and not GEN.match(o) and not re.search(r"\d{3,}|FK|GRP-|₹", o) and (" " + n(re.split(r" [·–-] | \(", o)[0]) + " ") not in txt]
        if miss:
            g = grp.setdefault((p["screen"], re.sub(r" (of|for|–) .*", "", lab)), collections.OrderedDict())
            for o in miss:
                g[o[:40]] = 1
out = [f"{s[:32]} | {l} | {' / '.join(list(o)[:9])}" for (s, l), o in grp.items()]
(ROOT / "docs/flow-audit/reverse-after.txt").write_text("\n".join(out), encoding="utf-8")
print(len(out), "lists still have options with no setup source")

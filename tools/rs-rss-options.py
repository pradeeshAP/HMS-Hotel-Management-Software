#!/usr/bin/env python3
"""Reservation <-> Reservation Setup audit: every choice a Reservation screen (RS) offers in a dropdown must have a
place where it is entered. For each RS dropdown the script lists the options whose exact text is nowhere in
Reservation Setup (RSS), so nobody can enter, rename or switch them off there.

Filters, dates, counts and booking-specific choices (months, rooms, booking numbers, "All ...") are ignored.

usage: python tools/rs-rss-options.py [--all]       needs a fresh docs/flow-audit/pages.json (python tools/flow-extract.py)
Writes docs/flow-audit/rs-rss-options.md
"""
import collections, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "flow-audit"
P = json.load(open(OUT / "pages.json", encoding="utf8"))


def n(s):
    s = re.sub(r"&amp;", "&", s)
    return re.sub(r"[^a-z0-9+&%]+", " ", s.lower()).strip()


# ---- what Reservation Setup holds
corp = []
for p in P:
    if p["screen"].startswith("rss-"):
        corp.append(p["text"])
        for f in p["fields"]:
            corp.append(f["label"])
            corp.extend(f["options"])
            if f["value"]:
                corp.append(str(f["value"]))
        for t in p["tables"]:
            corp.extend(t["headers"])
            for r in t.get("cells", []):
                corp.extend(r)
setup = " | ".join(n(x) for x in corp)
# masters kept in other setup modules that Reservation reads: ID types (FDS-06), people (LG users, RSS-24), accounts (SL-01), staff
others = []
for p in P:
    if p["screen"].startswith(("fds-06", "fds-13")):
        others.append(p["text"])
    if p["screen"].startswith(("sl-01", "sl-02")):
        for t in p["tables"]:
            for r in t.get("cells", []):
                others.extend(r)
        for f in p["fields"]:
            others.extend(f["options"])
other_txt = " | ".join(n(x) for x in others)

SKIP_LABEL = re.compile(r"^(month|year|rows per page|room( number| no\.?)?|new departure|move to booking|payment|allocate to|booking|from|to|sort|columns?|format|group by|show|view|"
                        r"pick-up since|compare with|keep for|days to show|status|saved view|dates apply to|what to export|stage|follow-up|repeat|arrival|nights|"
                        r"date based on|balance|guarantee due|guarantee status|payment state|auto release|assigned to|assign to|sales owner|booked by|sales person|escalate to|notify by|"
                        r"priority|category|from shift|to shift|rooms and taxes paid by|extras|type|discount type|import mode|match existing|fill from|when a rate)", re.I)
SKIP_OPT = re.compile(r"^(select|all\b|any\b|alle|none$|no\b|yes\b|–|-|—|other$|not |no change|choose|\d+(\.\d+)?\s*(%|hours?|days?|nights?|min)|assign later|keep |apply )", re.I)
PEOPLE = re.compile(r"^(mr|ms|mrs|dr|prof|capt|miss|mx)\b")


def main():
    show_all = "--all" in sys.argv
    found = collections.OrderedDict()
    for p in P:
        if not p["screen"].startswith("rs-"):
            continue
        for f in p["fields"]:
            if f["type"] != "select" or not f["options"]:
                continue
            lab = f["label"].split("  ")[0].strip()
            if SKIP_LABEL.match(lab) and not show_all:
                continue
            miss = []
            for o in f["options"]:
                o = o.strip()
                if not o or (SKIP_OPT.match(o) and not show_all):
                    continue
                no = n(o)
                if not no or re.fullmatch(r"[\d ,.₹]+", no) or re.fullmatch(r"(fk|rc|rf|qt|grp)[ -]?\d.*", no) or PEOPLE.match(no):
                    continue
                if no in setup or no in other_txt:
                    continue
                miss.append(o)
            if miss:
                key = (p["screen"][:5], lab[:50], tuple(miss))
                found.setdefault(key, 0)
                found[key] += 1
    lines = ["# Reservation dropdown choices with no place in Reservation Setup\n"]
    for (scr, lab, miss), c in found.items():
        lines.append(f"- `{scr}` **{lab}** ({c}×): {' / '.join(m[:60] for m in miss)}")
    (OUT / "rs-rss-options.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"\n{len(found)} lists with choices that Reservation Setup does not hold")


if __name__ == "__main__":
    main()

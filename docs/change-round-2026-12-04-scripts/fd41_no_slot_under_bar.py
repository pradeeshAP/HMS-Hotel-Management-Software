"""FD-41 Room Calendar: remove the '+' book slots (a.rs17-new) that sit under a
booking / out-of-order bar of the same room row. The 2026-11-11 patch only
recognised bars with a single modifier class, so group bars got slots.
Usage: python fd41_no_slot_under_bar.py <page.html> [...]"""
import re, sys

BAR = re.compile(r'<(?:a|span) class="rs17-bar[^"]*"[^>]*?style="grid-column:(\d+) / span (\d+)"')
NEW = re.compile(r'<a class="rs17-new" style="grid-column:(\d+)"[^>]*>.*?</a>', re.S)
ROW = re.compile(r'<div class="rb-row[^"]*" id="r-\d+" role="row">')

for path in sys.argv[1:]:
    t = open(path, encoding="utf-8").read()
    starts = [m.start() for m in ROW.finditer(t)] + [len(t)]
    out, removed = [t[:starts[0]]], 0
    for a, b in zip(starts, starts[1:]):
        seg = t[a:b]
        cov = set()
        for m in BAR.finditer(seg):
            s, n = int(m.group(1)), int(m.group(2))
            cov.update(range(s, s + n))
        def drop(m):
            global removed
            if int(m.group(1)) in cov:
                removed += 1
                return ""
            return m.group(0)
        out.append(NEW.sub(drop, seg))
    open(path, "w", encoding="utf-8", newline="").write("".join(out))
    print(path, "slots removed:", removed)

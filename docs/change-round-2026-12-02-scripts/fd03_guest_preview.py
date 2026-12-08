#!/usr/bin/env python3
"""FD-03 step 1 – every accompanying guest opens a small read-only preview (2026-12-02).

The preview shows the fields of the "Add sharer / accompanying guest" pop-up (FD-P08): name, relationship,
adult / child, age, ID type, ID number (last four digits only) and share of rate.  The demo values are derived
from the guest's name, so they are the same on every run.  Idempotent.  Usage: python fd03_guest_preview.py [index.html]
"""
import hashlib
import html
import re
import sys
from pathlib import Path

PAGE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("front-desk/fd-03-check-in/index.html")
s = PAGE.read_text(encoding="utf-8")

TITLES = {"mr", "mrs", "ms", "miss", "dr", "prof", "mx", "master", "capt", "col", "sri", "smt", "shri"}
RELS = ["Spouse", "Friend", "Colleague", "Parent", "Other"]
IDS = ["Aadhaar (masked)", "Passport", "Driving licence", "Voter ID", "PAN card"]
SHARES = ["None", "None", "Equal"]


def icon(name, size=16):
    return ('<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            '<use href="/assets/icons/sprite.svg#%s"/></svg>' % (size, size, name))


def initials(name):
    w = [x for x in name.split() if x]
    while len(w) > 1 and w[0].lower().strip(".") in TITLES:
        w = w[1:]
    l = [x[0] for x in w if x[0].isalpha()]
    return ((l[0] + (l[-1] if len(l) > 1 else "")) if l else "?").upper()


def h(key, mod):
    return int(hashlib.md5(key.encode()).hexdigest(), 16) % mod


def modal(mid, name, kind, key, first):
    rel = "Spouse" if first and h(key + "r", 3) == 0 else RELS[h(key + "r", len(RELS))]
    age = 22 + h(key + "a", 41)
    idt = IDS[h(key + "i", len(IDS))]
    last4 = "%04d" % (1000 + h(key + "n", 8999))
    share = SHARES[h(key + "s", len(SHARES))]
    rows = [("Relationship", rel), ("Adult / child", kind), ("Age", "%d years" % age),
            ("ID type", idt), ("ID number", "•••• " + last4), ("Share of rate", share)]
    dl = "".join('<div class="ci-gp__f"><dt>%s</dt><dd>%s</dd></div>' % (k, html.escape(v)) for k, v in rows)
    n = html.escape(name)
    return (
        '<div class="modal modal--sm" id="%s" data-code="FD-P08-view" role="dialog" aria-modal="true" aria-labelledby="%s-t">'
        '<a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a>'
        '<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="%s-t">Accompanying guest</h2>'
        '<p class="modal__desc">Details entered when the guest was added</p></div>'
        '<a class="modal__close" href="#main" aria-label="Close">%s</a></div>'
        '<div class="modal__body"><div class="ci-gp"><div class="ci-gp__who"><span class="ci-gp__av" aria-hidden="true">%s</span>'
        '<div><strong>%s</strong><span>%s · %s</span></div></div><dl class="ci-gp__kv">%s</dl></div></div>'
        '<div class="modal__foot"><a class="btn btn--primary" href="#main">Close</a></div></div></div>'
        % (mid, mid, mid, icon("x"), html.escape(initials(name)), n, kind, rel, dl))


starts = [m.start() for m in re.finditer(r'<div class="variant[ "]', s)]
if not starts:
    sys.exit("no variants found")
bounds = starts + [len(s)]
out = [s[:starts[0]]]
n_li = n_mod = 0
li_pat = re.compile(r'<li>([^<]*?)\s*<span class="fd-muted">· (Adult|Child)</span></li>')
for i, a in enumerate(starts):
    v = s[a:bounds[i + 1]]
    if 'class="fd-person"' in v:
        out.append(v)
        continue
    # the variant's own FK number, and the modals that belong to it
    mk = re.search(r' v-(FK\d+)', v[:200])
    fk = mk.group(1) if mk else "x%d" % i
    ul = re.search(r'<ul class="fd-people">(.*?)</ul>', v, re.S)
    if ul and li_pat.search(ul.group(1)):
        modals = []
        cnt = [0]

        def repl(m):
            cnt[0] += 1
            name, kind = m.group(1).strip(), m.group(2)
            mid = "FD-P08v-%s-%d" % (fk, cnt[0])
            modals.append(modal(mid, name, kind, fk + name, cnt[0] == 1))
            return ('<li><a class="fd-person" href="#%s" title="Show the details of %s"><span class="fd-person__av" aria-hidden="true">%s</span>'
                    '<span class="fd-person__n">%s</span><span class="fd-muted">· %s</span>%s</a></li>'
                    % (mid, html.escape(name), html.escape(initials(name)), html.escape(name), kind,
                       '<svg class="icon fd-person__go" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-right"/></svg>'))

        new_ul = li_pat.sub(repl, ul.group(1))
        v = v.replace(ul.group(0), '<ul class="fd-people">' + new_ul + '</ul>', 1)
        n_li += cnt[0]
        # modals go in front of the variant's own "add guest" pop-up, outside every card
        mm = re.search(r'<div class="modal modal--lg" id="FD-P08[^"]*"', v)
        if mm:
            v = v[:mm.start()] + "".join(modals) + v[mm.start():]
            n_mod += len(modals)
        else:
            v = v + "".join(modals)
            n_mod += len(modals)
    out.append(v)
PAGE.write_text("".join(out), encoding="utf-8")
print("guests linked %d, previews %d" % (n_li, n_mod))

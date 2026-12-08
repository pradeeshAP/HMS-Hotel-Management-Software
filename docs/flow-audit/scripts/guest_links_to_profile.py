"""Round 2026-11-16 G: a click on a guest opens that guest's profile, not the guest list.
Every link to /reservation/rs-18-guest-profile/ (no hash) that names a guest - as its own text, or as the
"Open guest" / "Open profile" / "(guest profile)" link of a table row that names the guest - gets the
guest's section #GP-nnnn of RS-18. Menu items and generic "Guest profile" buttons keep pointing at the list.
Booking links to /reservation/rs-07-reservation-details/ inside a row or card that names an FK number get #FKnnnnn.
    python docs/flow-audit/scripts/guest_links_to_profile.py           # every page
"""
import glob
import re

GP_PAGE = "reservation/rs-18-guest-profile/index.html"
RS07 = "reservation/rs-07-reservation-details/index.html"
gp_html = open(GP_PAGE, encoding="utf-8").read()
NAMES = {}
for gid, name in re.findall(r'<a class="gp-row" href="#(GP-\d+)"[^>]*aria-label="Open ([^"]+)"', gp_html):
    NAMES.setdefault(name, gid)
FKS = set(re.findall(r'class="variant v-(FK\d+)"', open(RS07, encoding="utf-8").read()))
TITLE = re.compile(r"^(Mr|Mrs|Ms|Dr|Miss)\.?\s+")
GENERIC = re.compile(r"^(Open guest|Open profile.*|Guest profile|View guest|Profile)$", re.I)


def find_name(text):
    t = TITLE.sub("", text.strip())
    t = re.sub(r"\s*·.*$", "", t).strip()
    return NAMES.get(t)


def row_name(s, pos):
    """the guest named earlier in the same table row / list item / card"""
    start = max(s.rfind("<tr", 0, pos), s.rfind("<li", 0, pos), s.rfind('class="card', 0, pos))
    chunk = re.sub(r"<[^>]+>", "|", s[start:pos])
    for part in reversed([p.strip() for p in chunk.split("|") if p.strip()]):
        g = find_name(part)
        if g:
            return g
    return None


LINK = re.compile(r'<a([^>]*?)href="/reservation/rs-18-guest-profile/"([^>]*)>(.*?)</a>', re.S)
BLINK = re.compile(r'<a([^>]*?)href="/reservation/rs-07-reservation-details/"([^>]*)>(.*?)</a>', re.S)

pages = changed = links = 0
for p in glob.glob("**/*.html", recursive=True):
    if p.startswith(("docs", "dev-tools", "PMS_", "tools")):
        continue
    s = open(p, encoding="utf-8", newline="").read()
    if "rs-18-guest-profile/\"" not in s and "rs-07-reservation-details/\"" not in s:
        continue
    pages += 1
    out, last = [], 0
    n = 0
    for m in LINK.finditer(s):
        attrs = m.group(1) + m.group(2)
        if "nav__" in attrs or "mm-" in attrs:
            continue
        text = re.sub(r"<[^>]+>", "", m.group(3)).strip()
        gid = find_name(text)
        if not gid and (GENERIC.match(text) or "(guest profile)" in text):
            gid = row_name(s, m.start()) if GENERIC.match(text) else None
        if not gid:
            continue
        out.append(s[last:m.start()])
        out.append(m.group(0).replace('href="/reservation/rs-18-guest-profile/"', f'href="/reservation/rs-18-guest-profile/#{gid}"', 1))
        last = m.end()
        n += 1
    out.append(s[last:])
    s2 = "".join(out)
    # booking links whose own text is an FK number that has a section on RS-07
    def bfix(m):
        text = re.sub(r"<[^>]+>", "", m.group(3)).strip()
        fk = re.match(r"(FK\d{5})", text)
        if fk and fk.group(1) in FKS:
            return m.group(0).replace('href="/reservation/rs-07-reservation-details/"', f'href="/reservation/rs-07-reservation-details/#{fk.group(1)}"', 1)
        return m.group(0)
    s3 = BLINK.sub(bfix, s2)
    if s3 != s:
        open(p, "w", encoding="utf-8", newline="").write(s3)
        changed += 1
        links += n + sum(1 for a, b in zip(BLINK.findall(s), BLINK.findall(s3)) if a != b)
print(f"pages scanned {pages}, changed {changed}, links fixed about {links}")

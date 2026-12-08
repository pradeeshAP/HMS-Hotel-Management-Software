"""Round 2026-11-16 G: survey respondents and other named Reputation guests become guests of the guest master
(RS-18) and every "Open guest" opens that guest's profile (#GP-nnnn). Run after rpm_guest_identities.py."""
import glob
import re

REN = [("Priya Mathew", "Priya Kabir"), ("Daniel Fernandes", "Luc Moreau"), ("Sophie Dubois", "Sophie de Vries"),
       ("Imran Ahmed", "Imran Sagar"), ("Anjali Samuel", "Anjali Rahman"), ("Peter Weber", "Hans Mueller"),
       ("Chris Hughes", "Charlotte Fraser"), ("Meera Joseph", "Meera Khan"), ("Fatima Al.", "Fatima Al Mansoori.")]
gp = open("reservation/rs-18-guest-profile/index.html", encoding="utf-8").read()
NAMES = {}
for gid, name in re.findall(r'<a class="gp-row" href="#(GP-\d+)"[^>]*aria-label="Open ([^"]+)"', gp):
    NAMES.setdefault(name, gid)
for p in glob.glob("reputation-manager/**/*.html", recursive=True):
    s = open(p, encoding="utf-8", newline="").read()
    o = s
    for a, b in REN:
        s = s.replace(a, b)
    # "Open guest" in a response pop-up: the guest of the matching "Create case" pop-up rpm-p15-N
    def fix(m):
        n = m.group(2)
        d = re.search(r'id="rpm-p15-' + n + r'".*?survey response of ([^.<]+)\.', s, re.S)
        g = d and NAMES.get(d.group(1).strip())
        return m.group(0).replace('rs-18-guest-profile/"', f'rs-18-guest-profile/#{g}"') if g else m.group(0)
    s = re.sub(r'<a class="btn" href="/reservation/rs-18-guest-profile/"[^>]*>(Open guest)</a><a class="btn" href="#rpm-p15-(\d+)"', fix, s)
    if s != o:
        open(p, "w", encoding="utf-8", newline="").write(s)
        print("changed", p)

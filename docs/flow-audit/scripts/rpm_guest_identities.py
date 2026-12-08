"""Round 2026-11-16 G: the ten review guests of the Reputation demo become real guests of the guest master (RS-18),
so a click on a guest opens that guest's profile (/reservation/rs-18-guest-profile/#GP-nnnn) instead of the list.
Step 1 renames the reviewer everywhere in reputation-manager/ (full name, short "First L." form, "Dear First",
country where it changes). Step 2 (rpm_guest_links.py) points every guest link at the profile.
"""
import glob
import re

# old full name, old short, old country -> new full name, new short, new country, GP id
MAP = [
    ("Ravi Kapoor", "Ravi K.", "India", "Ravi Kabir", "Ravi K.", "India", "GP-0289"),
    ("Maria Rodriguez", "Maria R.", "Spain", "Claire Dubois", "Claire D.", "France", "GP-0348"),
    ("Kevin Lee", "Kevin L.", "UK", "Oliver Hughes", "Oliver H.", "UK", "GP-0263"),
    ("Hannah Becker", "Hannah B.", "Germany", "Anna Schneider", "Anna S.", "Germany", "GP-0254"),
    ("Marco Thomas", "Marco T.", "Italy", "Marco Rossi", "Marco R.", "Italy", "GP-0235"),
    ("Yuki Thomas", "Yuki T.", "Japan", "Yuki Tanaka", "Yuki T.", "Japan", "GP-0191"),
    ("Fatima Nazir", "Fatima N.", "India", "Fatima Al Mansoori", "Fatima A.", "UAE", "GP-0132"),
    ("Omar Samuel", "Omar S.", "Oman", "Omar Al Farsi", "Omar A.", "UAE", "GP-0086"),
    ("Teresa Fernandes", "Teresa F.", "India", "Parvathy Thomas", "Parvathy T.", "India", "GP-0016"),
    ("Sanjay Dubois", "Sanjay D.", "India", "Sanjay Nirav", "Sanjay N.", "India", "GP-0035"),
]

if __name__ == "__main__":
    changed = 0
    for p in glob.glob("reputation-manager/**/*.html", recursive=True):
        s = open(p, encoding="utf-8", newline="").read()
        o = s
        for of, osh, oc, nf, nsh, nc, _ in MAP:
            if oc != nc:
                s = s.replace(f"{of} · {oc}", f"{nf} · {nc}")
                s = re.sub(re.escape(osh) + r'(<span class="fd-sub">)' + re.escape(oc), lambda m: nsh + m.group(1) + nc, s)
            s = s.replace(of, nf).replace(osh, nsh)
            fo, fn = of.split()[0], nf.split()[0]
            if fo != fn:
                s = s.replace(f"Dear {fo},", f"Dear {fn},").replace(f"Dear {fo} ", f"Dear {fn} ")
        if s != o:
            open(p, "w", encoding="utf-8", newline="").write(s)
            changed += 1
    print("pages changed", changed)

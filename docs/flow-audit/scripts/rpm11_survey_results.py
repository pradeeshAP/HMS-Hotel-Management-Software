"""Round 2026-11-16 G: RPM-11 Survey results, Summary and Questions tabs redesigned.
Summary  : NPS · Answer rate · Department scores in one row, then NPS by month and What guests say.
Questions: one list - each question with its department, a stacked 1-5 (or detractor / passive / promoter) bar,
           the average and the number of answers; the open question below as comment cards.
Every distribution adds up to 87 completed answers and gives the average shown (the old page showed the same
2 / 3 / 6 / 28 / 48 split for every question). Run from the project root; rewrites the content between the tabs
and the first toast of both pages.
"""
import re

D = "reputation-manager/rpm-11-survey-results/"
ICON = '<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{n}"/></svg>'
N = 87
QS = [  # question, department, counts 1..5
    ("How would you rate your overall stay?", "Management", [1, 2, 5, 25, 54]),
    ("How was your check-in?", "Front Office", [2, 2, 6, 27, 50]),
    ("How clean was your room?", "Housekeeping", [1, 3, 7, 26, 50]),
    ("How was the bed and your sleep?", "Housekeeping", [2, 3, 8, 28, 46]),
    ("How was your bathroom?", "Housekeeping", [3, 4, 8, 29, 43]),
    ("How was the breakfast?", "F&amp;B", [3, 5, 10, 30, 39]),
    ("How friendly was our staff?", "Front Office", [4, 6, 11, 30, 36]),
    ("How was the value for money?", "Management", [4, 5, 12, 30, 36]),
    ("How was the Wi-Fi?", "IT", [5, 7, 13, 28, 34]),
]
avg = lambda c: sum((i + 1) * v for i, v in enumerate(c)) / sum(c)
DEPTS = {}
for q, d, c in QS:
    DEPTS.setdefault(d, []).append(avg(c))
DEP = sorted(((d, sum(v) / len(v)) for d, v in DEPTS.items()), key=lambda x: -x[1])
PRO, PAS, DET = 58, 18, 11
COMMENTS = [("Wonderful stay, the staff were very kind.", "Priya Kabir", "good", "Staff", "GP-0022"),
            ("Loved the pool view room.", "Luc Moreau", "good", "Room", "GP-0260"),
            ("Cockroach in the bathroom, room not clean.", "Fatima Al Mansoori", "bad", "Housekeeping", "GP-0132"),
            ("Breakfast could have more Kerala dishes.", "Hans Mueller", "mid", "F&amp;B", "GP-0108"),
            ("Wi-Fi was slow in the evening.", "Charlotte Fraser", "bad", "IT", "GP-0015"),
            ("Quick check-in, lovely welcome drink.", "Marco Rossi", "good", "Front Office", "GP-0235")]


def head(t, icon, extra=""):
    return f'<div class="rpm-blk__h"><h2 class="rpm-blk__t">{ICON.format(s=16, n=icon)}{t}</h2>{extra}</div>'


def summary():
    nps = round((PRO - DET) * 100 / N)
    seg = f'<div class="rpm-stack rpm-stack--nps" role="img" aria-label="Promoters {PRO}, passives {PAS}, detractors {DET}"><i style="--w:{DET * 100 / N:.1f}%" class="s-de"></i><i style="--w:{PAS * 100 / N:.1f}%" class="s-pa"></i><i style="--w:{PRO * 100 / N:.1f}%" class="s-pr"></i></div>'
    npsc = (f'<section class="card rpm-blk rpm-sv-nps">{head("NPS", "gauge", "<span class=\"pill pill--ready\">target +50 · met</span>")}'
            f'<div class="rpm-sv-big"><b class="num">+{nps}</b><span><small>Net promoter score</small>{N} answers · last 30 days</span></div>{seg}'
            f'<ul class="rpm-sv-leg"><li class="s-pr"><b class="num">{PRO}</b>Promoters <small>9–10</small></li><li class="s-pa"><b class="num">{PAS}</b>Passives <small>7–8</small></li><li class="s-de"><b class="num">{DET}</b>Detractors <small>0–6</small></li></ul></section>')
    fun = [("Sent", 214), ("Delivered", 205), ("Opened", 131), ("Completed", 87)]
    fl = "".join(f'<li><span>{n}</span><i style="--w:{v * 100 / 214:.0f}%"></i><b class="num">{v}</b><small>{"" if k == 0 else str(round(v * 100 / fun[k - 1][1])) + " %"}</small></li>' for k, (n, v) in enumerate(fun))
    ans = (f'<section class="card rpm-blk rpm-sv-ans">{head("Answer rate", "send", "<a class=\"fd-link\" href=\"/reputation-manager/rpm-10-survey-sending-rules/\" data-leads-to=\"RPM-10\">Sending rules →</a>")}'
           f'<div class="rpm-sv-big"><b class="num">42<small>%</small></b><span><small>Completed ÷ delivered</small>87 of 205 guests answered</span></div>'
           f'<ul class="rpm-funnel2">{fl}</ul></section>')
    dl = "".join(f'<li><span>{d}</span><i class="rpm-sv-bar rpm-sv-bar--{"ok" if v >= 4.25 else ("mid" if v >= 4.0 else "bad")}" style="--w:{v * 20:.0f}%"></i><b class="num">{v:.1f}</b></li>' for d, v in DEP)
    dep = (f'<section class="card rpm-blk rpm-sv-dep">{head("Department scores", "building", "<span class=\"fd-muted\">average of 1–5</span>")}'
           f'<ul class="rpm-sv-deps">{dl}</ul><p class="rpm-sv-note">{ICON.format(s=14, n="alert")}IT is below 4.0 – Wi-Fi answers pull it down.</p></section>')
    months = [("May", 41), ("Jun", 45), ("Jul", 48), ("Aug", 50), ("Sep", 52), ("Oct", 54)]
    cols = "".join(f'<li style="--h:{v * 1.6:.0f}%"><b class="num">+{v}</b><i></i><small>{m}</small></li>' for m, v in months)
    trend = (f'<section class="card rpm-blk rpm-sv-tr">{head("NPS by month", "trending-up", "<span class=\"rpm-d rpm-d--ok\">+13 since May</span>")}'
             f'<ol class="rpm-cols">{cols}</ol></section>')
    cm = "".join(f'<li class="rpm-cm rpm-cm--{t}"><p>“{q}”</p><span><a class="fd-link" href="/reservation/rs-18-guest-profile/#{g}" data-leads-to="GP">{n}</a><span class="chip">{d}</span></span></li>' for q, n, t, d, g in COMMENTS)
    com = (f'<section class="card rpm-blk rpm-sv-cm">{head("What guests say", "message-square", "<a class=\"fd-link\" href=\"/reputation-manager/rpm-11-survey-results/responses.html\">All responses →</a>")}'
           f'<ul class="rpm-cms">{cm}</ul></section>')
    return f'<div class="rpm-sv3" data-code="RPM-11-1">{npsc}{ans}{dep}</div><div class="rpm-sv2">{trend}{com}</div>\n'


def questions():
    legend = '<div class="rpm-qleg" aria-hidden="true"><span class="q1">1</span><span class="q2">2</span><span class="q3">3</span><span class="q4">4</span><span class="q5">5</span><small>answer (1 = poor, 5 = excellent)</small></div>'
    nps_row = (f'<li class="rpm-qr"><span class="rpm-qr__n">1</span><span class="rpm-qr__t"><b>How likely are you to recommend The Aviv Kochi to a friend or colleague?</b><span class="chip">NPS · 0–10</span></span>'
               f'<div class="rpm-stack rpm-stack--nps"><i style="--w:{DET * 100 / N:.1f}%" class="s-de" title="Detractors {DET}"><em>{DET}</em></i><i style="--w:{PAS * 100 / N:.1f}%" class="s-pa" title="Passives {PAS}"><em>{PAS}</em></i><i style="--w:{PRO * 100 / N:.1f}%" class="s-pr" title="Promoters {PRO}"><em>{PRO}</em></i></div>'
               f'<span class="rpm-qr__a"><b class="num">+54</b><small>NPS</small></span><span class="rpm-qr__c"><b class="num">{N}</b><small>answers</small></span></li>')
    rows = nps_row
    for k, (q, d, c) in enumerate(QS, start=2):
        a = avg(c)
        st = "".join(f'<i class="q{i + 1}" style="--w:{v * 100 / N:.1f}%" title="{i + 1}: {v} answers">{"<em>" + str(v) + "</em>" if v * 100 / N >= 7 else ""}</i>' for i, v in enumerate(c))
        tone = "ok" if a >= 4.25 else ("mid" if a >= 4.0 else "bad")
        rows += (f'<li class="rpm-qr"><span class="rpm-qr__n">{k}</span><span class="rpm-qr__t"><b>{q}</b><span class="chip">{d}</span></span>'
                 f'<div class="rpm-stack">{st}</div>'
                 f'<span class="rpm-qr__a rpm-qr__a--{tone}"><b class="num">{a:.1f}</b><small>of 5</small></span><span class="rpm-qr__c"><b class="num">{sum(c)}</b><small>answers</small></span></li>')
    lst = (f'<section class="card rpm-blk rpm-qs" data-code="RPM-11-2">{head("Rating questions", "bar-chart", legend)}'
           f'<ol class="rpm-ql">{rows}</ol></section>')
    cm = "".join(f'<li class="rpm-cm rpm-cm--{t}"><p>“{q}”</p><span><a class="fd-link" href="/reservation/rs-18-guest-profile/#{g}" data-leads-to="GP">{n}</a><span class="chip">{d}</span></span></li>' for q, n, t, d, g in COMMENTS)
    opn = (f'<section class="card rpm-blk rpm-sv-cm">{head("11 · Anything we could do better?", "message-square", "<span class=\"fd-muted\">open answer · 41 comments</span>")}'
           f'<ul class="rpm-cms rpm-cms--3">{cm}</ul></section>')
    return lst + opn + "\n"


for f, body in (("index.html", summary()), ("questions.html", questions())):
    s = open(D + f, encoding="utf-8", newline="").read()
    a = s.index("</nav>", s.index('<nav class="ltabs"')) + len("</nav>") + 1
    b = s.index('<div class="fd-toast"', a)
    s = s[:a] + body + s[b:]
    open(D + f, "w", encoding="utf-8", newline="").write(s)
    print("rewrote", f)

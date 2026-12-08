"""shell.py - make a new static page from an existing page's shell (head, sidebar, top bar), swapping in a new <main>."""
import re, os
from cr import *

STD_SHEETS = ['/css/aviv/aviv.css', '/css/aviv/fd.css', '/css/aviv/fds.css', '/css/aviv/costcontrol.css', '/css/aviv/finance.css',
              '/css/aviv/dashboard.css', '/css/aviv/revenue.css', '/css/aviv/reservation.css']


def crumbs(items):
    out = '<li><a href="/common/cm-06-home-launcher/">Home</a></li>'
    for label, href in items:
        chev = ic('chevron-right', 14)
        out += f'<li>{chev}<a href="{href}">{label}</a></li>' if href else f'<li>{chev}<span aria-current="page">{label}</span></li>'
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><ol>{out}</ol></nav>'


def header(title, code, crumb_items, actions='', filters=''):
    return ('<header class="page-header"><div class="page-header__top">' + crumbs(crumb_items) + '</div>'
            '<div class="page-header__row"><div class="page-header__text">'
            f'<h1 class="page-header__title">{title}</h1></div><span class="code-chip" title="Screen code">{code}</span>'
            + (f'<div class="page-header__filters">{filters}</div>' if filters else '')
            + (f'<div class="page-header__actions">{actions}</div>' if actions else '') + '</div></header>')


FLOW = (modal('flow-done', 'Done', '', '<p class="field__hint">The action is recorded with your name and the time. In the live system this saves the entry and updates the screens that read it.</p>',
              btn('OK', '#main', True), 'sm')
        + modal('flow-file', 'File ready', '', '<p class="field__hint">In the live system your file opens here to print or save, and the export is logged with your name and the time.</p>',
                btn('OK', '#main', True), 'sm'))


def make(shell_rel, out_rel, code, title, page_title, main_html, own_css, sheets=None, help_html=''):
    out_rel = out_rel.lstrip('/')
    s = rd(shell_rel)
    # head stylesheets
    sheets = sheets or STD_SHEETS
    head_end = s.find('</head>')
    head = s[:head_end]
    head = re.sub(r'\s*<link rel="stylesheet" href="(?!/css/aviv/(?:refresh|responsive|theme|print)\.css)[^"]*"[^>]*>', '', head)
    links = ''.join(f'\n    <link rel="stylesheet" href="{x}">' for x in sheets) + f'\n    <link rel="stylesheet" href="{own_css}">'
    head = head.replace('\n    <link rel="stylesheet" href="/css/aviv/refresh.css">', links + '\n    <link rel="stylesheet" href="/css/aviv/refresh.css">', 1)
    head = re.sub(r'<title>[^<]*</title>', f'<title>{page_title} · Aviv PMS</title>', head)
    s = head + s[head_end:]
    s = re.sub(r'<body data-screen="[^"]*" data-code="[^"]*"', f'<body data-screen="{code}" data-code="{code}"', s, count=1)
    a = s.find('<main'); b = s.find('</main>') + len('</main>')
    main = f'<main class="app__content" id="main" data-code="{code}" tabindex="-1">\n{main_html}\n{help_html}{FLOW}</main>'
    s = s[:a] + main + s[b:]
    # nothing in the sidebar is active until the menu script runs
    s = s.replace('class="nav__item is-active"', 'class="nav__item"').replace(' aria-current="page" title=', ' title=')
    os.makedirs(os.path.dirname(p(out_rel)), exist_ok=True)
    wr(out_rel, s)
    return out_rel


def helpbox(code, what, how, frm, leads):
    return (f'<details class="helpbox"><summary>{ic("help")} Help for this screen <span class="code-chip">{code}</span></summary><dl class="helpbox__body">'
            f'<dt>What it is for</dt><dd>{what}</dd><dt>How it works</dt><dd>{how}</dd><dt>Opened from</dt><dd>{frm}</dd><dt>Leads to</dt><dd>{leads}</dd></dl></details>')


def kpis(items):
    li = ''.join(f'<li class="cc-kpi{(" cc-kpi--" + k) if k else ""}"><span class="cc-kpi__v">{v}</span><span class="cc-kpi__l">{l}</span><span class="cc-kpi__s">{s}</span></li>'
                 for v, l, s, k in items)
    return f'<ul class="cc-kpis">{li}</ul>'


def tabs(items, cur):
    return ('<nav class="ltabs" aria-label="Views"><div class="ltabs__list">' +
            ''.join(f'<a href="{h}"{" aria-current=\"page\"" if k == cur else ""}>{l}{f"<span class=\"ltabs__n\">{n}</span>" if n else ""}</a>' for k, h, l, n in items)
            + '</div></nav>')


def table(code, caption, heads, rows, nosort=False, cls=''):
    th = ''.join(f'<th scope="col">{h}</th>' if h else '<th scope="col"><span class="sr-only">Actions</span></th>' for h in heads)
    tr = ''.join('<tr>' + ''.join(f'<td class="dt__td" data-label="{heads[i] or "Actions"}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    ns = ' data-nosort' if nosort else ''
    return (f'<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug{(" " + cls) if cls else ""}" data-code="{code}"{ns} data-mc>'
            f'<caption class="sr-only">{caption}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div></div>')

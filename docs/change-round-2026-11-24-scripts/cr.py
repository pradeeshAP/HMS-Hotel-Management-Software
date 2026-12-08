"""cr.py - helpers for the client-notes change round (notes of 19-11-2026, built 2026-11-24)."""
import re, os, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def p(rel):
    return os.path.join(ROOT, rel)

def rd(rel):
    with open(p(rel), encoding='utf8', newline='') as f:
        return f.read()

def wr(rel, s):
    with open(p(rel), 'w', encoding='utf8', newline='') as f:
        f.write(s)

def ic(name, size=20):
    return (f'<svg class="icon" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" '
            f'focusable="false"><use href="/assets/icons/sprite.svg#{name}"/></svg>')

CHEV = ic('chevron-down')

def sel(id_, label, options, selected=None, hint='', req=False, fw=None, name=None):
    o = ''.join(f'<option{" selected" if x == selected else ""}>{x}</option>' for x in options)
    r = ' <span class="field__req" title="Required">*</span>' if req else ''
    h = f'<span class="field__hint">{hint}</span>' if hint else ''
    f = f' data-fw="{fw}"' if fw else ''
    n = f' name="{name}"' if name else ''
    return (f'<div class="field"{f}><label class="field__label" for="{id_}">{label}{r}</label><div class="field__wrap">'
            f'<select class="field__input field__input--select" id="{id_}"{n}>{o}</select>{CHEV}</div>{h}</div>')

def inp(id_, label, value='', type_='text', hint='', req=False, fw=None, ph='', cls='', wide=False):
    r = ' <span class="field__req" title="Required">*</span>' if req else ''
    h = f'<span class="field__hint">{hint}</span>' if hint else ''
    f = f' data-fw="{fw}"' if fw else ''
    pl = f' placeholder="{ph}"' if ph else ''
    num = ' num' if type_ in ('number', 'date', 'time', 'datetime-local') else ''
    w = ' field--wide' if wide else ''
    rq = ' required' if req else ''
    return (f'<div class="field{w}"{f}><label class="field__label" for="{id_}">{label}{r}</label>'
            f'<input class="field__input{num}{cls}" id="{id_}" type="{type_}" value="{value}"{pl}{rq}>{h}</div>')

def area(id_, label, value='', rows=3, hint='', req=False):
    r = ' <span class="field__req" title="Required">*</span>' if req else ''
    h = f'<span class="field__hint">{hint}</span>' if hint else ''
    return (f'<div class="field field--wide"><label class="field__label" for="{id_}">{label}{r}</label>'
            f'<textarea class="field__input" id="{id_}" rows="{rows}">{value}</textarea>{h}</div>')

def sw(id_, label, checked=False):
    c = ' checked' if checked else ''
    return (f'<div class="field field--toggle"><label class="sw" for="{id_}"><input id="{id_}" type="checkbox" role="switch"{c}>'
            f'<span class="sw__track"></span>{label}</label></div>')

def checks(legend, name, items, checked=(), hint=''):
    h = f'<span class="field__hint">{hint}</span>' if hint else ''
    b = ''.join(f'<label class="check"><input class="check__input" type="checkbox" name="{name}" value="{x}"'
                f'{" checked" if x in checked else ""}><span class="check__box"></span>{x}</label>' for x in items)
    return f'<fieldset class="field fd-fieldset field--wide"><legend class="field__label">{legend}</legend><div class="row fd-multi">{b}</div>{h}</fieldset>'

def radios(legend, name, items, checked=None, hint=''):
    h = f'<span class="field__hint">{hint}</span>' if hint else ''
    b = ''.join(f'<label class="check check--radio"><input class="check__input" type="radio" name="{name}" value="{x}"'
                f'{" checked" if x == checked else ""}><span class="check__box"></span>{x}</label>' for x in items)
    return f'<fieldset class="field fd-fieldset field--wide"><legend class="field__label">{legend}</legend><div class="row fd-multi">{b}</div>{h}</fieldset>'

def modal(id_, title, desc, body, foot, size='', code=''):
    sz = f' modal--{size}' if size else ''
    cd = f' data-code="{code}"' if code else ''
    return (f'<div class="modal{sz}" id="{id_}"{cd} role="dialog" aria-modal="true" aria-labelledby="{id_}-t">'
            f'<a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a><div class="modal__box">'
            f'<div class="modal__head"><div><h2 class="modal__title" id="{id_}-t">{title}</h2>'
            f'{f"<p class=\"modal__desc\">{desc}</p>" if desc else ""}</div><a class="modal__close" href="#main" aria-label="Close">{ic("x")}</a></div>'
            f'<div class="modal__body">{body}</div><div class="modal__foot">{foot}</div></div></div>')

def toast(id_, title, small=''):
    return (f'<div class="fd-toast" id="{id_}" role="status" aria-live="polite">{ic("check-circle")}<div class="fd-toast__text">{title}'
            f'{f"<small>{small}</small>" if small else ""}</div><a class="fd-toast__x" href="#main" aria-label="Dismiss">{ic("x")}</a></div>')

def btn(text, href, primary=False, icon=None, sm=False, leads=None, extra=''):
    c = 'btn' + (' btn--primary' if primary else '') + (' btn--sm' if sm else '')
    l = f' data-leads-to="{leads}"' if leads else ''
    return f'<a class="{c}" href="{href}"{l}{extra}>{ic(icon) if icon else ""}{text}</a>'

def once(s, old, new, label='', count=1):
    n = s.count(old)
    if n < 1:
        raise SystemExit(f'NOT FOUND: {label or old[:80]}')
    if count and n != count:
        raise SystemExit(f'EXPECTED {count} got {n}: {label or old[:80]}')
    return s.replace(old, new)

def insert_before(s, marker, html, label=''):
    i = s.find(marker)
    if i < 0:
        raise SystemExit(f'MARKER NOT FOUND: {label or marker[:80]}')
    return s[:i] + html + s[i:]

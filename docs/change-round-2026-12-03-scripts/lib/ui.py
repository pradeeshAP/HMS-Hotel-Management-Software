"""Small HTML builders shared by the item scripts (fields, pop-ups, icons, flow-done)."""
from html import escape as esc

def svg(name, size=16):
    return ('<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            '<use href="/assets/icons/sprite.svg#%s"/></svg>' % (size, size, name))

CHEV = svg('chevron-down')


def field(label, id_, name=None, kind='text', opts=None, req=False, hint=None, value='', fw='s', ph=None, cls='', extra=''):
    name = name or id_
    r = ' <span class="field__req" title="Required">*</span>' if req else ''
    reqa = ' required' if req else ''
    if kind == 'select':
        o = ''.join('<option%s>%s</option>' % (' selected' if i == 0 and value == '' and False else '', x) if not isinstance(x, tuple)
                    else '<option value="%s">%s</option>' % x for i, x in enumerate(opts or []))
        ctl = ('<div class="field__wrap"><select class="field__input field__input--select" id="%s" name="%s"%s>%s</select>%s</div>'
               % (id_, name, reqa, o, CHEV))
    elif kind == 'textarea':
        ctl = '<textarea class="field__input" id="%s" name="%s" rows="3"%s%s>%s</textarea>' % (id_, name, reqa, (' placeholder="%s"' % ph) if ph else '', value)
    else:
        ctl = '<input class="field__input" id="%s" name="%s" type="%s"%s%s%s%s>' % (
            id_, name, kind, reqa, (' value="%s"' % value) if value != '' else '', (' placeholder="%s"' % ph) if ph else '', extra)
    h = '<span class="field__hint">%s</span>' % hint if hint else ''
    return '<div class="field %s" data-fw="%s"><label class="field__label" for="%s">%s%s</label>%s%s</div>' % (cls, fw, id_, label, r, ctl, h)


def modal(mid, title, desc, body, foot=None, size='', code=None, form_action=None, close='#main'):
    """pop-up; foot = html of footer buttons (default Cancel + Save -> #flow-done)."""
    foot = foot if foot is not None else ('<a class="btn" href="%s">Cancel</a><a class="btn btn--primary" href="#flow-done">Save</a>' % close)
    code_attr = (' data-code="%s"' % code) if code else ''
    chip = (' <span class="code-chip">%s</span>' % code) if code else ''
    box_o = '<form class="modal__box" action="%s" method="get">' % form_action if form_action else '<div class="modal__box">'
    box_c = '</form>' if form_action else '</div>'
    return ('<div class="modal%s" id="%s"%s role="dialog" aria-modal="true" aria-labelledby="%s-t"><a class="modal__backdrop" href="%s" aria-label="Close" tabindex="-1"></a>'
            '%s<div class="modal__head"><div><h2 class="modal__title" id="%s-t">%s%s</h2><p class="modal__desc">%s</p></div>'
            '<a class="modal__close" href="%s" aria-label="Close">%s</a></div><div class="modal__body">%s</div>'
            '<div class="modal__foot">%s</div>%s</div>'
            % ((' ' + size) if size else '', mid, code_attr, mid, close, box_o, mid, title, chip, desc, close, svg('x', 18), body, foot, box_c))


def flow_done(text='The action is recorded with your name and the time.'):
    return ('<div class="modal modal--sm" id="flow-done" data-flow="flow-done" role="dialog" aria-modal="true" aria-labelledby="flow-done-t">'
            '<a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a><div class="modal__box"><div class="modal__head"><div>'
            '<h2 class="modal__title" id="flow-done-t">Done</h2></div><a class="modal__close" href="#" aria-label="Close">%s</a></div>'
            '<div class="modal__body"><p class="field__hint">%s</p></div><div class="modal__foot"><a class="btn btn--primary" href="#">OK</a></div></div></div>'
            % (svg('x', 18), text))


def ensure_flow_done(s, text='The action is recorded with your name and the time.'):
    if 'id="flow-done"' in s:
        return s
    k = s.rfind('</main>')
    return s[:k] + flow_done(text) + s[k:]


def btn(label, href, icon=None, primary=False, leads=None, small=False):
    c = 'btn' + (' btn--primary' if primary else '') + (' btn--xs' if small else '')
    return '<a class="%s" href="%s"%s>%s%s</a>' % (c, href, (' data-leads-to="%s"' % leads) if leads else '', svg(icon) if icon else '', label)

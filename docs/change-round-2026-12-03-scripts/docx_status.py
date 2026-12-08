"""Write the Status column of the client's Word document (round 2026-12-03 .. 06).

usage: python docx_status.py SRC.docx DST.docx
Only cells that still say "Open" are changed (Later / Done / No need editing / ... are left alone).
  C  -> green bold "Completed"
  CF -> green bold "Completed (UI)", red bold "+ Functionality" and the functionality note in small red text
  F  -> red bold "Functionality" and the note in small red text
Items that are not in status.py stay "Open".
"""
import re, sys, zipfile
from xml.sax.saxutils import escape
from status import STATUS

GREEN, RED = '1E7B34', 'C00000'
SRC, DST = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(SRC)
doc = z.read('word/document.xml').decode('utf8')


def func_note(note):
    """The part of the note that says what the backend must do."""
    i = note.find('Functionality:')
    if i >= 0:
        t = note[i + len('Functionality:'):].strip()
    else:
        parts = [p.strip() for p in re.split(r';|\. | – ', note) if p.strip()]
        key = re.compile(r'backend|needs|shopper|connection|Channel Manager|only|follows|not adjusted|Push', re.I)
        hit = [p for p in parts if key.search(p)]
        t = (hit[-1] if hit else parts[-1]) if parts else ''
    t = t.strip(' .').strip()
    if len(t) > 150:
        t = t[:147].rsplit(' ', 1)[0] + '…'
    return t[:1].upper() + t[1:] if t else ''


def para(text, color, size=19, bold=True):
    b = '<w:b/><w:bCs/>' if bold else ''
    return ('<w:p><w:pPr><w:spacing w:before="0" w:after="0"/><w:jc w:val="center"/></w:pPr><w:r><w:rPr>%s<w:color w:val="%s"/>'
            '<w:sz w:val="%d"/><w:szCs w:val="%d"/></w:rPr><w:t xml:space="preserve">%s</w:t></w:r></w:p>' % (b, color, size, size, escape(text)))


def build(kind, note):
    if kind == 'C':
        return para('Completed', GREEN)
    if kind == 'CF':
        out = para('Completed (UI)', GREEN) + para('+ Functionality', RED)
    else:
        out = para('Functionality', RED)
    fn = func_note(note)
    if fn:
        out += para(fn, RED, size=14, bold=False)
    return out


done, skipped = [], []


def fill_row(row):
    cells = re.findall(r'<w:tc>.*?</w:tc>', row, re.S)
    if len(cells) != 3:
        return row
    txt = lambda c: ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', c)).strip()
    ref = txt(cells[0])
    if not ref.isdigit() or int(ref) not in STATUS:
        return row
    if txt(cells[2]) != 'Open':
        skipped.append((int(ref), txt(cells[2])))
        return row
    kind, where, note = STATUS[int(ref)]
    c3 = cells[2]
    head = c3[:c3.find('<w:p ') if '<w:p ' in c3 else c3.find('<w:p>')]
    new = head + build(kind, note) + '</w:tc>'
    done.append(int(ref))
    return row.replace(c3, new, 1)


doc2 = re.sub(r'<w:tr[ >].*?</w:tr>', lambda m: fill_row(m.group(0)), doc, flags=re.S)
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED) as out:
    for it in z.infolist():
        out.writestr(it, doc2.encode('utf8') if it.filename == 'word/document.xml' else z.read(it.filename))
print('rows filled', len(done))
print('in status.py but not Open in the document:', skipped)
open_left = [int(m) for m in re.findall(r'<w:t[^>]*>(\d+)</w:t>', '') ]

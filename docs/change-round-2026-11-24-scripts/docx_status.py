"""Write the Status column of the client's Word document (a copy is saved in docs/)."""
import re, zipfile, sys, os
from status import STATUS, COLOR

SRC = sys.argv[1]
DST = sys.argv[2]
z = zipfile.ZipFile(SRC)
doc = z.read('word/document.xml').decode('utf8')


def fill_row(row):
    cells = re.findall(r'<w:tc>.*?</w:tc>', row, re.S)
    if len(cells) != 3:
        return row
    ref = ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', cells[0])).strip()
    if not ref.isdigit():
        return row
    st = STATUS.get(int(ref), '')
    if not st:
        return row
    c3 = cells[2]
    if re.search(r'<w:t[ >]', c3):
        return row
    run = (f'<w:r><w:rPr><w:b/><w:color w:val="{COLOR[st]}"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr><w:t>{st}</w:t></w:r>')
    if '</w:p>' in c3:
        p_end = c3.rfind('</w:p>')
        c3n = c3[:p_end] + run + c3[p_end:]
        c3n = re.sub(r'<w:p([^>]*)/>', r'<w:p\1>' + run + '</w:p>', c3n) if c3n == c3 else c3n
    else:
        c3n = re.sub(r'<w:p([^>]*)/>', r'<w:p\1>' + run + '</w:p>', c3, count=1)
    return row.replace(c3, c3n, 1)


n = [0]


def rowfix(m):
    r = fill_row(m.group(0))
    if r != m.group(0):
        n[0] += 1
    return r


doc2 = re.sub(r'<w:tr[ >].*?</w:tr>', rowfix, doc, flags=re.S)
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED) as out:
    for it in z.infolist():
        data = doc2.encode('utf8') if it.filename == 'word/document.xml' else z.read(it.filename)
        out.writestr(it, data)
print('rows filled', n[0])

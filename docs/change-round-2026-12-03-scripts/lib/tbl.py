"""Table editing helpers: take the sort / phone-card markup off a table, change columns or rows, and run the two tools again."""
import importlib.util, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, 'tools', file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


_sort = _load('addsort', 'add-table-sort.py')
_cards = _load('addcards', 'add-mobile-cards.py')

TABLE = re.compile(r'<table\b[^>]*>.*?</table>', re.S)
ROW = re.compile(r'<tr\b[^>]*>.*?</tr>', re.S)
CELL = re.compile(r'<t([dh])\b([^>]*)>(.*?)</t\1>', re.S)


def plain(t):
    """a table without the sort and card markup"""
    if re.match(r'<table\b[^>]*class="[^"]*\bsrt\b', t):
        t = _sort.unsort(t)
    t = _cards.strip_cards(t)
    return t


def cells(row):
    return [(m.group(0), m.group(1), m.group(2), m.group(3)) for m in CELL.finditer(row)]


def drop_col(table, idx):
    """remove column idx (0-based) from header and all rows (rows without that many cells are left alone)"""
    def one(m):
        r = m.group(0)
        cs = cells(r)
        if len(cs) > idx:
            r = r.replace(cs[idx][0], '', 1)
        return r
    return ROW.sub(one, table)


def map_rows(table, fn, body_only=True):
    """fn(row_html, cells) -> new row html for every body row"""
    def one(m):
        r = m.group(0)
        if '<th' in r and '<td' not in r:
            return r
        return fn(r, cells(r))
    return ROW.sub(one, table)


def tool_run(*pages):
    for p in pages:
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'add-table-sort.py'), p, '--refresh'], cwd=ROOT, capture_output=True)
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'add-mobile-cards.py'), p, '--refresh'], cwd=ROOT, capture_output=True)

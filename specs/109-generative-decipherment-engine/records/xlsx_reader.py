"""Minimal stdlib xlsx reader: shared strings + sheet XML -> rows of cell values."""
import zipfile, re, sys
from xml.etree import ElementTree as ET

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}

def load(path):
    z = zipfile.ZipFile(path)
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        root = ET.fromstring(z.read('xl/sharedStrings.xml'))
        for si in root.findall('m:si', NS):
            shared.append(''.join(t.text or '' for t in si.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')))
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    relmap = {rel.get('Id'): rel.get('Target') for rel in rels}
    sheets = []
    for sh in wb.find('m:sheets', NS):
        rid = sh.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
        target = relmap[rid].lstrip('/')
        if not target.startswith('xl/'):
            target = 'xl/' + target
        sheets.append((sh.get('name'), target))
    return z, shared, sheets

def col_to_idx(ref):
    m = re.match(r'([A-Z]+)', ref)
    n = 0
    for ch in m.group(1):
        n = n * 26 + (ord(ch) - 64)
    return n - 1

def sheet_rows(z, shared, target, max_rows=None):
    root = ET.fromstring(z.read(target))
    rows = []
    for row in root.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row'):
        cells = {}
        maxc = -1
        for c in row.findall('m:c', NS):
            idx = col_to_idx(c.get('r'))
            t = c.get('t')
            v = c.find('m:v', NS)
            isel = c.find('m:is', NS)
            if t == 's' and v is not None:
                val = shared[int(v.text)]
            elif isel is not None:
                val = ''.join(x.text or '' for x in isel.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t'))
            elif v is not None:
                val = v.text
            else:
                val = None
            cells[idx] = val
            maxc = max(maxc, idx)
        rows.append([cells.get(i) for i in range(maxc + 1)])
        if max_rows and len(rows) >= max_rows:
            break
    return rows

if __name__ == '__main__':
    path = sys.argv[1]
    z, shared, sheets = load(path)
    for name, target in sheets:
        rows = sheet_rows(z, shared, target, max_rows=4)
        n = len(sheet_rows(z, shared, target)) if False else None
        print(f'=== SHEET: {name} ({target})')
        for r in rows:
            print('   ', r)

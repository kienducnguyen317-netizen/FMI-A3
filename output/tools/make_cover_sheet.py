"""Make the assignment cover page and peer review form from the brief's own template pages.
Usage: python3 output/tools/make_cover_sheet.py [fields.json] [out.docx]
Defaults: data/cover/cover_fields.json -> data/cover/cover_sheet.docx
Copies brief/ASM3_brief_2026C.docx (never edits it), keeps only its last pages (cover page and
peer review form; the filled example table is dropped), and writes the field values into the
empty cells. Text in [square brackets] is highlighted yellow as a placeholder.
The result is placed in the report by insert_cover_sheet.py at the @@COVER_SHEET@@ marker."""
import json, os, re, sys, copy
import docx
from docx.enum.text import WD_COLOR_INDEX

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FIELDS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'data/cover/cover_fields.json')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'data/cover/cover_sheet.docx')
F = json.load(open(FIELDS))
d = docx.Document(os.path.join(ROOT, 'brief/ASM3_brief_2026C.docx'))
body = d.element.body
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

def text(el): return ''.join(t.text or '' for t in el.iter(W + 't'))
kids = [k for k in body if k.tag != W + 'sectPr']
start = next(i for i, k in enumerate(kids) if 'Assignment Cover Page' in text(k))
# keep the logo paragraph just before the title (it holds a drawing); drop the page break before it
while start > 0 and kids[start - 1].find('.//' + W + 'drawing') is not None:
    start -= 1
ex = next(i for i, k in enumerate(kids) if text(k).startswith('Example as how to fill'))
for k in kids[:start] + kids[ex:]:
    body.remove(k)

def put(par, value, bold=False):
    """Write value into a paragraph, splitting [placeholders] into highlighted runs."""
    for r in list(par.runs): r._r.getparent().remove(r._r)
    ps = par._p.pPr.find(W + 'pStyle') if par._p.pPr is not None else None
    if ps is not None: par._p.pPr.remove(ps)   # a heading style in a cell would print the value as a heading
    for piece in re.split(r'(\[[^\]]*\])', value):
        if not piece: continue
        run = par.add_run(piece)
        run.font.name = 'Calibri'; run.bold = bold
        run.font.size = docx.shared.Pt(11); run.font.color.rgb = docx.shared.RGBColor(0, 0, 0)
        if piece.startswith('['): run.font.highlight_color = WD_COLOR_INDEX.YELLOW

def fill_cell(cell, value):
    lines = value if isinstance(value, list) else [value]
    p0 = cell.paragraphs[0]
    for extra in cell.paragraphs[1:]: extra._p.getparent().remove(extra._p)
    put(p0, lines[0])
    for line in lines[1:]:
        p = copy.deepcopy(p0._p); p0._p.addnext(p); p0 = docx.text.paragraph.Paragraph(p, cell)
        put(p0, line)

tables = d.tables
cover, peer = tables[0], tables[1]
C = F['cover']
for row in cover.rows:
    label = row.cells[0].text.strip()
    for key, val in C.items():
        if label.replace('\t', '').startswith(key):
            fill_cell(row.cells[1], val)

P = F['peer_review']; names = P['members']; pct = P['contribution']
# numbered list "1. 2. ..." of parts completed
paras = [p for p in d.paragraphs if re.match(r'^\d\.\s*$', p.text.strip() + ' ') or re.match(r'^\d\.\t?$', p.text)]
for p, line in zip(paras, P['parts']):
    num = p.text.strip().rstrip('\t')
    put(p, f'{num}\t{line}')
hdr = peer.rows[0].cells
for j, n in enumerate(names, start=1):
    fill_cell(hdr[j], ['Contribution (%)', f'({n})'])
for i, n in enumerate(names, start=1):
    row = peer.rows[i].cells
    fill_cell(row[0], n)
    for j in range(1, len(names) + 1):
        fill_cell(row[j], f'{pct} (self)' if i == j else str(pct))
avg = next(r for r in peer.rows if r.cells[0].text.strip().startswith('Average')).cells
for j in range(1, len(names) + 1):
    fill_cell(avg[j], f'{pct}%')
# the peer review form starts on its own page, as in the brief
form = next(p for p in d.paragraphs if p.text.strip().startswith('PEER REVIEW FORM'))
form.paragraph_format.page_break_before = True
d.save(OUT)
print('cover sheet written:', os.path.relpath(OUT, ROOT))

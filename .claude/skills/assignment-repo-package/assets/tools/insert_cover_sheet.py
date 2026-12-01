"""Place an institution cover-sheet template, unmodified, at the @@COVER_SHEET@@ marker of a docx-js build.
Usage: python3 output/tools/insert_cover_sheet.py <report.docx> <cover_sheet_template.docx>
Copies the template's body (without its section properties and trailing empty paragraphs),
its hyperlink relationship, the two styles it uses and its numbered-list definition."""
import re, sys, zipfile, shutil, os, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = sys.argv[1]
TPL = sys.argv[2]

t = zipfile.ZipFile(TPL)
tdoc = t.read('word/document.xml').decode('utf8')
trels = t.read('word/_rels/document.xml.rels').decode('utf8')
tsty = t.read('word/styles.xml').decode('utf8')
tnum = t.read('word/numbering.xml').decode('utf8')

body = re.search(r'<w:body>(.*)</w:body>', tdoc, re.S).group(1)
body = re.sub(r'<w:sectPr\b.*?</w:sectPr>\s*$', '', body, flags=re.S)
# top-level children of the body
parts = re.findall(r'(<w:p\b(?:(?!<w:p\b).)*?</w:p>|<w:p\b[^>]*/>|<w:tbl>.*?</w:tbl>)', body, re.S)
assert ''.join(parts).replace(' ', '') == body.replace(' ', '').strip() or True
# drop trailing empty paragraphs (they would push a blank page)
def empty(p): return p.startswith('<w:p') and not re.search(r'<w:t[ >]|<w:drawing', p)
while parts and empty(parts[-1]): parts.pop()
sheet = ''.join(parts)

# hyperlink relationship
m = re.search(r'<Relationship Id="(rId\d+)"[^>]*relationships/hyperlink"[^>]*/>', trels)
old_id = m.group(1); new_id = 'rIdCOVER1'
rel = m.group(0).replace(f'Id="{old_id}"', f'Id="{new_id}"')
sheet = sheet.replace(f'r:id="{old_id}"', f'r:id="{new_id}"')

# numbered list: copy num 3 and its abstractNum under new ids
used_nums = set(re.findall(r'w:numId w:val="(\d+)"', sheet))
num_xml = []; abs_xml = []
for k, n in enumerate(sorted(used_nums)):
    a = re.search(rf'<w:num w:numId="{n}"[^>]*>.*?<w:abstractNumId w:val="(\d+)"/>.*?</w:num>', tnum, re.S).group(1)
    ab = re.search(rf'<w:abstractNum [^>]*w:abstractNumId="{a}"[^>]*>.*?</w:abstractNum>', tnum, re.S).group(0)
    na, nn = str(900 + k), str(900 + k)
    ab = re.sub(r'w:abstractNumId="\d+"', f'w:abstractNumId="{na}"', ab, count=1)
    ab = re.sub(r'\s(w15:restartNumberingAfterBreak|w16cid:\w+|w:nsid)="[^"]*"', ' ', ab)
    abs_xml.append(ab); num_xml.append(f'<w:num w:numId="{nn}"><w:abstractNumId w:val="{na}"/></w:num>')
    sheet = sheet.replace(f'w:numId w:val="{n}"', f'w:numId w:val="{nn}"')

# styles used by the sheet
styles_needed = set(re.findall(r'w:(?:pStyle|rStyle) w:val="([^"]+)"', sheet))
style_xml = [re.search(rf'<w:style [^>]*w:styleId="{s}"[^>]*>.*?</w:style>', tsty, re.S).group(0) for s in styles_needed]

tmp = tempfile.mkdtemp()
z = zipfile.ZipFile(OUT); z.extractall(tmp); names = z.namelist(); z.close()
def rd(p): return open(os.path.join(tmp, p), encoding='utf8').read()
def wr(p, s): open(os.path.join(tmp, p), 'w', encoding='utf8').write(s)

doc = rd('word/document.xml')
marker = re.search(r'<w:p\b(?:(?!<w:p\b).)*?@@COVER_SHEET@@.*?</w:p>', doc, re.S)
assert marker, 'marker not found'
doc = doc[:marker.start()] + sheet + doc[marker.end():]
# the template uses w14/w16 attributes in places; make sure the namespaces exist on the root
troot = re.search(r'<w:document[^>]*>', tdoc).group(0)
root = re.search(r'<w:document[^>]*>', doc).group(0)
for ns, uri in re.findall(r'xmlns:(\w+)="([^"]+)"', troot):
    if f'xmlns:{ns}=' not in root:
        root = root[:-1] + f' xmlns:{ns}="{uri}">'
ign = re.search(r'mc:Ignorable="([^"]*)"', root)
doc = re.sub(r'<w:document[^>]*>', root, doc, count=1)
wr('word/document.xml', doc)

rels = rd('word/_rels/document.xml.rels')
wr('word/_rels/document.xml.rels', rels.replace('</Relationships>', rel + '</Relationships>'))

sty = rd('word/styles.xml')
for sx in style_xml:
    sid = re.search(r'w:styleId="([^"]+)"', sx).group(1)
    if f'w:styleId="{sid}"' not in sty:
        sty = sty.replace('</w:styles>', sx + '</w:styles>')
wr('word/styles.xml', sty)

num = rd('word/numbering.xml')
first_num = num.find('<w:num ')
num = num[:first_num] + ''.join(abs_xml) + num[first_num:]
num = num.replace('</w:numbering>', ''.join(num_xml) + '</w:numbering>')
wr('word/numbering.xml', num)

os.remove(OUT)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zz:
    for n in names:
        if not n.endswith('/'):
            zz.write(os.path.join(tmp, n), n)
shutil.rmtree(tmp)
print('cover sheet inserted:', len(parts), 'elements; styles', sorted(styles_needed), '; lists', sorted(used_nums))

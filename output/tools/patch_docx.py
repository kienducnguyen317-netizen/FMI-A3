"""Apply text changes between two content files to a .docx the author has edited by hand,
without rebuilding it (keeps their table of contents and manual edits).
Usage: python3 output/tools/patch_docx.py <in.docx> <out.docx> <old_content.json> <new_content.json>
Make the JSON files with extract_content.py from the old and new drafts. Changed paragraphs and notes are
matched by their full text and rewritten with the paragraph's own formatting. Table changes are not
patched automatically: the script lists them so they can be made by hand or with a targeted edit."""
import json, re, sys, zipfile, os, shutil, tempfile, copy, html
SRC, OUT, C25, C26 = sys.argv[1:5]
a = json.load(open(C25))['blocks']; b = json.load(open(C26))['blocks']
tmp = tempfile.mkdtemp(); z = zipfile.ZipFile(SRC); z.extractall(tmp); names = z.namelist(); z.close()
P = os.path.join(tmp, 'word/document.xml'); doc = open(P, encoding='utf8').read()

def ptext(p): return html.unescape(''.join(re.findall(r'<w:t(?:\s[^>]*)?>([^<]*)</w:t>', p)))
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def run_rpr(p, bold):
    for r in re.findall(r'<w:r>.*?</w:r>|<w:r [^>]*>.*?</w:r>', p, re.S):
        if '<w:t' not in r: continue
        rpr = re.search(r'<w:rPr>.*?</w:rPr>', r, re.S); rpr = rpr.group(0) if rpr else ''
        isb = bool(re.search(r'<w:b/>|<w:b w:val="(1|true)"/>', rpr))
        if isb == bold: return rpr
    return None
def rebuild(p, runs):
    ppr = re.search(r'<w:pPr>.*?</w:pPr>', p, re.S); ppr = ppr.group(0) if ppr else ''
    normal = run_rpr(p, False); boldr = run_rpr(p, True)
    if normal is None: normal = re.sub(r'<w:b/>', '', boldr or '')
    if boldr is None: boldr = normal.replace('<w:rPr>', '<w:rPr><w:b/>', 1) if normal else '<w:rPr><w:b/></w:rPr>'
    out = []
    for r in runs:
        rp = boldr if r.get('b') else normal
        if r.get('i') and '<w:i/>' not in rp: rp = (rp or '<w:rPr></w:rPr>').replace('</w:rPr>', '<w:i/></w:rPr>')
        out.append(f'<w:r>{rp}<w:t xml:space="preserve">{esc(r["t"])}</w:t></w:r>')
    head = re.match(r'<w:p\b[^>]*>', p).group(0)
    return head + ppr + ''.join(out) + '</w:p>'

paras = list(re.finditer(r'<w:p\b[^>]*>(?:(?!<w:p\b).)*?</w:p>', doc, re.S))
changes = []
for x, y in zip(a, b):
    if x == y or x['type'] not in ('p', 'note'): continue
    old = ''.join(r['t'] for r in x['runs'])
    hits = [m for m in paras if ptext(m.group(0)) == old]
    assert len(hits) == 1, ('paragraph not found uniquely', old[:60], len(hits))
    changes.append((hits[0].start(), hits[0].end(), rebuild(hits[0].group(0), y['runs'])))
for s, e, new in sorted(changes, reverse=True): doc = doc[:s] + new + doc[e:]

tables_changed = sum(1 for x, y in zip(a, b) if x != y and x['type'] == 'table')
if tables_changed: print('tables changed (not patched):', tables_changed)
open(P, 'w', encoding='utf8').write(doc)
if os.path.exists(OUT): os.remove(OUT)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zz:
    for n in names:
        if not n.endswith('/'): zz.write(os.path.join(tmp, n), n)
shutil.rmtree(tmp); print('paragraphs changed:', len(changes))

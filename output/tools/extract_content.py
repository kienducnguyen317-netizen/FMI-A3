"""Turn a final Markdown draft into report_content.json (structured blocks) beside this script.
Usage: python3 output/tools/extract_content.py draft/<file>.md [--start "Abbreviations"]
The docx builder (build_docx.js) reads only the JSON, never the Markdown."""
import re, json, sys, os
SRC = sys.argv[1]
START = sys.argv[sys.argv.index('--start') + 1] if '--start' in sys.argv else 'Abbreviations'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'report_content.json')
L = open(SRC, encoding='utf-8').read().split('\n')
start = next((i for i, l in enumerate(L) if l.startswith('## ' + START)), None)
if start is None: start = next(i for i, l in enumerate(L) if l.startswith('## '))

def runs(s):
    out = []
    for m in re.finditer(r'\*\*(.+?)\*\*|\*(.+?)\*|`(.+?)`|([^*`]+)', s):
        b, i, c, t = m.groups()
        if b is not None: out.append({'t': b, 'b': True})
        elif i is not None: out.append({'t': i, 'i': True})
        elif c is not None: out.append({'t': c})
        else: out.append({'t': t})
    return out

blocks = []; i = start
while i < len(L):
    s = L[i].strip()
    if L[i].startswith('## '):
        blocks.append({'type': 'h1', 'text': L[i][3:].strip()})
    elif L[i].startswith('### '):
        blocks.append({'type': 'h2', 'text': L[i][4:].strip()})
    elif not s or s.startswith('!['):
        pass  # blank line, or a Markdown image preview (the figure itself comes from its [Insert] caption)
    elif s.startswith('|'):
        rows = []
        while i < len(L) and L[i].strip().startswith('|'):
            r = L[i].strip()
            if not re.fullmatch(r'[|\-: ]+', r):
                rows.append([runs(c.strip()) for c in r.strip('|').split('|')])
            i += 1
        blocks.append({'type': 'table', 'header': rows[0], 'rows': rows[1:]})
        continue
    elif re.match(r'\*\*(Appendix )?Table ', s):
        blocks.append({'type': 'caption', 'text': s.replace('**', '')})
    elif re.match(r'\*\*(Appendix )?Figure ', s) and '[Insert `' in s:
        m = re.search(r'\[Insert `([^`]+)`\]', s)
        cap = re.sub(r'\s*\[Insert `[^`]+`\]', '', s)
        blocks.append({'type': 'figure', 'path': m.group(1), 'caption': runs(cap)})
    elif s.startswith('*') and not s.startswith('**'):
        blocks.append({'type': 'note', 'runs': runs(s[1:-1] if s.endswith('*') else s[1:])})
    else:
        blocks.append({'type': 'p', 'runs': runs(s)})
    i += 1
json.dump({'source': SRC, 'blocks': blocks}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(blocks), 'blocks')

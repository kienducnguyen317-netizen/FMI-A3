"""Scaffold an assignment repository from the package templates.

Usage:
  python3 scaffold.py --target <repo-dir> --facts facts.json [--force]

facts.json keys (missing keys are left as [TO FILL: KEY] in the files):
  ASSIGNMENT, TITLE, COURSE_CODE, COURSE_NAME, AUTHOR, STUDENT_ID, INSTITUTION,
  WEIGHT, INDIVIDUAL_OR_GROUP, DUE, WORD_LIMIT, WORD_CEILING, WORD_RULE,
  REFERENCING, DELIVERABLES, SUBMISSION_ATTEMPTS, PAGE_SIZE, DECISION_MAKER
Optional switches in facts.json:
  WORKBOOK     true (default) if an Excel workbook holds the numbers; false to use docs/<A>_evidence_log.md instead
  AI_REQUIRED  true if the brief requires the author to use AI tools (adds ai-evidence/ and its integrity rules)
  LAYOUT       folder renames for an existing repository, e.g. {"docs": "plan", "output": "outputs", "sources": "source"};
               applied to every created path and to the folder names inside the rendered templates
PAGE_SIZE defaults to A4, which overrides the US Letter in report-instructions formatting.md.
Existing files are never overwritten unless --force is given.
"""
import argparse, datetime, json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, '..', 'assets', 'templates')
TOOLS = os.path.join(HERE, '..', 'assets', 'tools')
FOLDERS = ['brief', 'docs', 'sources', 'data/screenshots', 'data/fetched', 'data/cover',
           'draft', 'output/tools', 'output/submission']
KEEP = {
    'brief': 'Brief, rubric, addenda, cover-sheet template, course notes. Read-only.',
    'sources': 'One plain-text extract per source used (.txt), with the PDF beside it as the record. Evaluate sources only from these files.',
    'data/screenshots': 'Screenshots of data pages, with URL and capture time visible.',
    'data/fetched': 'Files the author downloads (reports, data, pages Claude could not open).',
    'data/cover': 'Designed cover image (PNG), if any.',
    'output/submission': 'Only the files to upload, named as the course requires.',
}

NUMBERS = {
    True: dict(
        NUMBERS_SOURCE='the filled workbook in `output/` is the single source of every number (formulas only); figures from outside it (official statistics, market data) get a row in `docs/{A}_evidence_log.md`.',
        NUMBERS_SHORT='workbook in `output/`',
        NUMBERS_STAGE='Fill the workbook template from data/ into output/, formulas only, then recalculate and list every computed value. Log any figure from outside the workbook in docs/{A}_evidence_log.md.'),
    False: dict(
        NUMBERS_SOURCE='`docs/{A}_evidence_log.md`: every number in the report has a row there (value, primary source and file, date, VERIFIED / REPORTED / DERIVED). A number without a row does not go in the report. Data files stay as downloaded, with a provenance note.',
        NUMBERS_SHORT='`docs/{A}_evidence_log.md`',
        NUMBERS_STAGE='Collect the data into data/ (originals untouched, provenance recorded), compute figures with scripts, and give every number a row in docs/{A}_evidence_log.md with its primary source.'),
}
AI_RULES = '''- **AI evidence (the brief requires AI use).** The author runs the AI tools and saves prompts, transcripts and screenshots in `ai-evidence/`. Claude never writes, paraphrases, tidies or reconstructs a prompt, transcript, screenshot, output or reflection experience; it structures, compares and checks what the author supplies, and marks gaps `[EVIDENCE NEEDED]`. Any reflection section is drafted only from `ai-evidence/reflection-notes.md` and the logs, in the first person, and only there.
- **Declare Claude's own use.** Claude Code is an AI tool used on this assignment: the AI-use statement names it and every purpose it served, and the author confirms the unit permits it.
'''


OPTIONAL = {'AI_RULES'}  # may render as empty


def render(text, facts):
    def sub(m):
        k = m.group(1)
        if k in OPTIONAL and k in facts:
            return str(facts[k])
        return str(facts[k]) if k in facts and str(facts[k]).strip() else f'[TO FILL: {k}]'
    return re.sub(r'\{\{([A-Z_]+)\}\}', sub, text)


def relayout(text, layout):
    """Rename folder references such as `docs/` or output/ inside a rendered template."""
    for old, new in sorted(layout.items(), key=lambda kv: -len(kv[0])):
        text = re.sub(r'(?<![\w/.-])' + re.escape(old) + r'/', new + '/', text)
    return text


def mapped(path, layout):
    parts = path.split('/')
    if parts[0] in layout:
        parts[0] = layout[parts[0]]
    return '/'.join(parts)


def write(path, text, force, made):
    if os.path.exists(path) and not force:
        made.append(('kept', path)); return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(text); made.append(('wrote', path))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--target', required=True)
    ap.add_argument('--facts', required=True)
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()
    facts = json.load(open(a.facts, encoding='utf-8'))
    facts.setdefault('TODAY', datetime.date.today().strftime('%d %B %Y').lstrip('0'))
    facts.setdefault('PAGE_SIZE', 'A4')
    A = facts.get('ASSIGNMENT', 'ASM')
    workbook = bool(facts.get('WORKBOOK', True))
    ai = bool(facts.get('AI_REQUIRED', False))
    layout = facts.get('LAYOUT', {}) or {}
    for k, v in NUMBERS[workbook].items():
        facts.setdefault(k, v.replace('{A}', A))
    facts['AI_RULES'] = AI_RULES if ai else ''

    root = os.path.abspath(a.target); made = []
    for f in FOLDERS:
        os.makedirs(os.path.join(root, mapped(f, layout)), exist_ok=True)
    for f, note in KEEP.items():
        write(os.path.join(root, mapped(f, layout), 'README.md'), note.replace('<ASSIGNMENT>', A) + '\n', a.force, made)
    plan = {
        'CLAUDE.md': 'CLAUDE.md', 'SETUP.md': 'SETUP.md', 'STATUS.md': 'STATUS.md', 'gitignore': '.gitignore',
        'docs/WORKFLOW.md': 'docs/WORKFLOW.md',
        'docs/report_plan.md': f'docs/{A}_report_plan.md',
        'docs/research_return.md': f'docs/{A}_research_return.md',
        'docs/fetch_list.md': 'docs/fetch_list.md',
        'docs/decisions_log.md': 'docs/decisions_log.md',
        'docs/evidence_log.md': f'docs/{A}_evidence_log.md',
        'draft/README.md': 'draft/README.md',
        'draft/notes.md': f'draft/{A}_notes.md',
        'draft/trimming_guide.md': f'draft/{A}_trimming_guide.md',
        'output/submission_checklist.md': 'output/submission_checklist.md',
    }
    if ai:
        for dp, _, fs in os.walk(os.path.join(TPL, 'ai-evidence')):
            for fn in fs:
                rel = os.path.relpath(os.path.join(dp, fn), TPL).replace(os.sep, '/')
                plan[rel] = rel
    for src, dst in plan.items():
        text = render(open(os.path.join(TPL, src), encoding='utf-8').read(), facts)
        if layout:
            text = relayout(text, layout)
        write(os.path.join(root, mapped(dst, layout)), text, a.force, made)
    tools_dir = os.path.join(root, mapped('output/tools', layout))
    for t in sorted(os.listdir(TOOLS)):
        dst = os.path.join(tools_dir, t)
        if os.path.exists(dst) and not a.force:
            made.append(('kept', dst)); continue
        shutil.copy(os.path.join(TOOLS, t), dst); made.append(('wrote', dst))
    cfg = os.path.join(tools_dir, 'build_config.json')
    c = json.load(open(cfg)); c.update({'page_size': facts['PAGE_SIZE'], 'author': facts.get('AUTHOR', ''), 'title': facts.get('TITLE', '')})
    json.dump(c, open(cfg, 'w'), indent=2)
    todo = sorted({m for _, p in made if p.endswith('.md') for m in re.findall(r'\[TO FILL: ([^\]]+)\]', open(p, encoding='utf-8').read())})
    for s, p in made: print(f'{s:5s} {os.path.relpath(p, root)}')
    print('\nStill to fill:', '; '.join(todo) if todo else 'nothing')
    print('Check after uploading through GitHub\'s web page: .gitignore (and .claude/ if used) are present; the web upload can drop dot-files.')


if __name__ == '__main__':
    main()

# {{ASSIGNMENT}} {{TITLE}}: project instructions

Author: {{AUTHOR}} ({{STUDENT_ID}}). Course: {{COURSE_CODE}} {{COURSE_NAME}} ({{INSTITUTION}}). {{INDIVIDUAL_OR_GROUP}}, {{WEIGHT}}. Due {{DUE}}. Submission: {{DELIVERABLES}}; {{SUBMISSION_ATTEMPTS}} attempt(s).

Keep this file short and stable: rules, locked facts and pointers. **Where the work stands lives in `STATUS.md` and `draft/{{ASSIGNMENT}}_notes.md`, not here**, because every session loads this file whole and a dated log here grows into thousands of words.

## Read first, every session
1. `STATUS.md`: current stage, current draft version and its word count, what the author must supply next.
2. `draft/{{ASSIGNMENT}}_notes.md`: the running note between versions (what changed in each version, open items carried forward).
3. `SETUP.md`: the cloud environment (which sites work, which fail) and how files reach the repository.

## Sources of truth (in priority order)
1. `brief/`: the brief, rubric and any addenda, plus course notes (search notes, do not read them whole). The brief and rubric override everything else.
2. `docs/{{ASSIGNMENT}}_report_plan.md`: the locked plan (basic-question answer sheet, word budget, section plan, source plan, genre model). Do not re-decide a locked answer unless new evidence shows it is wrong; if so, update the plan and say so.
3. `docs/{{ASSIGNMENT}}_research_return.md`: verified findings, page references and the reference list. Cite only sources listed there. Never invent a source, figure, page or DOI; insert `[EVIDENCE NEEDED: ...]` instead.
4. `sources/`: one plain-text extract per source (keep the PDF beside it as the record). Evaluate a source only from what these files contain.
5. **Numbers:** {{NUMBERS_SOURCE}}
6. `docs/fetch_list.md`: sources that could not be fetched; the author retrieves and uploads them.
7. `docs/decisions_log.md`: every decision the author made, with the date, the options and the reason. Check it before asking a question that may already be answered.

## Skill and pipeline
Load the `report-instructions` skill at the start of every report task and apply it throughout. Pipeline: report-planner → exemplar review (R31) → first-draft → cite-audit → refine Phase A (critique loop) → refine Phase B (trim, compliance check) → build → submit (stages and prompts in `docs/WORKFLOW.md`). report-instructions wins over the workflow skills where they conflict, unless the brief or rubric says otherwise.

## Locked facts (one value everywhere)
- (Fill as the plan locks answers: client and decision-maker ({{DECISION_MAKER}}), data and collection dates, key figures with their source row or workbook cell, the recommendation and its conditions, citation keys, table and figure numbering. Change a locked fact only on new evidence, and update the plan and the evidence source in the same commit.)

## Constraints
- **Word count:** {{WORD_LIMIT}} words, hard ceiling {{WORD_CEILING}}. {{WORD_RULE}} Report the count after every draft or edit, counted that way (`python3 output/tools/wordcount.py draft/<file>.md --start "<first counted heading>" --end References`), and confirm it in the built .docx.
- Referencing: {{REFERENCING}}. [TO FILL: in-text form decisions, e.g. year only, no page numbers unless quoting.]
- Tables hold facts only; all reasoning stays in counted prose.
- Workbook (if any): every calculated cell is a formula referencing cells; no typed results.
- [TO FILL: scope exclusions and any other rule in the brief.]
{{AI_RULES}}
## Build (Word)
- **Page size: {{PAGE_SIZE}}.** This overrides the page size in the report-instructions `formatting.md` (US Letter); everything else in `formatting.md` applies unless the brief differs.
- [TO FILL: order of the .docx (cover image, institution cover sheet, table of contents, abbreviations and glossary, report, references, appendices), heading numbering, table font and border rules.]
- Build with `output/tools/` (see `docs/WORKFLOW.md`, Stage 9). **Once the author edits the .docx by hand, stop rebuilding:** keep their file in `output/` and carry later text changes into it with `patch_docx.py`; rebuilding would erase their edits.

## Cover page
[TO FILL: the cover-sheet template in `brief/`, the fields to fill and the fields the student fills (name, number, teacher, group, dates, word count, AI use statement).]

## Report voice
Formal academic register, third person, no contractions, plain formal vocabulary, no filler transitions, no reflexive hedging, no em-dashes or fragments, connected prose paragraphs. State findings directly and flag genuine uncertainty plainly. Name every comparator. [TO FILL: genre and reader, e.g. "advisory report to the decision-maker, not coursework: no references to the course or assessment outside the cover sheet".]

## Chat voice
Direct and concise. No preamble.

## Working rules
- **Drafts:** write in Markdown as `draft/{{ASSIGNMENT}}_draft_vN.md`. **Create a new version only for a big change:** the first draft, a trim, applying a critique, a major restructure of the body or appendices, or a change of similar scale. Small wording changes, typos and single-figure or citation fixes are edited into the latest version, noted in one line in `draft/{{ASSIGNMENT}}_notes.md` and committed. Earlier versions are never edited. File names for audits, critiques, Stage 2 records and trims are in `draft/README.md`; add each new version to its version log and a section to the notes.
- **Trimming guide:** while drafting and refining, record in `draft/{{ASSIGNMENT}}_trimming_guide.md` every important analysis, discussion, piece of evidence and point that should survive the trim to the word limit, ranked (1 = most important). Keep it current with each new version. When the word count cannot hold everything, higher-ranked points stay in the body and lower-ranked points are compressed, moved or cut first. Read it before any trim.
- **State:** after every stage or decision, update `STATUS.md` (current state) and record decisions in `docs/decisions_log.md`. Do not add dated state entries to this file.
- Never overwrite files in `brief/` or `data/`; write edited copies alongside or in `output/`.
- Cloud session: at the end of every stage, commit with a clear message and push to the session branch. Merge to `main` only when the author asks.
- If the plan or a locked fact changes, update `docs/{{ASSIGNMENT}}_report_plan.md` and this file in the same commit, and tell the author.
- Before finishing any draft: run the consistency pass (every key number matches its source row or workbook cell and the plan), check every in-text citation against the reference list both ways, and report the word count.
- A source that cannot be fetched goes on `docs/fetch_list.md`; do not replace it with a lower-ranked source unless neither Claude nor the author can obtain it.

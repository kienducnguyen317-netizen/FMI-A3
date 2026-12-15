# Repository layout: what goes where, and why

| Folder or file | Holds | Rule | Why |
|---|---|---|---|
| `CLAUDE.md` | Rules, sources of truth, locked facts, constraints, build, voice, working rules | Short and stable. No dated state entries. | Every session loads it whole; a growing log buries the rules and the current state. |
| `STATUS.md` | The current snapshot: stage, current draft version and word count, what the author must supply next | Rewritten at the end of every stage. | One place to see where things stand. |
| `SETUP.md` | Repository setup, the dot-file check after a web upload, the cloud environment and which hosts work | Updated when the environment changes. | Saves every session from re-testing blocked sites. |
| `brief/` | Brief, rubric, addenda (for example a word-count update), cover-sheet template, course notes | Read-only. Edited copies go to `output/`. | The brief and rubric override everything; keeping them untouched means every session reads the same requirements. |
| `docs/` | `WORKFLOW.md`, the report plan, the research return, the evidence log, the decisions log, `fetch_list.md` | The plan is locked once approved; change it only on new evidence and say so. | The plan holds the basic-question answers (the Credit floor); the research return holds verified findings and the reference list; the evidence log ties every number to its source; the decisions log records who decided what and why. |
| `sources/` | One plain-text `.txt` extract per source, with the PDF beside it | Evaluate a source only from what its file contains. | Stops evaluations of papers nobody read; plain text lets any session search and quote without PDF tools. |
| `data/` | Raw data, the workbook template, `screenshots/`, `fetched/` (files the author downloads), `cover/` | Read-only once added; record source, URL, retrieval date, units and dropped rows for each file. | Raw evidence must stay as collected; dates and times in it are facts the report quotes. |
| `draft/` | `README.md` (file names and version log), `<A>_notes.md` (running note), `<A>_draft_v1.md`, `_v2.md`, …; `<A>_trimming_guide.md`; cite-audits, critiques, Stage 2 records, trims | A new version only for a big change; small edits go into the latest one. Earlier versions are never edited. Each refine step names the version it read and the one it produced. | Any cut can be compared with the previous version (lost arguments, blurred wording), and any version can be restored. |
| `ai-evidence/` | Only when the brief requires AI use: the author's prompts, transcripts, screenshots, comparison, validation log, reflection notes | Only the author produces these; Claude structures and checks them. | AI interactions are assessed evidence; a reconstructed transcript is misconduct. |
| `output/` | Filled workbook, built .docx, `tools/`, `submission/`, `submission_checklist.md` | `submission/` holds only the files to upload, named as the course requires. | One place for deliverables; the checklist records what was verified and what the author must still do by hand. |

## Naming

- Drafts: `<A>_draft_vN.md`; running note: `<A>_notes.md`; trimming guide: `<A>_trimming_guide.md`; cite-audits: `<A>_cite_audit_vN.md`; critiques: `<A>_refine_cN_critique.md`; Stage 2 records: `<A>_refine_cN_stage2.md`; trims: `<A>_refine_vN_trim.md`.
- Built reports: `<A>_report_vN.docx` (N matches the draft).
- Submission files: the course's naming rule if it has one (for example `<COURSE_CODE>_Assignment 1_<AUTHOR>_<STUDENT_ID>.docx`).

## Page size

A4 by default. This overrides the US Letter in the report-instructions `formatting.md`; every other formatting rule there still applies unless the brief differs. Record the choice in `docs/decisions_log.md`.

## Existing repositories

A repository that already has its own folder names (for example `plan/` for `docs/`, `outputs/` for `output/`) keeps them: pass the mapping in `LAYOUT` so the templates point at the real folders. Renaming folders would break the repository's scripts, commands and links.

## Git

Work on the session branch; commit and push at the end of every stage with a message that says what changed. Merge to `main` only when the author asks. Never commit secrets. After uploading through GitHub's web page, check that dot-files (`.gitignore`, `.claude/`) arrived.

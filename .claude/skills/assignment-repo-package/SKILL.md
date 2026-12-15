---
name: assignment-repo-package
description: "Set up a university assignment repository for Claude Code cloud sessions: standard folders (brief, docs, sources, data, draft, output), a short CLAUDE.md (sources of truth, locked facts, rules), STATUS.md and a running draft note, decisions and evidence logs, optional AI-evidence folder, SETUP.md with environment and upload checks, a workflow guide, plan, fetch-list and checklist templates, a word counter and Word build and patch tools (A4 by default). Use whenever the user starts a new assignment, report, essay or case study and wants a repo, project folder, starter package, CLAUDE.md or workflow, says 'set up the repo for ASM2', 'make the package like last time' or 'new assignment, same structure', or uploads a new brief and rubric to get organised, even without saying 'repo'. Also use it to bring an existing assignment repository up to this standard."
---

# Assignment repo package

Builds a ready-to-use repository for one assignment, modelled on two projects that ran from brief to submission in Claude Code cloud sessions (a deposit-rate audit with an Excel workbook, and an FX market analysis built from official data with required AI use). The point of the package is that every session, however fresh, starts from the same rules, files and numbers: CLAUDE.md tells it what is true and how to work, STATUS.md and the draft note tell it where the work stands, and the workflow guide tells the author what to type at each stage.

This skill only sets up the repository. The writing itself follows the author's report skills (report-instructions, report-planner, first-draft, cite-audit, refine); the package wires them in.

## 1. Collect the assignment facts

Read whatever the user has supplied first (brief, rubric, cover-sheet template, course notes, workbook template). Take every fact you can from those files and ask only for what is missing. The facts the templates need:

| Key | Example | Where it usually comes from |
|---|---|---|
| `COURSE_CODE`, `COURSE_NAME` | BAFI3182, Financial Markets and Institutions | brief |
| `ASSIGNMENT` (short id) and `TITLE` | ASM1; Unveiling Insights into Local Financial Markets | brief |
| `AUTHOR`, `STUDENT_ID` | Nguyen Duc Kien, S4144679 | user |
| `INSTITUTION` | RMIT Vietnam | user |
| `WEIGHT`, `INDIVIDUAL_OR_GROUP` | 10%, individual | brief |
| `DUE` | Friday 27 November 2026, 11:59 PM ICT | brief |
| `WORD_LIMIT`, `WORD_CEILING`, `WORD_RULE` | 750; 825; what counts and what does not | brief or addendum |
| `REFERENCING` | RMIT Harvard | brief |
| `DELIVERABLES` | Word report (.docx) and Excel workbook (.xlsx) via Turnitin | brief |
| `SUBMISSION_ATTEMPTS` | 2 | brief |
| `PAGE_SIZE` | **A4 (default)** | the author's standing choice; overrides the US Letter in report-instructions `formatting.md` |
| `DECISION_MAKER` | the client's Finance Manager | brief (who the report advises) |
| `WORKBOOK` | true / false | brief: does an Excel workbook hold the numbers? If false, the evidence log does |
| `AI_REQUIRED` | true / false | brief: must the author use AI tools (for example "use at least two generative AI tools")? |
| `LAYOUT` (optional) | `{"docs": "plan", "output": "outputs"}` | only when tidying an existing repository whose folder names differ |

If the word rule is unclear (do tables, captions or a glossary count?), ask: it changes the whole word budget. Record every answer in CLAUDE.md (facts) or `docs/decisions_log.md` (decisions) so no later session has to ask again.

## 2. Scaffold the repository

Write the facts to a JSON file, then run the scaffold script. It creates the folders and renders every template; it never overwrites an existing file unless `--force` is given.

```bash
python3 <skill-dir>/scripts/scaffold.py --target <repo-dir> --facts facts.json
```

Layout created (see `references/layout.md` for what goes where and why):

```
<repo>/
  CLAUDE.md          rules, locked facts, pointers: short and stable
  STATUS.md          where the work stands (current stage, version, word count, author to-do)
  SETUP.md           one-time setup: repository, dot-file check, cloud environment and its hosts
  .gitignore
  brief/             brief, rubric, addenda, cover-sheet template, course notes (read-only)
  docs/              WORKFLOW.md, <A>_report_plan.md, <A>_research_return.md, <A>_evidence_log.md,
                     decisions_log.md, fetch_list.md
  sources/           one plain-text extract per source (.txt), PDF beside it
  data/              raw data, templates, screenshots/, fetched/, cover/ (read-only once added)
  draft/             README.md (naming + version log), <A>_notes.md (running note), <A>_draft_vN.md,
                     <A>_trimming_guide.md (ranked points to keep), cite-audits, refine critiques, Stage 2 records, trim records
  ai-evidence/       only if AI_REQUIRED: prompts/, transcripts/, screenshots/, comparison, validation log,
                     reflection notes (the author's own)
  output/            filled workbook, built .docx, tools/, submission/, submission_checklist.md
```

Then copy the user's supplied files into `brief/` and `data/` with clear names, and fill the CLAUDE.md sections the template leaves as `[TO FILL: ...]` from the brief (deliverables, cover-page fields, constraints).

**Existing repository.** To bring an existing repository up to this standard, pass its folder names in `LAYOUT` so the templates point at its real paths, run without `--force` (nothing existing is overwritten), and merge by hand anything the scaffold reports as `kept`. Do not rename an existing repository's folders to match the package: its scripts and commands depend on them.

## 3. Tailor CLAUDE.md, and keep it short

The template holds the rules that proved their worth: sources of truth in priority order, never inventing a source or figure, one value per key number, a new numbered draft only for big changes (small edits go into the latest one), a ranked trimming guide kept while drafting, a word count after every edit counted the brief's way, workbook cells as formulas only, never overwriting `brief/` or `data/`, patching (not rebuilding) a .docx the author has edited, and commit and push at the end of every stage. Keep those; add the assignment-specific parts:

- **Locked facts**: leave the section with its heading and the instruction; it fills up as the plan locks answers (client, data dates, key figures with their source row or cell, the recommendation, citation keys, numbering).
- **Constraints**: the word rule exactly as the brief states it, deliverables, file types, referencing style, scope exclusions.
- **Build**: page size (A4 unless the author says otherwise), cover order, table formatting rules, heading numbering.
- **Voice**: point to the report-instructions skill and add any brief-specific register (for example "advisory report to the Finance Manager, not coursework").

**Do not put the dated state log in CLAUDE.md.** Every session loads CLAUDE.md whole; in the first project the "Current state" log grew to about 5,000 words of "Previous:" entries, and the current state became hard to find. State goes in `STATUS.md` (the current snapshot) and `draft/<A>_notes.md` (a section per version: what changed, word count by section, open items). Decisions go in `docs/decisions_log.md`. CLAUDE.md only points to them.

## 4. Explain the workflow

`docs/WORKFLOW.md` is the author's guide: the stages, what to type in each session, what each stage hands to the next, and the checks before moving on. Two points the author's skills insist on and the guide follows: **cite-audit only verifies** (its actions go to refine), and **refine runs in two phases**: Phase A is a critique loop that stops after every critique for the author's decisions and never trims; Phase B (trim, then compliance check) starts only when the author says so. Read `references/workflow-guide.md` for the reasoning behind each stage if the user asks why, or wants to change the order. Summarise the stages for the user in a few lines when the package is ready.

## 5. Set up the cloud environment

The Default cloud environment blocks most sites. In the first session, propose a personal environment for the repository that allows the official hosts the assignment needs (central bank, statistics office, regulator, data portals, journal hosts), then test each host and record the result in `SETUP.md`. Expect some to fail even when allowed: data portals often time out for cloud IP addresses, and many publishers and intergovernmental sites refuse automated requests (HTTP 403). Those items go on `docs/fetch_list.md` for the author; they are never replaced by a weaker source. Look for an official mirror before asking the author (for example a central bank's own release page for a series a data portal will not serve).

## 6. Tools in the package

`scripts/scaffold.py` copies these into `<repo>/output/tools/`:

| Tool | Use |
|---|---|
| `wordcount.py` | Counts a Markdown draft the brief's way, per section: headings at any level, prose, table cells, captions, notes and image captions; strips HTML comments and draft banners; leaves out excluded sections (abbreviations, glossary, contents, appendices, references). `--start`, `--end`, `--exclude`, `--no-tables`, `--no-captions` follow the brief's rule. |
| `extract_content.py` | Turns a final Markdown draft into `report_content.json` (structured blocks), so the docx-js build never parses Markdown. |
| `build_docx.js` | Builds the .docx from scratch with docx-js and native Word tables; reads `build_config.json` (page size, A4 by default; cover image; which headings start a page; which appendix table goes landscape). Edit `new_page_headings` to the report's real headings. |
| `insert_cover_sheet.py` | Places an institution cover-sheet template, unmodified, at the marker the builder leaves. |
| `patch_docx.py` | Applies paragraph-level text changes to a hand-edited .docx built with `build_docx.js` (compares two `report_content.json` files). |
| `patch_docx_md.py` | The same for a report built straight from Markdown (for example with pandoc): compares two draft versions and rewrites the matching paragraphs; lists anything it cannot place for a manual edit. |

Once the author edits the built .docx by hand, stop rebuilding: patch it instead, or their edits are lost.

## 7. Deliver

Commit the scaffold on the session branch and push. If the user wants to upload the package to a new GitHub repository themselves, zip the repository folder and send it, and remind them that GitHub's web upload can drop dot-files (`.gitignore`, `.claude/`), so they should check those after uploading. Tell the user: what was created, which `[TO FILL]` items remain, the hosts the environment needs, and the first prompt to type (usually the planning stage in `docs/WORKFLOW.md`).

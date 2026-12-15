# Workflow guide: the stages and the reasons for them

Each stage runs in its own session where possible. A fresh session re-reads CLAUDE.md, STATUS.md and the draft note, so it starts from the same rules and numbers; long single chats drift (a long session works if every stage ends with a commit and a STATUS update).

| # | Stage | Skill | Produces | Hand-off check |
|---|---|---|---|---|
| 0 | Set up | assignment-repo-package | Repo, CLAUDE.md, STATUS.md, SETUP.md, templates, cloud environment | Every `[TO FILL]` resolved or listed; hosts tested and recorded |
| 1 | Plan | report-planner + report-instructions | `docs/<A>_report_plan.md`: requirement checklist, basic-question answer sheet, thesis, decision-maker, section plan, word budget, source plan | Every basic question has a direct answer and a place in the outline |
| 2 | Research | report-instructions (source rules) | `docs/<A>_research_return.md`, `sources/*.txt`, `docs/fetch_list.md` | Every source in the plan is read or on the fetch list; nothing cited unread |
| 3 | Exemplar review | report-instructions (R31) | Genre model and plan revisions (in the plan) | Plan still meets the brief and the budget |
| 4 | Numbers | xlsx, or data scripts | Filled workbook in `output/` (formulas only), and/or `docs/<A>_evidence_log.md` with a row per number | 0 formula errors; every number has a source row or cell |
| 5 | First draft | first-draft | `draft/<A>_draft_v1.md`; `draft/<A>_notes.md` and `draft/<A>_trimming_guide.md` started; version log row | Every basic answer stated; word count reported |
| 6 | Cite audit | cite-audit | `draft/<A>_cite_audit_vN.md` | Every citation has a verdict; list and text match both ways. The audit does not change the draft |
| 7 | Refine, Phase A | refine (Stages 1 and 2) | Critique per cycle (stop for the author), then the next version with a Stage 2 record; no trimming | A critique finds no rubric, logic or evidence issue, or the author ends the loop |
| 8 | Refine, Phase B | refine (Stages 3 and 4) | Trim record with the R33 compression check; compliance checklist | Within the word limit; no argument lost or blurred; checklist passed |
| 9 | Build | output/tools | `output/<A>_report_vN.docx` (A4 unless decided otherwise) | Validates; renders; word count from the .docx; every number matches its source |
| 10 | Submit | (checklist) | `output/submission/`, `output/submission_checklist.md` | Cover fields, AI statement, TOC page numbers, file names, all deliverables present |

## Why this order

- **Plan before writing.** The basic answers fix the pass mark before any depth is added; later stages deepen them instead of re-deciding them.
- **Research before drafting.** Drafts cite only verified sources. A source that cannot be fetched goes on the fetch list for the author, rather than being replaced with a weaker one.
- **Numbers before the draft.** The workbook or the evidence log is the single source of every number; the draft quotes it, never the reverse. In the FX project, checking research figures against primary sources at this stage caught a misdated move, press figures absent from the official documents, and a sign error, before any of them reached the draft.
- **Cite audit before refine, and separate from it.** Refining polishes arguments; it should polish ones whose evidence holds. The audit reports; refine fixes.
- **Phase A before Phase B.** Trimming an argument that is still wrong wastes the trim. Phase A stops after each critique because the critique is the author's checklist to accept, reject or change.
- **Build last.** Once the author edits the .docx by hand, patch it rather than rebuild it.

## Rules that save time

- Report the word count, counted the brief's way, after every edit; aim a little under the ceiling because Word's count runs slightly higher than a script's.
- Rank the points worth keeping while drafting, when their value is clearest; the trim then cuts from the bottom of the trimming guide.
- After any cut or compression, compare with the previous version for lost arguments and blurred wording before reporting the count.
- When a figure changes, update its source (workbook or evidence log) first, then every place the figure appears (body, tables, appendices, CLAUDE.md locked facts, plan).
- Keep the AI use statement accurate: name every tool (including Claude Code) and every purpose it served.
- Record each author decision in `docs/decisions_log.md` the moment it is made.
- With limited submission attempts, run the full final check (validation, word count, citations both ways, cross-references, figures against their sources, TOC page numbers, cover fields) on the exact files to be uploaded.

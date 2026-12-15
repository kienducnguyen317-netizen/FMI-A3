# {{ASSIGNMENT}} workflow

Due {{DUE}}. Word limit {{WORD_LIMIT}} (ceiling {{WORD_CEILING}}). One session per stage where possible; end every stage with "Commit and push." Each session reads CLAUDE.md, STATUS.md and `draft/{{ASSIGNMENT}}_notes.md` first.

| # | Stage | What to type | Done when |
|---|---|---|---|
| 1 | Plan | `/report-planner` Plan {{ASSIGNMENT}} from the brief and rubric in brief/. Write docs/{{ASSIGNMENT}}_report_plan.md with the basic-question answer sheet, word budget and source plan. | Every basic question has a direct answer and a section |
| 2 | Research | Research the sources in the plan. Save a plain-text extract of each to sources/ (PDF beside it), verified findings and the reference list to docs/{{ASSIGNMENT}}_research_return.md, and anything you cannot fetch to docs/fetch_list.md. | Every planned source is read or on the fetch list |
| 3 | Exemplar review | Run the exemplar review (R31) against the plan and revise the plan. | Genre model recorded; plan still within the budget |
| 4 | Numbers | {{NUMBERS_STAGE}} | Every number has a source row or cell; 0 errors |
| 5 | First draft | `/first-draft` Write draft/{{ASSIGNMENT}}_draft_v1.md from the plan and the numbers. Start draft/{{ASSIGNMENT}}_notes.md and the version log in draft/README.md. Start the ranked trimming guide in draft/{{ASSIGNMENT}}_trimming_guide.md. Report the word count. | Every basic answer stated |
| 6 | Cite audit | `/cite-audit` Audit the latest draft against sources/ and the research return; save draft/{{ASSIGNMENT}}_cite_audit_vN.md. (The audit only verifies: it does not change the draft. Its actions go to refine.) | Every citation has a verdict; retrieval list given |
| 7 | Refine Phase A | `/refine` Phase A on the latest draft: critique it (save draft/{{ASSIGNMENT}}_refine_cN_critique.md) and stop. After I answer, apply the agreed fixes as the next version with a Stage 2 record, update the trimming guide, then critique again. No trimming. | A critique finds no rubric, logic or evidence issue (or I end the loop) |
| 8 | Refine Phase B | `/refine` Phase B: trim to {{WORD_CEILING}} or below, following the ranks in draft/{{ASSIGNMENT}}_trimming_guide.md (record in draft/{{ASSIGNMENT}}_refine_vN_trim.md with the R33 compression check), then run the Stage 4 compliance check and stop for me. | Within the limit; compression check passed; compliance checklist passed |
| 9 | Build | Build output/{{ASSIGNMENT}}_report_vN.docx ({{PAGE_SIZE}}): python3 output/tools/extract_content.py draft/<final>.md, then node output/tools/build_docx.js output/<file>.docx, then python3 output/tools/insert_cover_sheet.py output/<file>.docx brief/<cover template>.docx. Render it and report the word count from the .docx. | Validates and renders; numbers match their sources |
| 10 | Submit | Run the final check on the exact files to upload and update output/submission_checklist.md. | Checklist complete |

## Between stages
- Read the new draft yourself; note what you want changed before the next session.
- Fetch anything on docs/fetch_list.md and upload it to data/fetched/ (or sources/ for papers).
- If you edit the .docx in Word, upload it and ask for changes to be patched into it (`patch_docx.py`), not rebuilt.
- If small edits went into the same draft version after it was built, take the old text for patching from git (`git show <commit>:draft/<file>.md`).

## Final check (Stage 10)
Validation; page size {{PAGE_SIZE}}; word count from the .docx; citations both ways; every cross-reference resolves; every figure matches its source row or workbook cell; table of contents page numbers; cover fields and AI use statement; file names; all deliverables present.

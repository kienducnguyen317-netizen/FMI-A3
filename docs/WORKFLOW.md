# ASM3 workflow

Due Week 8, Friday 18 December 2026, 11:59 PM ICT (interview: Week 7 live trading session). Word limit 1,000 (ceiling 1,100 (+10%; 5% of the assessed mark is deducted for every additional 100 words beyond 1,100)). One session per stage where possible; end every stage with "Commit and push." Each session reads CLAUDE.md, STATUS.md and `draft/ASM3_notes.md` first.

| # | Stage | What to type | Done when |
|---|---|---|---|
| 1 | Plan | `/report-planner` Plan ASM3 from the brief, rubric and Practical case 3 in brief/, and my ASM2 report. Write docs/ASM3_report_plan.md with the basic-question answer sheet, word budget and source plan. | Every basic question has a direct answer and a section |
| 2 | Research | Research the sources in the plan. Save a plain-text extract of each to sources/ (PDF beside it), verified findings and the reference list to docs/ASM3_research_return.md, and anything you cannot fetch to docs/fetch_list.md. | Every planned source is read or on the fetch list |
| 3 | Exemplar review | Run the exemplar review (R31) against the plan and revise the plan. | Genre model recorded; plan still within the budget |
| 4 | Numbers | Collect the data into data/ (originals untouched, provenance recorded), compute figures with scripts, and give every number a row in docs/ASM3_evidence_log.md with its primary source. | Every number has a source row or cell; 0 errors |
| 5 | First draft | `/first-draft` Write draft/ASM3_draft_v1.md from the plan and the numbers. Start draft/ASM3_notes.md and the version log in draft/README.md. Report the word count. | Every basic answer stated |
| 6 | Cite audit | `/cite-audit` Audit the latest draft against sources/ and the research return; save draft/ASM3_cite_audit_vN.md. (The audit only verifies: it does not change the draft. Its actions go to refine.) | Every citation has a verdict; retrieval list given |
| 7 | Refine Phase A | `/refine` Phase A on the latest draft: critique it (save draft/ASM3_refine_cN_critique.md) and stop. After I answer, apply the agreed fixes as the next version with a Stage 2 record, then critique again. No trimming. | A critique finds no rubric, logic or evidence issue (or I end the loop) |
| 8 | Refine Phase B | `/refine` Phase B: trim to 1,100 (+10%; 5% of the assessed mark is deducted for every additional 100 words beyond 1,100) or below (record in draft/ASM3_refine_vN_trim.md with the R33 compression check), then run the Stage 4 compliance check and stop for me. | Within the limit; compression check passed; compliance checklist passed |
| 9 | Build | Build output/ASM3_report_vN.docx (A4): python3 output/tools/extract_content.py draft/<final>.md, then node output/tools/build_docx.js output/<file>.docx, then python3 output/tools/insert_cover_sheet.py output/<file>.docx data/cover/<cover template>.docx. Render it and report the word count from the .docx. | Validates and renders; numbers match their sources |
| 10 | Submit | Run the final check on the exact files to upload and update output/submission_checklist.md. | Checklist complete |

## ASM3 timeline (this report depends on live trading)
| When | What |
|---|---|
| Tue 1 Dec (now) | Stage 1 plan done. Each member writes the ASM2 forecast and a view card (`cards/`), sets up the trading tools (team plan Appendix D.1) and practises on the platform. Team sync on the team plan (`docs/ASM2_ASM3_team_plan.docx`): pairs, D1 to D8, roles. Ask the lecturer Q1, Q2, Q10, Q15 to Q18. |
| Wed 2 Dec, 8 a.m. (confirm) | Platform reset to USD 5 million; official performance starts. Required purchases early (team plan 6.6); speculative trades only from a card, in a zone, inside the risk rules (team plan Appendix D.2; skill `fx-ta-analysis`). No last-day trading; a note on every transaction, tagged PRIMARY or SPEC. |
| Weeks 6 and 7 | Trading, logging and daily exports. Stage 2 research only once the cards exist (outlooks from at least three institutions, dated event sources) alongside trading. Record any strategy change with its reason in `docs/decisions_log.md`. |
| Your Week 7 class | Trading ends. Interview (face to face). Export Trade Notes and Transaction history to `data/` straight away. |
| After the class to Wed 16 Dec | Stage 4 numbers, 5 first draft, 6 cite audit, 7 and 8 refine. |
| Thu 17 Dec | Stage 9 build, Stage 10 check, peer review signed by all members. |
| Fri 18 Dec, 11:59 PM ICT | Upload all three files to Turnitin. |

Group work: the same repository serves the whole team. The integrator runs the draft-stage sessions; each member runs trading and logging sessions on their own files (`docs/TEAM_SYNC.md`). Every member reviews the draft against their own contribution. The draft must say only what each member can explain at the interview.

## Team and trade log
All four members trade on one account and log every transaction in `trading/trade-log/<initials>.csv` (see `trading/trade-log/README.md`); `docs/TEAM_SYNC.md` sets who writes which file and how branches merge. Run `python3 output/tools/tradelog_check.py` after each session. Stage 4 reconciles the log with the platform exports.

## Between stages
- Read the new draft yourself; note what you want changed before the next session.
- Fetch anything on docs/fetch_list.md and upload it to data/fetched/ (or sources/ for papers).
- If you edit the .docx in Word, upload it and ask for changes to be patched into it (`patch_docx.py`), not rebuilt.

## Final check (Stage 10)
Validation; page size A4; word count from the .docx; citations both ways; every cross-reference resolves; every figure matches its source row or workbook cell; table of contents page numbers; cover fields and AI use statement; file names; all deliverables present.

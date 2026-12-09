# ASM3 status (update at the end of every stage)

As at 8 December 2026, about 12:00 ICT: **trading week closed.** Due Week 8, Friday 18 December 2026, 11:59 PM ICT (team target: submit by Thursday 17 December). Interview: Week 7 (Tue 8 Dec class).

| Area | State |
|---|---|
| Trading | **Closed 12:00 ICT Tue 8 Dec**; portfolio value locked then. Leaderboard (received 11:51, no time shown): account Han01_Team5, **USD 5,002,035.50, +0.04%, rank 1 of the 8 teams shown** (leaderboard screenshot 13:35 ICT, used in the report; 11:51 capture +0.03%), 16 trades. Daily files in `trading/daily/` (one folder per day; `overall_summary.md`); final review `trading/daily/08122026/08122026_team_review.md` |
| Primary task | Complete: EUR reserve USD 271,151 of 250,000 (5 tickets); CNY (CNH) 1,000,000 (2); JPY 50,000,000 (4); none sold |
| Speculative | 5 SPEC transactions (3 opening, 2 closing); realised −USD 34 before fees (PN-001/KN-005 −119; KN-009/KN-010 +85); KN-004 (JPY 7,500,000) open at the lock, about +0.5R at 09:04 |
| Exports for submission | **Ready in `output/submission/`** (.csv acceptable, author 8 Dec; .xlsx copies): Trade Notes without the 31 practice notes; Transaction History unchanged (16 rows). Originals in `data/exports/` |
| Numbers | Evidence log rows E01 to E37 (`docs/ASM3_evidence_log.md`); team results E35 to E37. `team_log.py` now reports SPEC buys and sells separately (realised SPEC EUR −34.00) |
| Interview prep | `docs/interview_prep_team.md`, final results in section 10; each member adds their own trades and contribution to section 1 |
| Plan | **v2.2, 8 December 2026**: v2.1 plus the genre model (R31, section 8) and six changes; E49 corrected to −USD 204.00 in the v1 critic pass (`docs/ASM3_report_plan.md`) |
| Research | Run 2 returned 8 Dec (`docs/ASM3_research_return_run2.md`, `docs/fetch_list_run2.md`): event facts match BLS (payrolls −6,000 vs +90,000 Reuters poll; unemployment 4.0%; revisions −78,000); Dec Fed hike fully priced before and after; platform EUR/USD and USD/JPY levels inside Reuters ranges. **Every journal finding is abstract only**: open PDFs (fetch list run 2, Priority C) must be downloaded by the author (this environment blocks nber, bis, ecb, fed, bls: CONNECT 403) and read before citing. PBoC fixings for 7 and 8 Dec not found (team record 8 Dec: 6.7062, REPORTED) |
| Draft | **v13, 9 December 2026** (`draft/ASM3_draft_v13.md`: euro run corrected from H.10 (v13); v10 rubric fixes, FactSet consensus (v11), teammates' Assessment 2 forecasts for the yen and the pound (v12)): refine cycles 1 and 2 applied, figure previews, Appendix A trade register, speed lesson merged, Figure 2.1, refine cycle 3; 7,558 counted words with the Executive Summary (540), per the lecturer's 9 December answer; target 1,000, ceiling 1,100, Executive Summary 100 to 150 (required). Trim (Phase B) waits until the author says the report is ready |
| Word file | Not built. **Front matter ready (8 Dec):** cover image, cover page and peer review form built from the brief's content in the report's own layout (all 100%), blank TOC page (`data/cover/README.md`). Placeholders on the cover: subject code and campus, three members' full names and IDs, lecturer, submission date, parts each member completed, cover-image tool for the AI statement |

## Author to do next
0. **Sources (8 Dec):** Priority A read (E39 to E47); Priority B core papers read in full (B1, B2, B7, B8, B9, B13, C3); shortlist of five in the research return run 2 (STAV26, CAZORZI20, JWY22, ADAM17, GKW20). Priority C now optional (C7 if lesson 2 needs a recent FX source).
1. **Reported value (decided 8 Dec):** USD 5,002,035.50 (+0.04%, rank 1 of 8), leaderboard screenshot at 13:35 ICT (E38); the report says "leaderboard screenshot at 13:35 ICT, 8 December 2026". A positions screenshot would still give KN-004's own value (optional).
2. **Team facts** (end of `docs/decisions_log.md`): team name (Han01_Team5: confirm), members and IDs, campus, tutorial lecturer, who writes which section.
3. **Lecturer questions still useful:** Q17 (fees as cost); valuation time; word count of the Executive Summary (Q2).
4. Copy the cover page and peer review form from `brief/ASM3_brief_2026C.docx` into `data/cover/`.

Report work is on branch `report-build` (author, 8 Dec).

## Next session (start here)
Draft v9 is current (`draft/ASM3_draft_v9.md`: refine cycle 3, refine cycles 1 and 2, figure previews, Appendix A trade register, speed lesson, Figure 2.1 and the yen correction; notes in `draft/ASM3_notes.md`; record `draft/ASM3_refine_c2_stage2.md`). Refine cycle 3 applied (v9; record and trim polish notes in `draft/ASM3_refine_c3_stage2.md`). Substance judged complete; polishing deferred to the trim; Word build only at the end. Refine cycle 4 Stage 1 (rubric-based, 9 December) written: `draft/ASM3_refine_c4_rubric.md` (estimates C1 DI, C2 upper DI to low HD, C3 HD, C4 depends on the trim); fixes C1a to C1c, C2a and C4b applied as v10 (author item C2b resolved in v12; C3a: consensus resolved in v11 via FactSet; the euro's run in 2.2 corrected to five days from H.10 in v13; R1 closed). Next: author review of v9, or a further refine cycle; trim only when the author says the report is ready; author retrievals R1, R3, R4 and the confirmations listed there, then refine Phase A. The author supplies the v1 open items (team facts, Figure 2.1 screenshot, consensus source, ISM and MoF readout, ECB rate, URLs and DOIs, Barber and Odean or cut). Compute every P&L and cost figure by script from the exports, never by hand.

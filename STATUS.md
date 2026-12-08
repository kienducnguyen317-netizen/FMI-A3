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
| Plan | **v2.1, 8 December 2026** (event: US employment report; all 16 transactions speculative; expectations from the trading-week forecasts) (`docs/ASM3_report_plan.md`): case 5, every basic question answered from the team's records; research map v2 (`docs/ASM3_research_map.md`). Next: exemplar review (R31), then research for S1.Q2 and S2.Q4 |
| Research | Run 2 returned 8 Dec (`docs/ASM3_research_return_run2.md`, `docs/fetch_list_run2.md`): event facts match BLS (payrolls −6,000 vs +90,000 Reuters poll; unemployment 4.0%; revisions −78,000); Dec Fed hike fully priced before and after; platform EUR/USD and USD/JPY levels inside Reuters ranges. **Every journal finding is abstract only**: open PDFs (fetch list run 2, Priority C) must be downloaded by the author (this environment blocks nber, bis, ecb, fed, bls: CONNECT 403) and read before citing. PBoC fixings for 7 and 8 Dec not found (team record 8 Dec: 6.7062, REPORTED) |
| Draft | None yet (`draft/ASM3_notes.md`) |
| Word file | Not built |

## Author to do next
0. **Priority A done (8 Dec; A1 for the 9 Dec meeting, E46; 2027 tabs still useful):** extracts in `sources/`, verification section in the research return, evidence rows E39 to E45. **Next: download the open PDFs** in `docs/fetch_list_run2.md`, Priority C (C1 to C24); upload to `sources/` on `report-build` with the file names given. At least C2, C3, C7 (S2.Q4), C8, C9 (S1.Q2), C15 (S1.Q3), C19 or C21 (S1.Q5) first.
1. **Reported value (decided 8 Dec):** USD 5,002,035.50 (+0.04%, rank 1 of 8), leaderboard screenshot at 13:35 ICT (E38); the report says "leaderboard screenshot at 13:35 ICT, 8 December 2026". A positions screenshot would still give KN-004's own value (optional).
2. **Team facts** (end of `docs/decisions_log.md`): team name (Han01_Team5: confirm), members and IDs, campus, tutorial lecturer, who writes which section.
3. **Lecturer questions still useful:** Q17 (fees as cost); valuation time; word count of the Executive Summary (Q2).
4. Copy the cover page and peer review form from `brief/ASM3_brief_2026C.docx` into `data/cover/`.

Report work is on branch `report-build` (author, 8 Dec).

## Next session (start here)
Research run 2 is back (see Research row). Author uploads the Priority C PDFs to `sources/`; Claude writes the extracts. Then Stage 2: exemplar review (R31) against plan v2.1, then research gaps (research map v2; S1.Q2, S2.Q1, S2.Q4 first) and the first draft (`docs/WORKFLOW.md`). Plan v2.0 is done. Compute every P&L and cost figure for the report by script from the exports, never by hand.

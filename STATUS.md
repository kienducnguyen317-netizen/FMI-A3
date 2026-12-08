# ASM3 status (update at the end of every stage)

As at 8 December 2026, about 12:00 ICT: **trading week closed.** Due Week 8, Friday 18 December 2026, 11:59 PM ICT (team target: submit by Thursday 17 December). Interview: Week 7 (Tue 8 Dec class).

| Area | State |
|---|---|
| Trading | **Closed 12:00 ICT Tue 8 Dec**; portfolio value locked then. Leaderboard (received 11:51, no time shown): account Han01_Team5, **USD 5,001,689.15, +0.03%, rank 1 of the 8 teams shown**, 16 trades. Daily files in `trading/daily/` (one folder per day; `overall_summary.md`); final review `trading/daily/08122026/08122026_team_review.md` |
| Primary task | Complete: EUR reserve USD 271,151 of 250,000 (5 tickets); CNY (CNH) 1,000,000 (2); JPY 50,000,000 (4); none sold |
| Speculative | 5 SPEC transactions (3 opening, 2 closing); realised −USD 34 before fees (PN-001/KN-005 −119; KN-009/KN-010 +85); KN-004 (JPY 7,500,000) open at the lock, about +0.5R at 09:04 |
| Exports for submission | Latest: `data/exports/TransactionHistory_2026-12-07_1.csv` and `data/exports/TradeNotes_12_6_2026_1.csv` (unchanged on 8 Dec: no trade or note added). **Both are .csv; the brief asks for Excel files:** check whether StockTrak offers .xlsx, or ask the lecturer whether .csv is accepted |
| Numbers | Evidence log rows E01 to E37 (`docs/ASM3_evidence_log.md`); team results E35 to E37. `team_log.py` now reports SPEC buys and sells separately (realised SPEC EUR −34.00) |
| Interview prep | `docs/interview_prep_team.md`, final results in section 10; each member adds their own trades and contribution to section 1 |
| Plan | **v2.0, 8 December 2026** (`docs/ASM3_report_plan.md`): case 5, every basic question answered from the team's records; research map v2 (`docs/ASM3_research_map.md`). Next: exemplar review (R31), then research for S1.Q2 and S2.Q4 |
| Research | Run 1 (1 Dec) and the pair outlook (2 Dec); sources and `docs/fetch_list.md` parked until after trading: now unparked, for the event and lessons only |
| Draft | None yet (`draft/ASM3_notes.md`) |
| Word file | Not built |

## Author to do next
1. **Locked value:** if possible, StockTrak portfolio, positions and Transaction History screenshots taken after 12:00 Tue 8 Dec (confirms the leaderboard value and KN-004's value at the lock).
2. **Exports:** confirm the Excel format (above); keep the final two files unchanged for Turnitin.
3. **Team facts** (end of `docs/decisions_log.md`): team name (the account shows Han01_Team5: confirm), members and IDs, campus, tutorial lecturer, who writes which section.
4. **Choose the one significant event (D5).** Claude's recommendation: US November payrolls, Fri 4 Dec 20:30 ICT (−6K against +90K expected): it moved EUR/USD and the dollar, triggered the three EUR reserve tickets that night (KN-006 to KN-008) and set up the pre-registered drift test (KN-009/KN-010). Alternatives: the PBoC fixing pattern (daily, CNH), the BoJ hike reports (JPY, KN-004).
5. **Lecturer questions:** valuation time; Q16 (what counts towards the 15); Q17 (fees as cost); Q22 (CNH for CNY); Q23 (practice notes in the export); report numbering and word count (open question 2).
6. Copy the cover page and peer review form from `brief/ASM3_brief_2026C.docx` into `data/cover/`.

## Next session (start here)
Report pipeline, Stage 2: exemplar review (R31) against plan v2.0, then research (research map v2; S1.Q2, S2.Q1, S2.Q4 first) and the first draft (`docs/WORKFLOW.md`). Plan v2.0 is done. Compute every P&L and cost figure for the report by script from the exports, never by hand.

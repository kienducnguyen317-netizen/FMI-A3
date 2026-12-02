# ASM3 status (update at the end of every stage)

As at 1 December 2026. Due Week 8, Friday 18 December 2026, 11:59 PM ICT (interview: Week 7 live trading session).

| Area | State |
|---|---|
| Brief, rubric, notes | In `brief/` (brief, rubric A3a, Practical case 3, expectations brief, course notebook); facts and word rule recorded in CLAUDE.md |
| Plan | v1.2, 1 December 2026 (`docs/ASM3_report_plan.md`): structure and answer sheet locked; values pending; section 12 records the changes from research. Research map in `docs/ASM3_research_map.md`. Exemplar review (R31) partial: one peer ASM3 sample (different brief, no grade) reviewed 1 December, plan section 8 |
| Research | Run 1 done (1 December): findings in `docs/ASM3_research_return.md`, figures in the evidence log (E01 to E11, all REPORTED). No source read in full; 14 retrieval items on `docs/fetch_list.md` (rows 9 to 21). Direct URLs located 1 Dec in `docs/fetch_urls.md` (not yet read). Exemplar review partial |
| Numbers | Not started (`docs/ASM3_evidence_log.md`) |
| Case | **Practical case 5 (Corporation 5, Europe)** from 2 Dec: EUR reserve at least USD 250,000, CNY 1,000,000, JPY 50,000,000. Trading ends **12:00 ICT Tue 8 Dec**; as many trades as the strategy supports |
| Pair outlook | `docs/ASM3_pair_outlook_20261202.md` (2 Dec research run): buy CNH, buy JPY small, stay in USD on EUR, GBP, AUD; evidence E12 to E33; team to agree |
| Cards | `cards/kn_USDCNY.md` draft v1 (1 Dec, from two AI forecasts; author to confirm, AI facts to verify); other members' cards pending |
| Trading tools | `trading/` (app, fx_ta.py, FRED charts, analysis, skill `fx-ta-analysis`); guide in team plan Appendix D |
| Draft | None yet. Current version and word count go here once v1 exists (detail in `draft/ASM3_notes.md`) |
| Word file | Not built |

**Trading week guide:** `docs/ASM3_trading_week_guide.docx` (6 pages: rules, daily workflow, event calendar with official pages and Claude prompts, trade note formats). Built by `output/tools/build_trading_week_guide.js`; event tables shared with the team plan in `output/tools/events.js`.

## Order of work (set 1 December 2026, evening)
ASM2 (individual, its own repository) and ASM3 (team, this repository) share the same due date, 18 December 2026. One analysis serves both: the **view cards** in `cards/`. The plan and timeline for the team are in `docs/ASM2_ASM3_team_plan.docx`.
1. **Before the reset (Wed 2 Dec, 8 a.m., confirm the group time):** each member writes the ASM2 Task 2 forecast for their own pair (in their own ASM2 repository, two AI tools, evidence saved) and condenses it into `cards/<initials>_<PAIR>.md`. Team sync: settle D1 to D8, who trades what, the primary-task plan; send the lecturer Q1, Q2, Q10, Q15 to Q18.
2. **Trading period (to the end of the team's Week 7 class, Tuesday 8 December):** trade from the cards; every trade logged in `trading/trade-log/<initials>.csv` and noted against its card; export Trade Notes and Transaction history to `data/` daily.
3. **Right after trading ends:** final exports (missing either costs 20%); compute P&L by script; pick the one event (D5).
4. **Week 8:** draft, edit, word count, cover page, peer review form, AI statements; submit by Thursday 17 December.

**Parked until after trading:** `sources/`, `docs/fetch_list.md`, `docs/fetch_urls.md` (the event and lessons are not known yet). Do not fetch more sources before the cards exist.

## Author to do now
1. Supply the team facts listed at the end of `docs/decisions_log.md` (team name, members, campus, tutorial lecturer, class day and time, who writes which section).
2. Send `docs/ASM2_ASM3_team_plan.docx` to the team and hold the sync (its section 1 lists tonight's decisions). Add the members as GitHub collaborators.
3. Each member: clone the repository with GitHub Desktop, set up the trading tools (team plan Appendix D.1), check on StockTrak how CNY and JPY are quoted and which button buys them, and place a practice trade before the reset.
4. Write your card (`cards/kn_USDCNY.md`) before the reset; each other member writes theirs.
5. Ask the lecturer the open questions in `docs/decisions_log.md`, at least Q1, Q2, Q10, Q15 to Q18.
6. Each member copies `trading/trade-log/_template.csv` to `trading/trade-log/<initials>.csv` and logs every transaction as it happens (PRIMARY or SPEC, with the running count); run the checker daily. Set up the shared repository as in `docs/TEAM_SYNC.md`.
7. When trading ends, export Trade Notes and Transaction history (Excel) into `data/` untouched.
8. Copy the cover page and peer review form pages from `brief/ASM3_brief_2026C.docx` into `data/cover/` as a template.
9. Parked: open the `sources/` originals and fetch-list items after trading, for the event and lessons only.

## Next session (start here)
Cards written, D1 to D8 settled, tools set up, then trading (team plan Appendix D.2; skill `fx-ta-analysis` for analysis sessions). The draft stages need the platform exports.

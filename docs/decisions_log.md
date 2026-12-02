# ASM3 decisions log

Every decision the author makes, with the date, the options considered and the reason, so later sessions do not ask again and the method section can state them. Claude records a default it chose as "default (author may change)".

| Date | Decision | Options considered | Reason | Decided by |
|---|---|---|---|---|
| 1 December 2026 | Page size A4 | US Letter (report-instructions `formatting.md`) | Author's standing preference | Author |
| 1 December 2026 | Workbook: none. Numbers sit in `docs/ASM3_evidence_log.md`, computed by script from the platform exports | Excel workbook; evidence log | The brief requires no workbook; the exports are the record | default (author may change) |
| 1 December 2026 | AI evidence folder not created | Create `ai-evidence/` | The brief does not require AI use; it requires any use to be referenced and stated on the cover | default (author may change) |
| 1 December 2026 | Referencing: RMIT Harvard | Any other style | The brief names no style ("the required referencing style"); rubric asks for referencing; author's standing choice | default (author may change); confirm with lecturer (Q6) |
| 1 December 2026 | Word count: the author states the executive summary is NOT counted (count runs from the first body section, Trading Strategy, to the end of the Conclusion; excludes executive summary, abbreviations, glossary, appendices, references); count tables both ways | Count the executive summary and peer review statement (brief's exclusion list does not name them) | Author's instruction ("sure they don't count"). Risk: the brief text lists only cover page, contents, abbreviations, appendices and reference list, so confirm with the lecturer (Q2); until then report the count both ways | author decision; confirm (Q2) |
| 1 December 2026 | Peer sample A3 (Semester 1 2026, Hanoi, different brief, no grade) used as a structure and genre exemplar only, not a quality benchmark; stored without names in `docs/exemplars/` | Treat as a benchmark of a high mark | Grade and marker comments unknown; brief and case differ; several faults noted in plan section 8 | author supplied; Claude's review |
| 1 December 2026 | Rubric (executive summary carries the local, national, global chain) governs over the brief's #AoL1a wording | Brief wording on inclusive perspectives | The rubric is the marking instrument | default (author may change); confirm (Q4) |
| 1 December 2026 | Case 3 limits and the 15-transaction minimum govern over the deck's | Deck limits (CNY 200,000, JPY 20 million, 5 trades) | The case is later and team-specific | default (author may change); confirm (Q15) |
| 1 December 2026 | Assumed the brief's three-file rule means two exports are uploaded in addition to the report, 20% deduction if missing | | Brief states it | Brief |
| 1 December 2026 | Plan v1: benchmark is rubric-derived; word budget 25 / 190 / 320 / 350 / 70 plus 15 for headings (target 970) | Expectations brief split 170 / 290 / 400 / 100 | Rubric weights the three content criteria equally; the one-paragraph summary limit keeps the summary short, so Section 1 carries part of the chain | default (author may change) |
| 1 December 2026 | Interlinkages defined: local = the corporation's cash needs and the team's execution; national = China, Japan, euro area, US policy and data; global = USD cycle, risk sentiment, capital flows; "diverse perspectives" = at least three institutions' dated views | Other readings of local, national, global | Rubric wording needs a working definition; confirm with the lecturer (Q4) | default (author may change) |
| 1 December 2026 | Source lean: official-led; window 2021 to 2026; ceiling 2016 for research; older works only as recorded base-knowledge exceptions | Research-led or balanced | Dated facts decide the event analysis; notebook candidates are mostly older than 10 years | default (author may change) |
| 1 December 2026 | Event selection rule (D5), primary-task method (D2), cost benchmark (D3), trade note template (D6): defaults in the plan, section 9 | Team's own choices | Must be fixed before the first official trade | Team to confirm before trading |
| 1 December 2026 | Research run 1 recorded as leads only (REPORTED); no figure enters the report until the source is read in full | Treat extracts as verified | Source rules: nothing cited until read in full; several 2026 pages were auto-generated and wrong | default (author may change) |
| 1 December 2026 | Rey (2015) superseded by Miranda-Agrippino and Rey (2020) as the preferred transmission source; seminal older works recorded as base-knowledge exceptions | Cite older seminal papers as evidence | 2016 ceiling for research | default (author may change) |
| 1 December 2026 | Exemplar review (R31) is partial: genre (c) only | Wait for all genres | Plan revised on the evidence found; re-run when the author supplies exemplars for (a), (b), (d) | default (author may change) |
| 1 December 2026 | AI use ledger kept in `docs/ai_use_ledger.md` for the cover statement | None | The brief requires a statement naming tools and purposes | Brief |
| 1 December 2026 | Strategy basis: macroeconomic analysis leads, with the team's ASM2 analysis as the base for every speculative thesis; technical analysis is allowed for entry timing only, after a written macro view | Technical-led or mixed | Lecturer (reported by the author, 1 December 2026) highly encourages macroeconomic analysis rather than technical analysis alone; agrees with Trading FAQ Q5 and rubric criterion 2 (ASM2 evidence, FX theories, expectations) | Lecturer, via author |
| 1 December 2026 | ASM2 (individual) and ASM3 share one analysis through view cards in `cards/`; each member's ASM2 stays in their own separate repository; `sources/` and the fetch list are parked until after trading; submit both by Thursday 17 December | Wait for the other members' finished ASM2 reports; one shared repository for both assessments | ASM2 and ASM3 have the same due date and ASM2 is individual (sharing text risks similarity and misconduct findings); trades need written views before the reset | Author, 1 December 2026 (to confirm with the team) |
| 1 December 2026 | Technical analysis is used alongside the macro view to mark buy and sell zones (S/R zones, Fibonacci 38.2 to 61.8% retracement and extensions, EMA trend filter, ATR stops; zone needs two tools in agreement; reward to risk at least 1.5 to 1); macro still decides pair and direction; CNY zones set from the daily fixing | Technical analysis for entry timing only; no technical layer | Lecturer discourages technical-only trading but does not forbid technical analysis; zones make entries, stops and targets concrete and testable (rubric 2, risk management) | Author, 1 December 2026 |
| 1 December 2026 | Zone tools built: RStudio app `output/tools/fx_ta_app/` and Python twin `output/tools/fx_ta/fx_ta.py`, same rules (parity tested); analysis skill proposed (`fx-ta-analysis`) | Draw zones by hand on a charting site | Same rules for every member; levels reproducible from a saved export; supports the test of zones against fills | Author, 1 December 2026 |
| 1 December 2026 | Every trade is against USD: no direct trades between two non-USD currencies on the platform; a switch between currencies takes two tickets and two fees | Cross trades | Platform rule stated by the author | Author, 1 December 2026 |
| 1 December 2026 | Zones drawn on TradingView free charts (built-in Fibonacci tool); the zone finder app and fx_ta.py are an optional check that needs a full CSV export; TradingView chart-scan extensions are not relied on (one export stopped at 25 rows) | App as the main tool; third-party extension exports | TradingView already has the tools for free; extension exports were incomplete and are harder to source | Author, 1 December 2026 |
| 1 December 2026 | FRED (Fed H.10 daily rates) is the team's only free data download; the zone tools download it directly, run in close-only mode (stop buffer 1.0 ATR) and warn when data are more than 3 days old; final levels drawn on TradingView's free live chart | Paid TradingView export; chart-scan extension (paid); Dukascopy or Stooq | Author: only FRED is available free to the team | Author, 1 December 2026 |
| 1 December 2026 | Trading tools moved into `trading/` (app, fx_ta.py, charts, analysis, skill); the fx-ta-analysis skill stored in `trading/skill/` and copied to `.claude/skills/`; step-by-step guide added as team plan Appendix D | Tools spread across output/, data/ and analysis/ | One place for the team to find everything used while trading | Author, 1 December 2026 |
| 1 December 2026 | StockTrak trades the yuan as CNH (offshore), quoted CNH/USD; it is treated as the case's CNY (same limits; reserve counted from CNH or CNY tickets); zone tools and the app flip a CNH/USD price automatically; final yuan levels from TradingView CNHUSD and the StockTrak quote, FRED onshore USD/CNY as the history | Treat CNH as a different currency | Only CNH is tradable on the platform; onshore and offshore rates are close but not equal | Author, 1 December 2026; lecturer to confirm (Q22) |
| 2 December 2026 | Trading ends with the team's Week 7 class on Tuesday 8 December | Friday 11 December (expectations brief estimate) | Author's information on the class day; FAQ Q1 says trading ends with the team's own Week 7 class. Consequences: about five trading days; candidate events are the US jobs report (4 Dec), the RBA (8 Dec 10:30, only if the class ends later) and unscheduled events; the FOMC and US CPI fall after the window | Author |

## Open questions for the lecturer (from the expectations brief, ASM3 section)
Numbers refer to `brief/BAFI3182_assignment_expectations.md`. Ask early; record the answer in the table above.
1. End of trading: end of own Week 7 class, or Friday of Week 7; must positions be closed?
2. Do the executive summary and peer review statement count in the 1,000 words (and compact tables)?
3. May the interlinkages analysis continue in the Trading Strategy section, given the one-paragraph executive summary limit?
4. Which #AoL1a wording applies (rubric: interlinkages; brief: inclusive perspectives)?
5. Is there a separate interview rubric (the file is labelled A3a)?
6. Which referencing style is required?
7. Is the individual mark the team mark multiplied by the average contribution percentage?
8. May related events be mentioned while one is analysed in depth?
9. Is this the complete brief (no addendum or longer version)?
10. Does the 8 a.m. Wednesday reset apply to the team's tutorial group, and in which time zone?
11. Do the practice days count towards the report or only trading after the reset?
12. Do the practice trades and exports survive the reset; should the submitted exports cover only post-reset trades?
13. Platform rules for Short positions and buying power.
14. Must the significant event fall after the reset and before the end of the team's Week 7 class?
15. Which limits and minimum apply (case or deck)?
16. What counts as one speculative transaction (order or position); do closing orders and primary deals count towards 15?
17. Does the USD 10 fee apply; how is "lowest possible cost" assessed?
18. Is the primary task assessed, and under which criterion?
19. Any deadline for the primary purchases; may the CNY reserve be reconverted?
20. Is Corporation 3 the team's case; may speculation use GBP and AUD?
21. Does the platform value currency bought for payment as part of the account?
22. The platform trades the yuan as CNH (offshore), not CNY: does buying CNH meet the case's CNY reserve requirement?

## Team facts to record (author supplies)
Team name; members (names and IDs); campus (SGS or HN; the course code BAFI3182 is the SGS code); tutorial lecturer; team account lead; who wrote which section (also needed for the peer review form); the team's Week 7 class day and time (decides which scheduled events fall inside the window); the author's ASM2 pair (USD/CNY, stated in the expectations brief).

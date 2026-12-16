# Refine check on v22 (1,437) and v23 (1,117) against v20 (16 December 2026)

Check only; no draft was edited. Rules: refine Post-Stage-3 check and Stage 4 compliance; report-instructions R32 (sources evaluated), R33 (compression check), R34 (comparisons name their referent), R36 (reasons stay in the body), R39 (terms defined at first use); the basic-question answer sheet in `docs/ASM3_report_plan.md`. Base for comparison: `draft/ASM3_draft_v20.md` (1,861).

## 1. Mechanical checks

| Check | v22 | v23 |
|---|---|---|
| Em-dashes, contractions, first person in the counted text | none | none |
| Body pointers to appendices that do not exist | none | none |
| Appendix "supports Section" lines pointing to a missing section | none (1.6 repointed to 1.2) | none |
| Tables and figures in the body have captions | yes | yes |
| Reference entries not cited anywhere (body or appendices) | none | none |
| Sources cited in the v20 body but now only in the appendices | Stavrakeva and Tang (2026) | Stavrakeva and Tang (2026); People's Bank of China (2014); Ueda (2026) |
| Numbers in the body not in v20's body | none (all figures from v20) | none |
| Word count (ES to Conclusion) | 1,437 | 1,117 |

The sources left only in the appendices still appear there, so no reference entry is orphaned. What is lost is their work in the body (section 2 below).

## 2. Basic questions (answer sheet BQ1 to BQ11)

| BQ | v22 | v23 |
|---|---|---|
| BQ1 Return and outcomes | Pass | Pass |
| BQ2 Interlinkages (C1) | Pass | Partial: 2.3's local link keeps the early purchases but drops the euro bought after the release, so the local level is one-sided |
| BQ3 Pair rationale | Pass | **Fail**: the body no longer names the pairs or says why; CNH first appears in Table 1.1 |
| BQ4 Initial expectations | Pass (yuan driver thinner: the lower fixing is gone) | Pass (same loss) |
| BQ5 Expectations into strategy and risk | Pass | Pass, thin (Fibonacci undefined, see section 4) |
| BQ6 Primary task at lowest cost | Pass | Pass |
| BQ7 Adjustments and reasons | Partial: one of three adjustments named | **Fail**: "Views changed only on new information (Appendix B6)" names none; the body sentence is not complete without the pointer (R36) |
| BQ8 The event | Pass | Pass |
| BQ9 Event's effect on decisions and performance | Pass | Pass |
| BQ10 Lessons | Pass | Pass |
| BQ11 Conclusion | Pass | Pass |

## 3. R33: arguments that left the body (claim, reason, mechanism, qualification, condition)

Items marked † are planned moves from the trimming guide (ranks 18 to 28); the appendix named holds them. Unmarked items are not in the plan and are losses.

| Point in v20 | v22 | v23 | Where it survives |
|---|---|---|---|
| Quote convention (a rise means a stronger currency) | kept | lost | nowhere in the body |
| Pound and Australian dollar stayed in dollars | kept | lost | Appendix B4 |
| Pairs named (BQ3) | kept | **lost** | nowhere |
| Yuan driver: PBoC letting the fixing drift lower | lost | lost | Appendix B1 |
| Fed 9 December against ECB 17 December | lost | lost | Appendix B1 |
| Morning forecast's drivers (central bank decisions, rates, data, intervention) | lost | lost | nowhere (author asked for it on 15 December) |
| 1.6 adjustments: euro brought forward; yuan card 410 pips; euro card led to test | 1 of 3 | 0 of 3 | Appendix B6 |
| Trade-ID explanation | kept | lost | Table A.1 |
| Jermann, Wei and Yue: "about three quarters" of daily changes | lost | lost | Appendix G1 |
| PBoC 2% band (People's Bank of China 2014) | kept | lost | Appendix G1 |
| KN-004 risked USD 338; a wrong view could not threaten the corporation | lost | lost | Appendix C1, F1 |
| Euro spread: the card named a weak payrolls report as the main risk | kept | lost | view card only |
| Adam, Fernando and Salas: gold miners, principle only (R32 limit) | lost | lost | Appendix G3 |
| Table 2.1 in-line row (teammate comment #53 kept the table) | lost | lost | Appendix E (not stated) |
| Table 2.1 yen column and outcome row | kept | lost | prose (outcome); yen plan nowhere |
| BoJ stated path (Ueda 2026) as the reason the yen kept more | kept | lost; 2.3 keeps the reason but unsourced | Appendix E |
| Persistence to 8 December (Stavrakeva and Tang 2026) † | lost | lost | Appendix G6 |
| 2.3 "unharmed where it hedged early, exposed where it waited" | lost | lost | Appendix E5 |
| USD 1,045 gain on early holdings † | lost | lost | Appendix F1 |
| Why the weak row: "not because the full report was weak" | lost | lost | Appendix F1 |
| KN-004 +164 † | lost | lost | Appendix F1 |
| Test breach figures (EUR 50,000 against 10,000; 0.87 against 1.5) † | lost | lost | Appendix F1 |
| Broken November low as the test's target † | lost | lost | Appendix C8, F1 |
| Zone verdict (only zone entry lost; three entries too few) † | lost | lost | **not in any appendix** (C2 has the refusals only) |
| Benchmark against holding cash (USD 2,035.50) † | lost | lost | Appendix F2 |
| Andersen et al.: pre-euro data (R32 limit) | lost | lost | Appendix G5 |
| Lesson 1 fix: "or in the next session" and "size reactions to the futures-implied path" | lost | lost | nowhere |
| Lesson 2: the checks left only three short-term views | kept | lost | nowhere |
| Conclusion: small speculative positions lost little; 0.04% | kept | lost | ES |

## 4. Compression errors (R34 vague, or inaccurate)

| # | Passage | Version | Problem | Fix |
|---|---|---|---|---|
| 1 | "speculative positions lost USD 34" (ES; v23 2.5 "the whole USD 34 speculative loss"; v22 2.4) | v22, v23 | Inaccurate: USD 34 is before fees; v20 says "before fees" | Restore "before fees" |
| 2 | "largely follows set rules" / "mostly follows set rules" (Jermann, Wei and Yue) | v22, v23 | Inaccurate: the paper explains about three quarters of changes with the previous close, a basket and an **unpublished** adjustment, which is not a set rule | "about three quarters of its daily changes are explained by the previous close, a currency basket and an unpublished adjustment" |
| 3 | "buy required currencies before a release" | v22, v23 | Stronger than v20, which allowed "or in the next session"; condition dropped | Restore "or in the next session" |
| 4 | "meeting part of each plan row" | v23 | Inaccurate: unemployment 4.0% fully meets the strong row (its condition is "or"); only the weak row is met in part | v20 wording: "met parts of two plan rows", or "met the strong row on unemployment and the weak row on payrolls" |
| 5 | "by the close the euro kept under half and the yen about two thirds" | v23 | Vague: half of what | "of its rise" (as v22) |
| 6 | "saved USD 2,447 before fees, the euro despite a wrong card" | v23 | Fragment; the comparator is gone | "and the euro purchases saved USD 519 despite a wrong card" |
| 7 | "near the top of the range" | v22, v23 | Vague: which range (v20: "the euro's later range") | "near the top of the euro's later range" |
| 8 | "Corporation 5 needed certain costs." (ES) | v23 | Vague: certain costs for what | v22 wording "for its euro reserve, supplier and lease" |
| 9 | "timing mattered more than speculation" | v23 | Vague: timing of what | v22 wording "the timing of required purchases mattered more than any speculative view" |
| 10 | "Two that evening" (Table 2.1 strong row) | v23 | Drops "one later", so the plan reads as two tickets only | "Two that evening, one later" |
| 11 | "a Fed rise was about 99% priced" | v22, v23 | Timing dropped: priced when (v20: when KN-004 was bought) | Restore "when KN-004 was bought" |
| 12 | "Positions were small because purchasing power parity expects only a tenth of its adjustment within six months" | v23 (v22 similar) | Missing step: why a six-month finding sets the size for five sessions | Restore "no theory forecasts reliably over five sessions" as the claim, with the source as its evidence |
| 13 | An expected BoJ rise (1.1) and the BoJ path (2.3) | v23 | Unsourced in the body once Ueda (2026) left 2.2 | Cite Ueda (2026) once |

## 5. Definitions and first use (R39, C4)

| Term | v22 | v23 |
|---|---|---|
| Fibonacci retracement | defined | **undefined** in the body (glossary only) |
| ATR | defined | defined |
| Trade IDs (KN-004) | explained | **unexplained** at first use |
| CNH | named in 1.1 | first appears in Table 1.1 |
| Carry traders | defined | defined ("buy back borrowed yen") |
| Fixing | defined in 1.1 | defined in 1.3, but used in the ES and 2.2 framing first only as "reference rate"; acceptable |

## 6. Verdict

- **v22 (1,437)** keeps every basic question and has no errors of fact apart from items 1 to 3, 7 and 11. Its losses are mostly planned moves, plus four unplanned ones: the morning forecast's drivers, two of the three adjustments, the Adam and Andersen source limits, and the lesson's "next session" condition. It is a sound base for the final cut once those are restored, but it is 337 words over the ceiling.
- **v23 (1,117)** fails BQ3 and BQ7 and has 13 compression errors, 4 of them inaccurate (items 1, 2, 4 and 6). It is not a safe base as it stands. Restoring BQ3, BQ7, the definitions and the accuracy fixes costs about 45 to 60 words, which puts it at about 1,165 to 1,175.
- Fixing v23's errors and restoring its basic questions, with no other changes, would leave the report about 65 to 75 words over the ceiling. Reaching 1,100 from there would mean cutting further planned items (Figure 2.1 and its caption, the Table 2.1 source line, the ES "first of eight teams" clause), or accepting one 5% band.

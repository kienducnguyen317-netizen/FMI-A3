# Running notes between versions (not part of the report)

One file for the whole drafting history. The detailed records (cite-audits, critiques, Stage 2 records, trims) stay in their own files in `draft/`; this file links them and says what each version is.

## Current state

- **Current version:** v3 (`draft/ASM3_draft_v3.md`), refine cycle 1 applied; Phase A closed, 8 December 2026.
- **Stage:** refine Phase A closed. **Next:** further refine (Phase A) as the author directs; Phase B (trim) only when the author says the report is ready.
- **Waiting on the author:** team facts; cover and peer review form in `data/cover/`; Figure 2.1 screenshot; dated consensus source; ISM and MoF readout sources; ECB deposit rate source; URLs for H.10 and Ueda; DOIs for Adam et al. and Ca' Zorzi and Rubaszek; decision on Barber and Odean (read or cut).

---

<!-- Add one section per version, newest first, in this shape:

## vN: <stage> (<date>)

Snapshot `draft/ASM3_draft_vN.md`. Records: <cite-audit / critique / stage 2 / trim files>.

### What changed from v(N-1)
### Word count by section (the brief's method) against the plan budget
### Locked answers: where each sits
### Corrections and decisions
### Open items carried forward
-->

## v1: first-draft master (8 December 2026)

Snapshot `draft/ASM3_draft_v1.md`, built from plan v2.2 (genre model in plan section 8). Records: this section (critic passes logged here; no separate record for the first-draft stage).

### What changed from v0
First version. Structure follows the brief: peer review statement, Executive Summary, 1 Trading Strategy (1.1 to 1.5), 2 Trading Performance Evaluation (2.1 to 2.4), 3 Conclusion, References, Figure 2.1 placeholder.

### Word count by section (the brief's method) against the plan budget
| Section | v1 | Budget (plan v2.0) | Ratio |
|---|---|---|---|
| Executive Summary (not counted, author decision) | 383 | 160 | 2.4x |
| 1 Trading Strategy | 2,239 | 320 | 7.0x |
| 2 Trading Performance Evaluation | 1,846 | 400 | 4.6x |
| 3 Conclusion | 165 | 80 | 2.1x |
| Total counted (Trading Strategy to References) | 4,268 | 1,000 (ceiling 1,100) | 4.3x |

The draft is above the 3.5x soft ceiling, and Trading Strategy is the heaviest against its budget. Refine should cut Section 1 hardest (1.2 random-walk paragraph, 1.3 detail, 1.5) and protect the event chain in 2.2 and the lessons in 2.4.

### Locked answers: where each sits
Result and rank: ES sentence 1. Requirements met: ES sentence 3, 1.4, Table 1.1. Strategy and theories: 1.2. Primary task at lowest cost: 1.4 (comparator: buying everything at the 8 Dec price). Event: 2.1. Transmission: 2.2. Decisions and USD effect: 2.3, Table 2.1. Lessons: 2.4. Interlinkages (criterion 1): ES global, national, local chain.

### Critic passes
- **Pass 1:** 0.07% loss share corrected to 0.13% of USD 162,616.50; PN-001 date stated; the 7 Dec refusals made one clear sentence; the ISM and MoF alternative explained (direction of each); unsourced "seven sessions" given a placeholder; euro-area rate claim sourced to the FOMC minutes with an ECB placeholder; fee assumption stated in ES; October minutes cited in 2.2 (orphan reference fixed); speculative count stated (11 required, 3 opened a view); Figure 2.1 referenced; local constraints (deal limits, shared account) added to 1.4 for criterion 1.
- **Pass 2:** reserve-ticket loss corrected from USD 204.15 to USD 204.00 from the exact fill amounts (E49 and plan v2.2 change 6 corrected); the surprise rule now states the 15-minute wait after a release, which 2.3 relies on; the euro row of Table 1.1 explained correctly (the card was wrong, the purchases still beat the end price).
- Remaining issues need outside material (placeholders below), so the loop stops here.

### Corrections and decisions
- E49 corrected to −USD 204.00 (8 Dec).
- AUTHOR DECISION notes kept in 1.1 (trading-week forecasts, not ASM2) and 2.4 (all 16 counted as speculative).

### Open items carried forward
`[TEAM FACTS NEEDED]` (2); `[Citation Needed]` consensus (2.1) and Reuters market report (2.2); `[EVIDENCE NEEDED]` model estimates (1.2), 7 Dec estimate (1.5), ECB rate (ES), ISM and MoF readout (2.2), Barber and Odean (2.4); reference flags (two DOIs, Anthropic form, two URLs); Figure 2.1 screenshot.

## v2: strategy overview, figures, glossary (8 December 2026)

Snapshot `draft/ASM3_draft_v2.md`. Author requests (8 Dec): screenshots of the trading process; a reader who has never seen the strategy must follow it; state that FA forecasts and TA identifies the zones and targets; glossary and table of abbreviations after the table of contents.

### What changed from v1
- New 1.2 "How a trade was made: five stages" (forecast, view card, zones, checks, order and review) with Figure 1.1 (process diagram) and Figure 1.2 (KN-004 TradingView chart, 09:12 ICT 3 Dec, annotated with the fill and the two Fibonacci targets from the trade log). States plainly: FA made the forecast; TA identified the entry zone, stop and target in that direction; TA never chose the direction. Trade IDs explained once.
- Old 1.2 becomes 1.3 (risk-rule paragraph moved into 1.2). Old 1.3 becomes 1.4 "The process in practice", opening with what the logs show (E52): TA set targets and refused entries more often than it triggered them. This is the critique for criterion 2 and must be defended at the interview.
- One sentence on FA and TA added to the Executive Summary.
- Glossary (22 terms) and Abbreviations (25) added after the table of contents page, with an update note; both are excluded from the word count. The peer review statement section is removed: the peer review form in the front pages replaces it.
- Figures are drawn by `output/tools/figures/make_report_figures.py` from team records only.

### Word count
Counted (Trading Strategy to References): 4,723 (v1 4,268); the two figure captions and source notes add 41. Executive Summary 407 (not counted).

### Open items carried forward
As v1, plus: update the glossary and abbreviations at every version (note in the draft); Figure 2.1 still needs a member's screenshot.

### Cite-audit of v2 (8 December 2026)
Record `draft/ASM3_cite_audit_v2.md`. 18 references: 10 VERIFIED, 7 PARTIAL, 1 entry to format; no NOT FOUND, MISMATCH, CONTRADICTED or ORPHAN. Wrong DOI for Adam et al. (correct 10.1016/j.jbankfin.2015.05.006). The ECB deposit rate can be cited now from the ECB account. Retrievals R1 to R5 (Reuters 4 Dec report first). MoF amounts checked and correct (JPY billion).

## v3: refine cycle 1 (8 December 2026)

Snapshot `draft/ASM3_draft_v3.md`. Record `ASM3_refine_c1_stage2.md` (every critique item and its outcome; cycle 2 critic). Counted words 5,330 (ES 442, not counted). Open items: author retrievals and confirmations listed in the record.


## v4: refine cycle 2 (8 December 2026)

Snapshot `draft/ASM3_draft_v4.md`. Record `ASM3_refine_c2_stage2.md`. Counted words 5,968 (ES 435, not counted). Added: market pricing and the asymmetric payoff for KN-004; risk as a share of the account; minimum tickets and the euro first-fill comparator (USD 204.00 saved, equal by coincidence to the KN-006 to KN-008 paper loss); zone test against the fills; USD benchmark; theory evaluations both ways. Evidence rows E54 to E57. Open: Figure 2.1, retrievals R1, R3, R4, BoJ pricing primary source, Ueda URL, ECB 2.50%, Andersen DOI, Easy Cite form, team facts. Trim only when the author says the report is ready.

## v5: image previews (8 December 2026)

Snapshot `draft/ASM3_draft_v5.md`. Text identical to v4; an image line `![](../output/tools/figures/...)` sits under the captions of Figures 1.1 and 1.2 so the figures show in a Markdown viewer. Alt text is left empty so the word counter does not count the caption twice. `extract_content.py` now skips `![` lines; the [Insert] marker in the caption still places the figure in Word. Counted words 5,968 (ES 435). Figure 2.1 still has no image.

## v6: Appendix A trade register (8 December 2026)

Snapshot `draft/ASM3_draft_v6.md`. Adds Appendix A, Table A.1: all 16 tickets by ID (time, purpose, trade and rate, forecast and reason, TA levels, outcome), from the trade logs and the transaction history (E58). Section 1.2 now points to it (+8 counted words, 5,976). Build: `landscape_from_heading` set to "Appendix A", so the register prints on landscape pages with a repeated header row; the extractor now strips the `**` that showed in every table caption in Word (Table 1.1 and 2.1 too). Appendices are outside the word count.

## v7: speed of the FX reaction (8 December 2026)

Snapshot `draft/ASM3_draft_v7.md`. Author's proposed lesson ("FX is very volatile and responsive to news, compared with stocks or bonds") reframed: the cross-market comparison was dropped (bonds also react within minutes, Gürkaynak et al. 2020; major FX pairs are usually less volatile than equity indices; no source held). Kept: the euro's move had largely happened within the 15-minute wait, so KN-006 to KN-008 bought after it; about 37% of the rise (1.0800 to 1.08434) had reversed by the close (1.08275); the later drift (Stavrakeva and Tang 2026) is where KN-009 gained. Lesson 1's fix now completes required purchases before a major release or spreads them over the next session. Counted words 6,082.

## Open check: Figure 2.1 and the release-window prices (8 December 2026)

Author chose option A: a member supplies a TradingView screenshot of EUR/USD and USD/JPY (or JPY/USD), 15-minute bars, 19:30 to 23:30 ICT 4 December 2026, saved as `data/screenshots/<initials>_<date>_<time>_EURUSD_15m.png` (and `_USDJPY_15m.png`). Reason: TT's daily screenshots (`tt_20261205_0131_JPYUSD.png`, `tt_20261205_0133_EURUSD.png`, taken 01:31 to 01:33 ICT 5 Dec, before the daily close) show a 4 Dec EUR/USD high of 1.08598, above the fills (1.0840 to 1.0842), and a JPY/USD range of 0.006207 to 0.006230 (USD/JPY about 160.51 to 161.11, +0.13% for the yen). If confirmed by the 15-minute bars, revise: "close to the evening's high" (2.3), "the euro's rise had largely happened within the 15 minutes" (2.4, lesson 2, v7), "USD/JPY rose from about 160.4" and "the yen ... closed about 0.2% weaker" (2.2 and wherever repeated). The −204.00 paper loss is unaffected (close 1.08275 below the fills). TradingView is a different feed from StockTrak; the platform quotes stay the record for fills.

## v8: Figure 2.1 and the release-window corrections (8 December 2026)

Snapshot `draft/ASM3_draft_v8.md`. Figure 2.1 built from kn's 15-minute TradingView screenshots (`output/tools/figures/fig2_1_payrolls_15m.png`; live-price tags from 8 Dec masked; axis in UTC, caption says so). The bars overturned two claims: (1) the yen did not "fail to strengthen": JPY/USD rose about 0.3% in the release bar and kept most of it (USD/JPY about 161.1 before, not 160.4); (2) the team did not buy "near the evening's high": the spike to about 1.0860 had partly reversed when KN-006 to KN-008 filled at about 1.0841, near the top of the later range. Rewritten: 2.2 (prices, explanation, interlinkage), 2.3 (KN-006 to KN-008, KN-004 now moved from about −76 to +30), lesson 2, Conclusion, 1.5, 1.3 carry (the theory worked on the release day). Added ICE and UTC to the abbreviations. Evidence row E59; E50 annotated. The open check from v7 is closed. Counted words 6,347.

## v9: refine cycle 3 (8 December 2026)

Snapshot `draft/ASM3_draft_v9.md`. Record `ASM3_refine_c3_stage2.md` (outcomes plus the polish notes for the trim run). Event finding restated in the ES, lesson 2 and the Conclusion; waiting rule credited (USD 284, E60); KN-004 upside sized (USD 614, E60); lessons added to the ES; price sources named in 2.2. Counted words 6,497 (ES 512). Author: polishing is deferred to the trim; the Word build is done only at the end.

v9 amended in place (author's instruction, 8 Dec): Figure 2.1 rebuilt from clean TradingView snapshots (`data/screenshots/kn_20261208_2207_EURUSD_15m_UTC.webp`, `kn_20261208_2206_JPYUSD_15m_UTC.webp`; account-name header cropped off); the figure's source line now cites them. Readings unchanged (E59).

v9 amended in place (author's instruction, 8 Dec): Appendix B added, Figure B.1, the StockTrak leaderboard at 13:35 ICT 8 Dec cropped to the ranking table (`output/tools/figures/figB_1_leaderboard.png`, from `data/screenshots/kn_20261208_1335_StockTrak_leaderboard.webp`, E38). Cited in the ES and in 2.3 (+8 counted words, 6,505). Appendices are outside the count; the caption and source note are in the appendix.

v9 amended in place (8 Dec): Appendix C, data sources for the zone app (FRED H.10 vs Alpha Vantage FX_DAILY: what, why, five limits), pointer added in 1.2 (+2 counted words, 6,507). Facts from `trading/README.md`, `trading/fx_ta/fx_ta.py` (25 requests a day, 5 a minute, 100 bars), `trading/daily/07122026/07122026_trade_reviews.md` (stale-price override). Alpha Vantage is described as a tool input, not cited as evidence, so it has no reference entry (CLAUDE.md: never cited); the author may want an entry instead (check RMIT Easy Cite).

v9 amended in place (8 Dec): Alpha Vantage cited in Appendix C, "(Alpha Vantage n.d.)", with a reference entry (documentation page; author to confirm the title and the limits; the site is blocked from the cloud session). CLAUDE.md locked fact and decisions log updated. Counted words unchanged (citations are in the appendix).

## v10 (9 December 2026): refine cycle 4, rubric fixes

Source: `ASM3_refine_c4_rubric.md` (v9 marked against each criterion's HD descriptor). Applied:
- C1a: 1.1 defines the global, national and local levels in one sentence.
- C1b: new closing paragraph in 1.1 on stakeholder perspectives (Head of Finance's stewardship of the parent's money, the supplier and lessor paid in their own currencies, Chinese exporters, carry traders); facts already in the report or the team outlook.
- C1c: the ES gives the reason for weighting national policy above the global trend (Japan had intervened; the PBoC controls the fixing) and the priority of cost certainty.
- C2a: each theory paragraph in 1.3 ends with "The enhanced rule is ..." (carry with an intervention overlay; managed float read for pace; multi-part surprise with a mixed row and a futures-path check); 1.3 opener says so.
- C4b: 10 generic "(team records)" citations replaced with the specific record (team outlook, yuan view card, daily forecasts, trade log, team review and trade reviews of 7 December, team working rules, leaderboard screenshot); 15 remain where no narrower record applies.

Words: 6,869 counted (+362 on v9), ES 540 (+28). Open for the trim: 1.5's "local constraints, those set for Corporation 5 itself" now repeats the 1.1 definition. Author items unchanged: C2b (teammates' Assessment 2 lines), C3a (retrieval R1).

## v11 (9 December 2026): payrolls consensus sourced

- 2.1: the consensus sentence now cites Butters (2026), FactSet's median of 25 estimates (+90,000, range 70,000 to 210,000; unemployment 4.1%), page text supplied by the author. The unchecked "80,000 to 92,000 across surveys" range and the Reuters mention are removed. New finding: the actual −6,000 fell below the lowest of the 25 estimates.
- Reference added (Butters J 2026); evidence row E61; source extract `sources/FACTSET-NFP-NOV26_consensus_2026-12-03.txt`; research return updated.
- Still open in 2.2: "The euro had fallen for seven sessions as the Fed's expected path rose [Citation Needed: Reuters report of 4 December, retrieval R1]". FactSet does not cover it. Options: cite a dated source for the euro's run of losses, or count the sessions from the FRED H.10 series, or cut the clause at the trim.
- Words: 6,880 counted (+11).

## v12 (9 December 2026): Assessment 2 evidence for the yen and the pound (C2b)

- 1.1: the sentence saying the other members' Assessment 2 forecasts "were not recorded as cards" is replaced by their conclusions, as relayed by kn: USD/JPY slight fall, about 160.7 to about 157 by early March 2027; GBP/USD slight fall, near-term downtrend. Both directions held in the window (yen: Table 1.1; pound: about 1.30 to 1.307 on 1 to 2 Dec to 1.29874 on 8 Dec). The three-month levels are not tested. Three of five pairs now have named Assessment 2 evidence (yuan, yen, pound).
- Cited as "members' Assessment 2 forecasts, as supplied to the team"; no ASM2 text copied (CLAUDE.md rule). Evidence row E62 (REPORTED).
- Confirmed (kn, 9 Dec): the lines are copied from the teammates' own responses and both agree to be cited this way (decisions log). Still to record: which member wrote which forecast, for the interview notes.
- Words: 6,991 counted (+111).

## v13 (9 December 2026): euro's run before the release, from H.10

- 2.2: "The euro had fallen for seven sessions ... [Citation Needed: R1]" was wrong. The 4 December forecast's "seven straight losses" described GBP/USD; the euro line there says "a sixth straight weekly loss". The H.10 noon buying rate shows the euro fell on each of the five trading days before the release, from 1.0979 (25 Nov) to 1.0819 (3 Dec), about 1.5% (E63). Sentence rewritten and cited to Board of Governors of the Federal Reserve System (2026c), new reference entry.
- Data saved: `data/fetched/H10_hist_dat00_eu_release_20261207.htm` and `data/fetched/FRED_DEXUSEU_20261015_to_20261204.csv` (identical values).
- Network: new personal environment FMI-A3 (allows www.federalreserve.gov and fred.stlouisfed.org); this session switched to it.
- Retrieval R1 is now fully resolved. One [Citation Needed] remains: ISM and MoF readout (R3, R4) in 2.2.
- Words: 7,018 counted (+27).

## Executive Summary candidate for the trim (9 December 2026)

Author-reviewed wording for Phase B (100 to 150 words; the lesson sentence was cut by the author as vague):

> The team's account rose from USD 5,000,000 to USD 5,002,035.50 (0.04%) over 16 transactions, first of the eight teams shown. All three required purchases were completed by 4 December, and buying the yen early saved about USD 2,150, the main source of the gain; the speculative positions lost USD 34 before fees. A stronger global dollar reached each currency through national policy: Japan's intervention record supported the yen and the PBoC's fixing slowed the yuan. Because the parent company needed certain payment costs, the team bought both currencies early, spread the euro and otherwise held dollars. The US employment report showed that a surprise moves currencies within minutes, while national policy decides how much of the move lasts.

## v14 (9 December 2026): fundamental analysis leads in the framing

- Check (author asked whether the report leans to TA): v13's paragraphs are about 70% mainly FA, 6% mainly TA, 25% mixed; FA terms appear 208 times against 74 for TA. The TA impression came from Figure 1.2 (a TA chart), the 1.4 opener and Appendices A and C.
- 1.4 opener now leads with FA: "the forecasts and events decided when positions opened, while TA was used more to set exits and to refuse entries than to trigger them".
- Figure 1.2 caption: "The yen card set the direction and TA set the targets for the yen purchase KN-004".
- Trim rule (Phase B): keep the FA-to-decision links (card or forecast named for each decision; "TA never chose the direction"). Cut TA mechanics first: Fibonacci, ATR and EMA detail in 1.2 stage three, Appendix C length, then the later 1.4 sentence that repeats the new opener ("TA therefore worked as designed ... decided when most positions opened").
- Words: 7,574 counted from the Executive Summary (ES 540 included; +16 on v13).

## v14, continued (10 December 2026): group voice in 1.1

- 1.1: "it carried the author's Assessment 2 forecast" now reads "it carried a member's Assessment 2 forecast" (author: this is group work). No other "author" mention in the counted text. Amended in place (author, 10 Dec): "Two other members forecast USD/JPY and GBP/USD" now reads "Other members forecast ...", because the team has three other members and one view was duplicated. The earlier v14 and v15 are merged into one file named v14 (author); both earlier states stay in git history.
- Words: 7,574 (unchanged).
- In place (10 Dec, author): 2.3 now says what the euro test tested (drift against reversal; card signal alone against the zone rule) and that its exit checked the "broken floor becomes a new ceiling" principle (November low near 1.0880; band 1.0872 to 1.0888; KN-010 at 1.08712; 1.08668 next morning). Worded so the pre-registered hypothesis (drift) stays distinct from the exit rationale, which the team recorded as a lesson on 7 December. Evidence E64.

## v15 (10 December 2026): event finding corrected against the prices

- Check (author): did the yen hold and the euro reverse? On the release night, yes, measured from each peak: the euro kept 45% of its rise to 1.0860 by the close, the yen 64% of its rise to 0.006230 (E65). v14's "more than a third reversed" used the 20:45 level, on which the euro kept 62%, so "only the yen kept most" was inconsistent. Over the window neither reversed: by 8 December the euro was 0.61% and the yen 0.52% above their pre-release levels, and the euro passed its release-night high on 7 December.
- Fed check (author): the 25 bp rise stayed fully priced, so the release trimmed only the path beyond it, which capped the euro's recovery; the Fed path's small fall had mostly reversed by 8 December while the euro kept rising, so Fed pricing does not explain the later rise (drift).
- Changed: ES sentence; Figure 2.1 caption; 2.2 opening, euro sentence (plus the fully priced Fed clause) and closing paragraph (plus the drift sentences); lesson 2 in 2.4 (three sentences); Conclusion.
- Trim candidate ES (above): its last sentence should read "...while national policy decides how much of the move lasts within the session."
- Words: 7,815 counted from the Executive Summary (+133 on v14).
- In place (11 Dec, author): 2.2 adds that the Fed's actual decision on 9 December (02:00 ICT, 10 December) came after the window closed, so the report's analysis rests only on the almost certain expectation of a rise (author's wording, 11 Dec). Analysis ends at the 12:00 ICT close on 8 December (author, 11 Dec).
- In place (11 Dec, author): 1.1 pound check now uses the H.10 noon rate (1.3020 on 1 Dec) to the StockTrak quote (1.29874 on 8 Dec), about 0.25%; new reference Board of Governors of the Federal Reserve System (2026d), H.10 pound page; evidence E66.

## v16 (11 December 2026): Phase B trim, pass 1

- First of several trim passes (author): 7,856 to 4,251 words counted from the Executive Summary (−46%). Record, section table and R33 check in `ASM3_refine_v16_trim.md`.
- Structure: Trading Strategy now 1.1 to 1.5 (v15 1.4 merged into 1.2; primary task is 1.4, adjustments 1.5). New Appendix D holds the reconciliation; the body keeps the result, valuation time and benchmark.
- ES replaced by the trim candidate (about 120 words).
- Removed with the cuts: the unsourced ISM and MoF specifics (R3, R4 no longer needed); European Central Bank (2026) and People's Bank of China (2015) references.
- Next pass candidates are listed in the trim record.

### v16, continued (11 December 2026): Appendices E to G (in place)
Level 2 detail deleted in pass 1 restored from v15 to Appendices E (strategy detail), F (sources in full) and G (event detail, Table G.1). Five short body pointers; ECB (2026) and PBoC (2015) references restored. Count 4,269 (+18). Record: `draft/ASM3_refine_v16_trim.md`, last section.

### v16, continued (11 December 2026): numbered appendix pointers (in place)
Appendix items numbered (C1 to C3, D1, E1 to E5, F1 to F6, G1 to G4; Table A.1, Figure B.1, Table G.1). Each body claim points to its item (for example "Appendix F1"), and each item names the section it supports ("supports Section 1.3"). The general pointer in 1.3 was replaced by F1 and F2. Count 4,291 (+22).

### v16, continued (12 December 2026): ASM1-lesson fixes folded in (in place)
- Executive Summary: states the condition (early where a currency was expected to strengthen, spread where expected to weaken); ICT and China's central bank spelled out; 149 words.
- Terms at first body use: Fed, PBoC and the fixing, ECB, pips, noon buying rate, StockTrak, support and resistance, priced, random walk, basis point, paper loss, ICE and UTC, FedWatch.
- 2.3 states why the result is given at 13:35 (the platform kept revaluing open positions after 12:00).
- Fee stated as StockTrak's standard USD 10 commission per transaction (author; E67).
- Table 1.1 columns: "Cost if bought at the end of the window" and "Saving from buying early, before fees"; note says the end-of-window quotes were recorded at 09:03 to 09:04 ICT, three hours before the close. Table 2.1: "Relation to the release", "Gain or loss (USD)", KN-006 to KN-008 marked on paper and held.
- Count 4,427 (+136 from 4,291).
- 1.1 (12 Dec): the fixing is quoted in USD/CNY; a lower fixing means a stronger yuan (author request).
- 1.3 (12 Dec): the fixing's gap to press estimates stated as 400 to 500 pips above them, a weaker yuan than expected.
- Quote direction (12 Dec, author approved): 1.1 states the platform's convention (USD per unit; a rise is a stronger currency; USD/JPY and USD/CNY the reverse); 1.1 fixing "fell by only 17 pips, a slightly stronger yuan"; 1.5 "410 pips above press estimates, a weaker yuan than expected"; 2.2 fixing "fell by only two pips". Count 4,515.

### v16, continued (13 December 2026): skill v1.9 gate fixes (in place, author approved)
- Headings in the rubric's words: 1.1 "Currency pairs, market expectations and Assessment 2 evidence"; 1.3 "FX theories: critique and enhancement"; new 1.4 "Risk management" (the former last paragraph of 1.3); new 2.3 "Local, national and global interlinkages" (the former close of 2.2). Old 1.4 and 1.5 are now 1.5 and 1.6; old 2.3 and 2.4 are now 2.4 and 2.5; all cross-references and appendix back-pointers renumbered.
- R36: reasons added for the no-fee extra euro ticket (1.5), the strength of Ca' Zorzi and Rubaszek and Eichenbaum et al. (1.4), and why PN-001 was closed (2.4).
- R39: trade IDs, Fibonacci retracements, ATR, reward-to-risk ratio and the release bar explained at first use.
- R18: Figure 1.2 now has an interpretation sentence (direction from the card; stop 0.006173 and Fibonacci targets from the chart; 1.8 at the second target).
- Count 4,651 (+136).

### v16, continued (13 December 2026): further fixes (in place, author approved)
- Executive Summary: adds the risk view (largest speculative position risked under 0.01% of the account); 144 words.
- 1.1: new Table 1.1 (drivers, expectation, Assessment 2 link, outcome per currency); the required-purchases table is now Table 1.2 (all references renumbered); expectations prose rewritten around the table, carry trade defined there.
- 2.3: new paragraph justifying the perspectives with the event's evidence (Head of Finance, supplier and lessor, carry traders and the PBoC).
- Scenario table for 2.1 held for the author: the 4 December plan's strong row read "above about 150K, or unemployment 4.0% or lower", and the weak row "below about 50K with unemployment 4.3% or more". The outcome (payrolls −6,000, unemployment 4.0%) met the strong row's unemployment condition and half the weak row's, so "every row keyed to the payroll headline" (1.3, 2.1, 2.5) is not exact.
- Count 4,933 (+282). Peer review statement excluded from the count (author).
- Scenario table (13 Dec, approved): new Table 2.1 (plan rows and outcome, from the 4 Dec forecast); decisions table now Table 2.2; 'keyed to the headline' and 'mixed-result row' replaced by 'no rule for conflicting signals' in 1.3, 2.1, 2.4, 2.5. Word count rule confirmed (peer statement excluded). Count 5,135.

## v17 (13 December 2026): split from v16
The in-place edits logged above under "v16, continued" (11 to 13 December) were substantial, so the current text is saved as `draft/ASM3_draft_v17.md` and `draft/ASM3_draft_v16.md` is restored to the trim-pass-1 text (commit 8766313, 4,251 words), which matches `draft/ASM3_refine_v16_trim.md`. v17: 5,135 words. Next: trim pass 2, on the author's confirmation.
- v17 (13 Dec): Appendix H added: the zone app's EUR/USD chart of 7 Dec 20:13 ICT (the only zone-app screenshot in `data/screenshots/`), with pointers from 1.2 and 2.4. Count 5,149.

### v17, in place (13 December 2026): Appendix H app screenshots
- Added H2 and Figures H.2 (Chart, FRED plus Alpha Vantage), H.3 (Plan, same run) and H.4 (Chart, Alpha Vantage only), full page, uncropped, made by running `trading/app/app.R` on 13 December 2026 after the window. Captions and H2 state that they are not records from the trading window. Data files saved by the app are logged in `trading/charts/README.md`. Counted words unchanged (5,149).

### v17, in place (13 December 2026): Executive Summary rewritten and locked
- New summary (150 words by the tool): drops the exact window times, the starting balance, the Appendix B pointer, the risk clause (kept in 1.4) and "completing all three by 4 December"; adds caution (speculative trades needed a forecast and a price zone, two exceptions, PN-001 and KN-009, so only 16 transactions) and the main weakness (release plan with no rule for conflicting signals put the last three euro tickets near the euro's later high). "The gain's main source" because the USD 2,150 yen saving exceeds the USD 2,035.50 net gain.
- Locked by the author: trim pass 2 leaves it alone. Obvious abbreviations (ICT, currency codes) are not spelled out. Count 5,153.

### v17, in place (14 December 2026): source markers confirmed
- ECB (2026): the author's PDF of the account (published 26 November 2026) confirms the deposit facility rate at 2.50% and the decision to keep the three key rates unchanged; URL matches; marker removed.
- Ueda (2026): URL supplied by the author (ko261130a.htm); the Bank of Japan home page (printed 14 December) lists "Speech by Governor UEDA in Nagoya" on 30 November; the speech text was read in full on 8 December; marker removed. www.boj.or.jp is blocked from the session.
- Alpha Vantage (n.d.): page title "API Documentation | Alpha Vantage" and FX_DAILY's latest-100-bars rule confirmed; accessed date changed to 14 December 2026; marker removed. The page states no request limit, so Appendix C3's "25 requests a day and five a minute" is not supported by it (proposal to the author).
- Still open: Anthropic Easy Cite form; Andersen et al. marker.
- PDFs saved in `sources/fetch_pA/`; extracts `sources/AV-DOC_api_documentation_2026-12-14.txt` and `sources/BOJ-HOME_2026-12-14.txt`.
- Andersen et al. (2003): checked against the AER citation the author supplied (vol 93, issue 1, pp. 38-62, doi 10.1257/000282803321455151); entry already matched, marker removed.
- Anthropic (2026) dropped (author): reference entry and the in-text citation in 1.2 removed ("Claude, an AI assistant, re-tested ..."). The cover page AI-use statement still names Claude Code and its purposes. Count 5,151.
- Alpha Vantage limits (author's support-page PDF, 14 December): 25 requests a day confirmed; "five a minute" is on neither page and was dropped from Appendix C3. Two references now: n.d.-a (API documentation, 100 daily bars) and n.d.-b (customer support, 25 a day). C2's USD/CNH now reads as the team's use, since the documentation does not name the pair. No marker remains open in the references.

## v18 (14 December 2026): Table 2.2 rebuilt around exposure to the release
- Author's point: the old Table 2.2 listed three euro tickets and one yen position, so it did not show the effect of the buying decisions. The new table lists every holding exposed to the payrolls release, grouped as required bought before, required bought after, and speculative (held through, closed before, opened after), with the change in value from just before the release to the 4 December close.
- Finding now in the body (2.4 intro): the required currencies bought on 2 December rose by about USD 1,045 that night (yen about 700, yuan about 80, first two euro tickets about 265), against the USD 204 paper loss on the tickets bought after it.
- 2.3: "neither purchase was exposed to it" changed to "their cost was fixed before it" (the holdings did change value).
- Yuan levels from the author's TradingView CNHUSD 15-minute screenshot (E68). The yuan's close is taken from the same chart, not StockTrak's 0.149941, because the two feeds differ by about 0.2% for the yuan and mixing them would overstate the move. Before-release levels are chart readings, so the table says "about".
- Count 5,224 (+73: table +15, prose +58). Trim pass 2 waits for the author.
- 14 Dec (in place, v17 and v18): 1.1 now gives the reason the pound and the Australian dollar were not traded: not required by the case, and both expected to weaken against a firm dollar, so the buy-only rule kept the team in US dollars. Replaces "Forecasts for GBP/USD and AUD/USD gave no reason to buy either currency." (+16 words). Trim pass 2 may move their Table 1.1 rows and the 0.25% clause to an appendix; this sentence stays.
- 14 Dec (in place, v18): PN-001's loss trimmed from three places (author): 1.2's opening (forward reference to the USD 119 loss removed; the trade-ID definition moved to KN-004's first mention), 1.2's in-practice paragraph ("Only PN-001 entered inside a zone" removed; 2.4's zone test keeps the point), and lesson 3 (amounts removed, pointer to 2.4). The loss stays in Table 2.2, the 2.4 explanation and the Conclusion's "except PN-001".
- 14 Dec (in place, v18): 1.2's third stage now states how the levels were set (author): entry zone 38.2% to 61.8% Fibonacci retracement of the latest move in the forecast's direction, checked against support and resistance, entry at 50%; stop half an ATR (14-day) beyond 61.8%, or a full ATR on close-only data; target at the high or low where the move ended (as coded in `trading/app/ta_core.R`). The KN-004 and KN-009 exceptions are not described here (author). +52 words.
- 14 Dec (in place, v18): Appendix H3 added (author): full method of the zone app in ten steps (ATR, swing highs and lows with three days either side, the latest move, Fibonacci zone and entry, support and resistance, confluence and filters, stop, target, reward to risk and size, verdict), checked line by line against `trading/app/ta_core.R` and `trading/fx_ta/fx_ta.py`. Body pointer in 1.2: "full method in Appendix H3" (+5 counted words). Count 5,263.

## v19 (15 December 2026): team comments on v17 applied
- Applied every comment marked Apply or Partly in `draft/ASM3_v17_comments_response.md`, as recommended there, and the author's two decisions (glossary stays in the front matter; lessons 1 and 2 merged, "no forecast, no trade" is now the second lesson).
- Moved, not deleted (R36, v1.9.2): pound outcome to new Appendix E6 (named in 1.1); Eichenbaum to Appendix F2 (already there; 1.4 points to it); time stop to E3; 50 basis point probabilities and the Fed decision date to G2; feed caveat, previous-day releases and the inference note to G3. Appendix F5 relabelled "first lesson".
- Corrected: 2.3's first paragraph said the early yen and yuan purchases were not exposed to the release; it now says their cost was fixed before it (consistent with Table 2.2).
- Not applied (still open): #18 meeting dates (needs an ECB calendar reference), #69 expected-return benchmark (no target recorded).
- Count 4,860 (−403 from v18). Trim pass 2 waits for the author.

### v19, in place (15 December 2026): decided comments #18 and #69 (author: into v19, not a new version; v20 withdrawn)
- #18 (author: add): 1.1 now reads "sooner, on 9 December against 17 December for the European Central Bank (ECB) (European Central Bank 2026b; Appendix E1)". New reference: the ECB meeting calendar (`sources/ECB-CAL_...`, decision and press conference 17 December). The October account is relabelled European Central Bank (2026a). "ECB rise already priced" not added (no source).
- #69 (author: option A): no target return was recorded; the author's view is that an exact FX target is hard to set and would weaken the report. 2.4 now names the buy-at-the-end comparator as the measure of the strategy (USD 2,447 before fees, Table 1.2).
- Count 4,901 (+41). Trim pass 2 waits for the author.

### v19, trimming guide (15 December 2026)
- `docs/ASM3_trimming_guide.md` ranks 42 points of v19 for trim pass 2: ranks 1 to 28 stay in the body (about 1,085 words with the locked ES); Table 1.1, Table 2.2, Figures 1.1 and 1.2 and the side checks (ranks 29 to 42) move to appendices or are deleted as repetition. No teammate comments since the v17 set.

## v20 (15 December 2026): trim pass 2 checkpoint
Snapshot `draft/ASM3_draft_v20.md`, 1,586 words (ES 150 still locked text). Record: `draft/ASM3_refine_v20_trim.md` (guide check, R33 check, numbers and citations, proposed 100-word ES, what the final cut needs). Open: author's choice of route to 1,100 (cut coverage, very dense, or about 1,200); approve the proposed ES; restore four points flagged by R33 (why this event, perspectives test, 16 transactions, Fibonacci definition).

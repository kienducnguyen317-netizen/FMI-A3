# ASM3 trimming guide (not part of the report)

This guide lists the analysis, discussions, evidence and points worth keeping when the draft is cut to 1,000 words (ceiling 1,100). It is built on `draft/ASM3_draft_v19.md` (4,901 counted words, 15 December 2026). Re-check ranks and locations at every new version, and add every new teammate comment that touches the trim to the comments section below.

Template: assignment-repo-package skill (version uploaded 15 December 2026), `assets/templates/draft/trimming_guide.md`. It is kept in `docs/` rather than `draft/` (author, 15 December 2026).

## Rules
- Rank 1 is the most important. No two points share a rank.
- Rank by what the brief and rubric reward (the basic questions BQ1 to BQ11 in `docs/ASM3_report_plan.md`, then the HD wording of Criteria 1 to 3), then by how much the thesis depends on the point.
- When the word count cannot hold everything, higher-ranked points stay in the body. Compress, move or cut from the bottom of the list up.
- A high-ranked point is never moved to an appendix or cut to save a lower-ranked one. It may be tightened, as long as its reasoning and evidence stay clear.
- Appendices hold raw data, screenshots, full tables, calculation workings and whole optional points (report-instructions R36). The reason behind every point kept in the body stays in the body; an appendix pointer never stands in for it.
- When moving, move optional extras first (extra scenarios, figures, side checks and variants, secondary sources making the same point): each goes whole, complete with its own reasoning, and is named in one line of the body that is complete without the appendix. Delete an extra only if it adds nothing even as supporting material; delete repetition. Never move or cut a basic question, an element of the HD descriptor or the reason behind either. In a market or trading analysis every required analytical step stays in the body.
- **Fixed before any trim:** the Executive Summary was locked at 150 words (author, 13 December 2026) and was unlocked on 15 December 2026 to about 100 words; the glossary stays in the front matter (author, 15 December 2026); obvious abbreviations (currency codes, US, ICT, UTC) are not spelled out; every other technical term is defined at first use in the body (R39).
- **Order of work (R36):** move optional extras, delete repetition, then compress wording. Run the R33 compression check against v19 after the trim, and record the trim in `draft/ASM3_refine_v20_trim.md`.

## Word budget for the trim

Count rule: everything from the Executive Summary to the end of the Conclusion, including headings, body tables and captions; the peer review statement is excluded (author, 13 December 2026). Command: `python3 output/tools/wordcount.py draft/<file>.md --start "Executive Summary" --end References`.

| Part | v19 | Target | Notes |
|---|---|---|---|
| Executive Summary | 150 | 150 | Locked |
| Section 1 prose (with its headings) | 2,246 | about 385 | Ranks 1 to 26 below; shorten the subheadings (for example "1.5 The primary task") |
| Section 2 prose (with its headings) | 1,760 | about 360 | Ranks 1 to 26 below |
| Conclusion | 192 | 45 | Rank 21 |
| Body tables and captions | 553 | about 145 | Table 1.2 and Table 2.1 compressed, Figure 2.1 caption shortened; Table 1.1, Table 2.2 and Figures 1.1 and 1.2 move to appendices |
| **Total** | **4,901** | **about 1,085** | Aim at 1,080 or below to leave a margin; if over, work up from the bottom of the ranked list |

The cut is severe: about a sixth of v19's prose survives (body points total about 705 words of prose plus about 40 of headings). Most body points become one or two sentences that keep the claim, the evidence and the reason; the longer versions move to the appendix named beside each.

## Ranked points

Section numbers refer to v19. "Body" words are the target after the trim.

| Rank | Point to keep (analysis, discussion or evidence) | Section | Why it matters (rubric criterion) | Approx. words (v19 → target) | After trim (body / appendix / cut) |
|---|---|---|---|---|---|
| 1 | Primary task answered: yen and yuan bought early (cards expected them to strengthen), euro spread (card expected it to weaken); 11 tickets, USD 731,082.75 plus USD 110 fees; early buying beat buying at the end of the window by USD 2,447 before fees, the main source of the gain; yen right, yuan right in direction but held by the PBoC, euro saving despite a wrong card | 1.5 | BQ6; C2 (expectations into decisions); ES depends on it | 230 → 45 prose plus Table 1.2 | Body |
| 2 | Table 1.2, now Table 1.1 (required purchases: tickets, cost, fees, cost at the end of the window, saving) | 1.5 | BQ6 evidence; C4 | 75 → 55 | Body: drop the dates column, shorten the source note to one line; the rounding margin and the 09:03 to 09:04 quotes move to Appendix D |
| 3 | The event and its surprise: payrolls −6,000 against a consensus of +90,000 (FactSet median, range 70,000 to 210,000), below every estimate; the rest mixed (unemployment 4.0% against 4.1%, earnings 0.2% against 0.3%, revisions −78,000) | 2.1 | BQ8; C3 "significant market event" | 200 → 40 | Body: keep the headline, the consensus and the mixed signal; the labour-force detail and the estimate range move to Appendix G1 |
| 4 | How the surprise reached the currencies: the Fed's December rise stayed fully priced, so only the path beyond it moved (two-year yield −7 basis points); the euro rose about 0.5% and kept under half, the yen about 0.35% and kept about two thirds, the yuan barely moved because of the fixing | 2.2 | BQ8; C3 "excellent analysis"; ES depends on it | 250 → 45 | Body; the bar-by-bar levels stay in Appendix G3 |
| 5 | Diverse perspectives: the Head of Finance needed certain costs first, and the currency risk sat with Corporation 5; exporters' year-end conversion supported the yuan; carry traders would buy yen back on a BoJ rise; tested in 2.3 (the yen kept more where carry traders faced a BoJ rise and intervention, the yuan stayed still under the fixing) | 1.1; 2.3 | C1 HD "justifies the application of the related diverse perspectives"; teammate comments #22, #60 | 200 → 90 in 2.3 plus clauses in 1.1 | Body: 2.3 restored to about 90 words (C1 check, 15 Dec); 1.1 keeps why Corporation 5 carries the risk and names the national authorities |
| 6 | Interlinkage chain: the global dollar and Fed path reached the euro and yen within minutes; national policy (Japan's intervention threat and the BoJ path, the PBoC fixing) decided what lasted; locally, the early yen and yuan had their cost fixed before the release while the euro tickets bought after it carried its effect | 1.1 three-levels paragraph; 2.3 | C1 HD ("explains the interlinkages"); ES sentences 4 and 5 | 290 → 45 | Body: define the three levels once in 1.1, apply them once in 2.3; delete the repeat |
| 7 | The costly decision: the last three euro reserve tickets bought 19 to 21 minutes after the release, near the top of the later range, a paper loss of USD 204 by the close; the plan had no rule for conflicting signals, so the weak row was chosen from the euro's price | 2.1 close; 2.4 | C3 "analysis of trading decisions"; ES "main weakness" | 180 → 40 | Body |
| 8 | Table 2.1 (release plan rows and the outcome) | 2.1 | Evidence for rank 6 and lesson 1; the scenario table R37 expects; teammate comment #53 | 126 → 70 | Body: shorten the condition cells; delete prose that restates the rows |
| 9 | Lesson 1, timing around a release: the market priced the release within 15 minutes, inside the waiting period; the headline is not enough (Gürkaynak, Kısacıkoğlu and Wright 2020, yields not currencies); jumps are fast (Andersen et al. 2003, foundational, predates the euro); so state which signal decides, buy required currencies before the release or in the next session, and size any reaction to the futures-implied path | 2.5 | C3 "insightful lessons supported by evidence"; C2 source evaluation (R32) | 230 → 55 | Body: keep one evaluating clause per source; full evaluations in Appendix F4 and F5 |
| 10 | Expectations at the start and the Assessment 2 link: yuan modestly stronger (exporters' year-end dollar sales, fixing drifting lower; view card USD/CNY 6.64); yen small gain (intervention near 160, expected BoJ rise; member's forecast about 157); euro flat to weaker (Fed rises sooner and from a higher level, 9 December against the ECB's 17 December) | 1.1 second paragraph | BQ4; C2 "evidence from Assessment 2" and "market expectations" | 190 → 40 | Body: the Assessment 2 levels move into this paragraph from Table 1.1 |
| 11 | Interest-rate differentials and carry: kept the team out of speculative euro and held KN-004 to half the deal limit; failed on the yen's resilience because intervention risk and the BoJ path offset the rate gap; enhanced rule (set aside a carry signal when intervention is recent, credible and unpriced) | 1.3 | C2 "relevant FX theories", critique and enhancement | 130 → 30 | Body |
| 12 | Expectations theory: currencies move on the unexpected part; the Fed rise and the BoJ rise were priced, intervention was not, so KN-004 had an asymmetric payoff (loss capped by the stop, 1.8 times the risk at the second target); failed on the mixed release; enhanced rule (measure the surprise across all parts, name the deciding signal, check the futures-implied path) | 1.3 | C2 "market expectations"; links to rank 8 | 200 → 35 | Body: state the USD 338 and 1.8 once (here), not in 1.2 and 1.4 as well (teammate comment #42) |
| 13 | Managed float: the PBoC fixing and the 2% band (People's Bank of China 2014); Jermann, Wei and Yue (2022) explain about three quarters of daily fixing changes, sample ends 2020; the fixing sat 400 to 500 pips above estimates (inference beyond the paper); right on direction and slow pace; enhanced rule (buy a required yuan amount early only if the fixing's pace points to a meaningful move) | 1.3 | C2 theories and source evaluation (R32) | 190 → 30 | Body; the fixing-gap detail moves to Appendix F1 |
| 14 | How a trade was made: fundamental analysis set the direction on a dated view card (buy only when the card expected strength, no short selling); technical analysis set the levels in that direction (Fibonacci 38.2% to 61.8% zone, entry at 50%, stop beyond 61.8% by an ATR buffer, target at the end of the move; full method in Appendix H3); risk rules (reward-to-risk at least 1.5, USD 10,000 cap, no order 30 minutes before or 15 after a major release); Claude re-tested the cards and drafted notes, members placed every order | 1.2 | BQ5; C2 "integration between analysis and trading decisions"; AI-use disclosure | 480 → 35 | Body: one sentence per stage group; define Fibonacci, ATR and reward-to-risk at first use (R39) |
| 15 | Risk management: views sized small because no theory forecasts reliably over five sessions (Ca' Zorzi and Rubaszek 2020, PPP beats a random walk but a tenth of the adjustment in six months, does not test a horizon this short); the cap was 0.2% of the account; a wrong view could not threaten the corporation's capital | 1.4 | C2 "sound risk management"; reason for sizing (R36 keeps it) | 139 → 25 | Body: the cap and stop rules are named, not restated |
| 16 | Speculative results and lesson 2, "no forecast, no trade": closed speculative positions lost USD 34 before fees, all from PN-001, opened without a card; the registered test gained; the checks that enforced the rule also slowed entries (11 of 16 transactions met requirements, three opened a short-term view), fewer than the lecturer's "as many as possible" | 2.4; 2.5 | C3 lessons; ES "cautious ... only 16" | 130 → 25 | Body |
| 17 | Adjustments during the window, each on information rather than a loss: euro purchases brought forward after the release; yuan card weakened on 7 December (fixing about 410 pips above estimates); euro card revised 16:05 ICT 7 December, which led to the test | 1.6 | BQ7 | 131 → 20 | Body |
| 18 | The registered euro test KN-009 and KN-010: drift or overshoot after the surprise; target at the broken November low near 1.0880 (a broken floor becomes a ceiling); +USD 85.00; one observation; it broke two rules (size EUR 50,000 against 10,000 registered; reward-to-risk 0.87 against 1.5) and the gain excuses neither | 2.4 | C2 risk (breaches disclosed); C3 decisions; ES "two exceptions"; teammate comment #67 | 190 → 25 | Body: the band detail moves to Appendix H |
| 19 | KN-004 held under the rules: the release moved it from a paper loss of about USD 76 to a gain; stop not reached; +USD 164.32 at 09:04 ICT 8 December, about half the USD 338 at risk | 2.4 | C3 analysis of decisions | 75 → 15 | Body |
| 20 | Persistence: by 8 December the euro stood 0.6% and the yen 0.5% above their pre-release levels; Stavrakeva and Tang (2026) find delayed responses to past news (monthly and quarterly data, so they support the drift, not one evening's size) | 2.2 | C3 evidence; source evaluation (R32); links lesson 1's last clause | 110 → 20 | Body |
| 21 | Conclusion: answers in order (strategy from the cards, early buying as selective hedging and the source of the return, small speculative losses, the event's transmission and the national ranking, local choice), then the limit (five sessions, one observation of each decision type) | 3 | BQ11; C4 | 192 → 45 | Body: delete the repeated USD figures (repetition, R36) |
| 22 | Assessment 2 forecasts tested on direction, not level: yuan direction held but slowly (fixing −17 pips); yen as forecast; euro the one view contradicted | 1.1 last paragraph | C2 "evidence from Assessment 2"; teammate comment #20 | 70 → 15 | Body |
| 23 | Zones tested against the team's own fills: the only entry inside a zone lost, the two exception entries gained; three trades are too few to judge entries; the measurable contribution was the exit levels; the checks refused three entries on 7 December | 1.2; 2.4 | Locked strategy basis (zones tested against fills); C2 critique; teammate comments #29, #68 | 110 → 15 | Body |
| 24 | Benchmarks: against holding USD 5,000,000 in cash the account gained USD 2,035.50 (0.04%), stated at the 13:35 ICT screenshot; the strategy's own measure is buying at the end of the window (USD 2,447, rank 1) | 2.4 close | C3 "critically evaluates performance"; teammate comment #69 | 95 → 20 | Body: the reconciliation stays in Appendix D1 |
| 25 | Selective hedging: Adam, Fernando and Salas (2017), peer-reviewed, gold miners, so it supports the principle only; the Conclusion calls early buying a view | 1.5 | C2 source evaluation (R32); Conclusion depends on it; teammate comment #49 | 55 → 15 | Body |
| 26 | Quote convention (the platform quotes each currency in US dollars, so a rise means a stronger currency; USD/JPY and USD/CNY read the other way) and pair rationale (the case fixed EUR/USD, USD/CNH, USD/JPY; CNH stands for CNY; pound and Australian dollar expected weaker, so the buy-only rule kept the team in dollars, Appendix E6) | 1.1 | BQ3; C4 clarity (every rate is read through it); teammate comment #13 | 100 → 30 | Body |
| 27 | Figure 2.1 (EUR/USD and JPY/USD 15-minute bars around the release, fills marked) | 2.2 | C3 evidence; C4 "tables and figures where appropriate" | 42 → 20 | Body: caption shortened to one line; the feed and time-axis note to Appendix G3 |
| 28 | Early holdings exposed to the release: the yen, yuan and first euro bought on 2 December rose about USD 1,045 that night (Table 2.2) | 2.4 | C3 analysis; supports rank 1 | 40 + Table 2.2 (139) → 15 | Body line only; **Table 2.2 moves to Appendix G** (first to return if words free up) |
| 29 | Table 1.1 (drivers, expectations, Assessment 2 link, outcome by currency) | 1.1 | C2 evidence, but rank 9 carries its content in prose | 123 → 0 | **Appendix E** (beside the view cards), named in rank 9's sentence |
| 30 | Figure 1.2 (KN-004 zone on the TradingView chart) | 1.2 | Illustrates rank 13; the prose states the method | 25 → 0 | **Appendix H** with H.1 to H.4, named in one body clause |
| 31 | Figure 1.1 (five-stage process diagram) | 1.2 | Illustrates rank 13 | 20 → 0 | **Appendix H** (or C), named in one body clause |
| 32 | Deal limits forced at least 11 tickets, so USD 110 of fees was the minimum (StockTrak's standard commission of USD 10 per transaction) | 1.5 | BQ6 cost; local constraint (C1) | 45 → 0 in prose | Covered by Table 1.2's fee column and one clause in rank 1; full point to Appendix E5 |
| 33 | Waiting rule still helped: buying at the spike's high would have cost about USD 284 more | 2.4 | Side check | 25 → 0 | **Appendix G** |
| 34 | Spreading the euro beat buying it all at the first fill (1.08542) by USD 204 | 1.5 | Second comparator (side check) | 25 → 0 | **Appendix D**, beside the Table 1.2 workings |
| 35 | Last euro ticket EUR 50,000 rather than 35,000; USD 271,151 converted against the USD 250,000 minimum, more exposure but no extra fee | 1.5 | Side detail | 50 → 0 | **Appendix E5** |
| 36 | Measure limit: one end price, actual payment dates not given by the case | 1.5 | R04 limitation | 25 → 8 | Body clause in rank 1, if words allow; else Appendix D |
| 37 | The Fed's broad dollar index rose 2.4% between 30 October and 4 December | 1.1 | Number behind the global level (C1) | 20 → 0 | **Appendix E1**; rank 5 names the dollar trend in words |
| 38 | Japan bought about JPY 15.4 trillion of yen from 30 July to 3 August 2026 | 2.2 | Evidence behind the intervention threat | 25 → 0 | **Appendix G** (or E), cited where rank 9 names the threat |
| 39 | October Fed minutes recorded pricing of further rises into 2027 | 2.2 | Background to rank 4 | 20 → 0 | **Appendix G2** |
| 40 | Claude's news checks, often from secondary reports, needed official confirmation | 1.2 | Critique of the AI step | 25 → 0 | **Appendix E3**; the AI-use statement on the cover names the purposes |
| 41 | Time stop and the 11:45 rule (already in Appendix E3) | E3 | Side rule | 0 | Appendix (done in v19) |
| 42 | "Section 1 therefore answers its question" closing line | 1.6 | R02 section close | 35 → 0 | Delete: the Conclusion and the ES answer the question; repetition at this length |

## Re-ranking after the Criterion 1 and 4 check (15 December 2026)

The C1 check (`draft/ASM3_v20_rubric_check_C1_C4.md`) raised the perspectives point from rank 15 to rank 5, because Criterion 1 is 20 marks and the HD wording asks the report to justify the perspectives. Ranks 5 to 14 moved down one. Ranks below 15 keep their numbers. Rank numbers quoted inside the rows and in the comment table below are the old ones, except for #22 and #60. Table numbers in the rows are v19's: v19's Table 1.2 is now Table 1.1, and v19's Table 1.1 is now Table E.1.

## Exemplar techniques for the trim (16 December 2026)

From the second exemplar pass on the peer sample (`docs/exemplars/A3_sample_review_voice_and_flow.md`). These change how a point is written, not its rank; apply them during compression and check each with R33.

| ID | Technique | Where it applies in v20 | Expected effect | Status |
|---|---|---|---|---|
| T1 | Claim-first opener: each subsection opens with its claim in one sentence | All subsections; 2.5 opens with evidence ("both currencies peaked ...") and becomes claim first | Cuts warm-up clauses; marker finds the answer in the first sentence (R02) | Adopted (author) |
| T2 | Counter-weight inside the paragraph: a limitation is a "however" or "though" clause beside its claim | 1.3 (already for expectations theory), 1.4, 2.4, 2.5 | Replaces separate limitation sentences; about 10 to 20 words | Adopted (author) |
| T3 | One plain chance-versus-skill line in the Conclusion; the five-session limit is not repeated elsewhere | Conclusion (kept: "Five sessions illustrate the strategy rather than test it"); remove any restatement in 1.4 or 2.5 | Avoids repetition (R36) | Adopted (author) |
| T4 | Lesson as mistake, cause, fix | 2.5 first lesson: the last euro tickets near the top of the range, because the plan had no rule for conflicting signals, so name the deciding signal and buy before the release or in the next session | Clearer lesson (Criterion 3 "insightful lessons") at the same length | Adopted (author) |
| P1 | Fewer headings: merge 1.4 into 1.2 and 1.6 into 1.5; 2.3 stays (Criterion 1 must be visible) | Section 1 headings | About 10 to 15 words | Proposed, awaiting the author |
| P2 | Required purchases as a share of the account (USD 731,082.75 is 14.6% of USD 5,000,000) | 1.5 | Plus about 8 words; needs a DERIVED evidence-log row | Proposed, awaiting the author |
| P3 | Levels on the chart: Figure C.1 back in the body with entry, stop and targets marked; prose keeps the method only | 1.2 and 1.3 | About 20 to 30 words net | Proposed, awaiting the author |

Guardrails from the sample's faults: no theory named without saying where it helped and failed; no allocation or size without its reason; event reasoning keeps surprise against consensus, priced path, move and what was kept (ranks 3 and 4); the Conclusion answers the questions, not an outlook.

## Teammate comments that bind the trim

The 75 comments on v17 (`v17_comments.docx`, 15 December 2026) were resolved and applied in v19; kn's response file is kept locally and not pushed. The decisions that constrain the trim are:

| Comment | Decision | Effect on the trim |
|---|---|---|
| #0 to #4 | Glossary stays in the front matter (kn) | Not moved; not counted by the team's rule (lecturer question optional) |
| #53 | Table 2.1 stays in the body; the prose that restates it goes | Rank 7 |
| #72, #73 | Lessons 1 and 2 merged; "the lesson rests on one release" removed | Rank 8; the one-observation limit sits in the Conclusion only |
| #22, #60 | Market participants' perspectives stay; repeated perspective sentences go | Rank 5 (raised from 15 after the C1 check, 15 Dec) |
| #67 | KN-009 breaches stay in one sentence | Rank 18 |
| #68 | Zone verdict stays, shortened | Rank 23 |
| #69 | No target return; the buy-at-the-end comparator is the measure | Rank 24 |
| #13 | Quote convention stays, may be compressed | Rank 26 |
| #23 | Trade IDs stay as in the exports | All ranks |
| #38, #48, #49 | Source limits stay, one clause each | Ranks 8, 12, 14, 25 |
| #44 | Eichenbaum et al. moved to Appendix F2 (done in v19) | Rank 14 keeps Ca' Zorzi and Rubaszek only |

### New comments (add below; one row per comment)

| Date | Author | Comment | Ranks affected | Decision |
|---|---|---|---|---|
| | | No new comments since 15 December 2026 | | |

## Checks after the trim
- Every rank 1 to 28 point is in the body, in a sentence that is complete without its appendix pointer.
- Every moved item is named in one body line and appears whole, with its reasoning, in the appendix named.
- The R33 compression check against v19 finds no lost argument and no claim made vague or inaccurate.
- Every number still matches its row in `docs/ASM3_evidence_log.md`; every citation matches the reference list both ways (a source no longer cited in the body or appendices leaves the list).
- The count, run the team's way, is 1,100 or below and is reported with the section split.

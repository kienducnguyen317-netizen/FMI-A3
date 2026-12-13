# ASM1 marking lessons applied to ASM3 (11 December 2026)

Source: the ASM1 results package (68.5/100, Credit), copied to `docs/ASM1_lessons/` (lessons, rubric evaluation, marked rubric text). The annotated ASM1 report (PDF) and the ASM1 workbook stay out of this repository: ASM1 is individual work and this repository is shared with the team and public. The seven marker annotations were checked in the PDF and match `ASM1_rubric_evaluation.md`.

## 1. What ASM1 shows about this marker

All seven annotations are on the body pages (6 to 8); none is on the appendices (pages 9 to 27). Five of the seven ask for a reason that the report had put in an appendix (the midpoint assumption, the risk mechanism, the rate pattern, the tenor notes, the reasons to break a deposit). The other two concern how the body was presented: a table label that could be misread and an Introduction that did not state the decision. The two heaviest criteria were marked at Credit because the body stated conclusions without their reasons ("too abstract. What is NPL?"). The cause was the trim: successive compressions and the decision to accept a dry, dense voice.

**What this means for ASM3:** the marker reads the body only, with the rubric beside it. Appendices are treated as unread. A trading report is at greater risk than ASM1, because FX writing is shorthand by habit (pips, carry, fixing, priced, drift) and because its analysis *is* the thing being marked.

## 2. Rules adopted for ASM3 (also in `CLAUDE.md`, Working rules)

1. **The reasons stay in the body.** Appendices hold only data, records, screenshots and longer versions of points the body already makes in full. A body sentence that points to an appendix must be complete without it. Nothing analytical goes to an appendix.
2. **Trim by cutting points, not reasons.** When words must go, drop a whole point (a pair, a source, a lesson, an adjustment) rather than shorten the mechanism behind the points that stay. A dry, dense voice is no longer acceptable for this report. This overrides the line in `report-instructions` (Section 4, Voice) that allows a dry, dense voice when the word limit binds.
3. **Each factor named in an HD descriptor gets its mechanism in the body:** what it predicts, what happened, why. This applies even where the conclusion is that it did not apply.
4. **State each assumption with its reason beside the number** (the USD 10 fee, the valuation times, the comparator, the data feed).
5. **Describe the data before explaining them** (Sections 2.1 and 2.2 already do this).
6. **Spell out every abbreviation and technical term at first use in the body,** even though the abbreviations table and glossary exist.
7. **Use table labels that a reader who has not seen the workings cannot misread.**
8. **Do not spend words on precision the rubric does not reward** (unnecessary decimals, exact minutes, second comparators).
9. **The Executive Summary states the decision, the main reason and the condition.**
10. **Final critic as the marker:** read the body only, with the rubric's HD wording beside it, and ask of every claim "is the reason here?"

## 3. Audit of draft v16 against these rules (body only)

Fixes 3.1 to 3.4 and 3.6 were approved and folded into v16 on 12 December 2026 (`draft/ASM3_notes.md`). The fee is StockTrak's standard commission (author). Table 1.1's end-of-window column is the alternative of buying everything at the end of the window. Section 3.5 is left for trim pass 2.

### 3.1 Reasons that sit only in an appendix
| Body place | What the body says | Reason that is only in the appendix | Proposed fix |
|---|---|---|---|
| 2.3, last paragraph | "reconcile with the result of USD 5,002,035.50 at the 13:35 ICT valuation (Appendix D1)" | Why the time is stated: the platform kept repricing open positions after the close, so the result depends on the valuation time (USD 382 lost between 09:04 and 13:35) | Add one body sentence: the platform kept revaluing open positions after the 12:00 close, so the result is stated at the time of the screenshot |
| 1.4, Table 1.1 note | Values "at StockTrak quotes of 09:03 to 09:04 ICT" | Why 09:04 and not 12:00 | State the reason in the note or the text: [author to confirm: the last quotes the team recorded before the close?] |

The other pointers (E1 to E5, F1 to F6, G1 to G4, C1 to C3) were checked. The body sentence carries its reason in each case, and the appendix adds only figures or study detail. **Appendix F must not become the place where the evaluation of a source lives.** Each body sentence on a source keeps its strength and its limit.

### 3.2 Terms used in the body before they are explained
| Term | First body use | Fix |
|---|---|---|
| ICT | Executive Summary | "Indochina Time (ICT)" at first use |
| PBoC, fixing | Executive Summary ("the PBoC's fixing") | "the People's Bank of China (PBoC) and its daily reference rate (the fixing)"; the fixing is defined only in 1.3 at present |
| Fed | 1.1 ("the Fed's rate cycle") | "the US Federal Reserve (Fed)" |
| ECB | 1.1 | "the European Central Bank (ECB)" |
| pips | 1.1 ("17 pips") | "17 pips (0.0017 yuan per dollar)", or give the change as a percentage |
| "priced", "fully priced" | 1.3, 2.2 | "futures prices implied a 99% probability of a rise" at first use |
| random walk | 1.3 | "a forecast of no change (a random walk)" |
| Fibonacci retracements, support and resistance | 1.2 | One clause: levels where earlier moves paused or reversed |
| noon buying rate | 2.2 | "the Fed's daily noon buying rate (its official reference rate)" |
| drift | 2.3 ("drift") | Already glossed by "(drift)" after the description; keep |
| paper loss | 2.3 | "a loss on positions still open (a paper loss)" |
| ICE, UTC, FedWatch | Figure 2.1 source note; 2.4 | Figure note: spell out or drop; FedWatch: "CME Group's FedWatch tool, which converts futures prices into rate probabilities" |

### 3.3 Assumptions without a stated reason
- **USD 10 fee:** stated as an assumption ("if the USD 10 charge applies"), but without its source. Add "(the course deck's fee; not confirmed by the lecturer)".
- **End-of-window comparator for the primary task:** the reason it is the right comparator (the case gives no payment dates) is in the body. Keep.
- **TradingView feed against platform quotes:** the reason is in the body (2.2, last sentence of the second paragraph). Keep.

### 3.4 Labels that could be misread
- **Table 1.1, "Change before fees (USD)":** change from what? Rename it "Value minus cost, before fees (USD)".
- **Table 2.1, "Result (USD)":** mixes closed results and open values. Keep the note in each cell, or split the column into "Closed result" and "Open value".
- **Table 2.1, "Timing":** "Two sessions after" reads as a time. Rename the column "Relation to the release".

### 3.5 Precision the rubric does not reward (candidates for the trim)
These are: USD 162,616.50 and 0.13% (2.3); 0.0062181 in the text; 16:05 ICT (1.5); 1.29874 (1.1); exact minutes in 2.3 ("19 to 21 minutes"); adjusted R² 0.77 (keep "about three quarters"); and the second comparator for the euro (USD 204 against the first fill).

### 3.6 Executive Summary
It states the result, the decision (buy the yen and the yuan early, spread the euro, hold dollars) and the reason (the parent needed certain payment costs). It does not state the condition under which the decision would change. Proposed: add a clause saying that early buying is right when the currency is expected to strengthen, and spreading is right otherwise.

## 4. Changes to the trim plan (pass 2 onwards)

About 3,200 counted words still have to go (4,291 against 1,000 to 1,100). Under rule 2 the cuts come from whole points, not from reasons:

| Earlier pass-2 candidate | Decision now |
|---|---|
| 1. Figures 1.1 and 1.2 to the appendix | **Reversed** for Figure 2.1 and Table 1.1: the event chart and the cost table are evidence the marker grades (C3, C4). Figures 1.1 and 1.2 may still move if Section 1.2 says the process in full in prose |
| 2. The overlap between 1.2 and 2.3 | Keep: this removes a repeated point, not a reason |
| 3. Fold 1.5 into other sections | Keep |
| 4. Shorter lessons 2 and 3 | Change: drop lesson 3 as a separate point (or merge it into 2.3) rather than shorten the mechanism in lessons 1 and 2 |
| 5. Shorter second sentences in source evaluations | **Reversed:** the evaluation is what C2 rewards. Drop a weakly used source instead (for example Eichenbaum et al. beside Ca' Zorzi and Rubaszek, or Andersen et al. beside Gürkaynak et al.) |
| 6. A Conclusion that does not repeat the Executive Summary | Keep |

These are new candidate points to drop whole: the pound and the Australian dollar (1.1), the perspectives paragraph merged into 1.1's three levels, the second euro comparator (1.4), the time-stop sentence (1.5), the KN-009 rule breaches (keep one sentence), and the repeated USD figures in the Conclusion.

Budget check against the course's suggested split (Executive Summary 170, Strategy 290, Performance 400, Conclusion 100; `brief/BAFI3182_assignment_expectations.md` Section 8): Performance Evaluation (C3) keeps the largest share, as in the locked budget.

## 5. What ASM1 says to keep doing
- Documented, verifiable data with dates and times.
- Calculations computed by script.
- Every citation in the reference list, and the reverse.
- Bank-specific, official evidence, which in ASM3 means the platform exports, H.10, CFETS, the Ministry of Finance and CME.

ASM1 also lost 4 marks on its workbook with no comment. The ASM3 counterpart is the two exports (20% each if missing). Questions on these are already on the lecturer list (Q15 to Q22). Ask them before submission.

## 4a. Trim plan checked against report-instructions v1.9.1 (13 December 2026)

v1.9.1 changes only R36: when the limit binds, cut optional extras first (extra scenarios, figures, side checks and variants, secondary sources making the same point), then compress wording, and never cut a basic question (R28), an element of the HD descriptor (R37) or the reason behind either. "Cut whole points" in Section 4 now means whole optional points only. Each pass-2 candidate against the new rule:

| Candidate | Type under v1.9.1 | Verdict |
|---|---|---|
| Pound and Australian dollar (1.1) | Optional extra: no required purchase and no trade | Cut first |
| Weakly used second source (Eichenbaum et al. beside Ca' Zorzi and Rubaszek; Andersen et al. beside Gürkaynak et al.) | Secondary source making the same point | Cut first; keep the evaluation of the source that stays (C2) |
| Second euro comparator (1.4) | Side check | Cut first |
| Time-stop sentence (1.5) | Side check | Cut first |
| Figures 1.1 and 1.2 | Optional figures, if 1.2 states the process in prose | May move; Figure 2.1 and Table 1.2 stay (C3, C4) |
| Repeated USD figures in the Conclusion | Repetition | Cut |
| Overlap of 1.2 and 2.3 | Repetition | Cut the repeat; 2.3 keeps the interlinkages (C1) |
| Lesson 3 as a separate point (2.5) | Lessons learned is a C3 element, but the lessons are its points | Merge, do not drop: the lessons that stay keep their evidence and mechanism |
| Perspectives paragraph merged into 1.1's three levels | Local, national and global interlinkages are C1 | Merge only; all three levels and their mechanism stay |
| Folding 1.5 into other sections | The primary task is a basic question (R28) | Allowed only if Table 1.2 and the direct answer (what was bought, when, why, at what cost against the comparator) stay in one place |
| KN-009 rule breaches (2.4) | Risk management is a C2 element | Keep one sentence naming both breaches |
| Precision items in 3.5 (exact figures and minutes) | Wording | Compress after the extras are cut |

Order for pass 2: extras and secondary sources, then repetition, then merges, then wording. No candidate on the list removes a basic question or an HD element, so the plan stands with the order and the three guards above (lesson 3, perspectives, 1.5).

## 4b. Trim plan revised for report-instructions v1.9.2 (13 December 2026)

v1.9.2 replaces "cut optional extras" with "move them whole to an appendix": each moved extra keeps its own reasoning, is named in one line of the body, and is deleted only if it adds nothing even as supporting material (R07, R36, gate item 30, `formatting.md` appendices). In a trading analysis every required analytical step stays in the body. Section 4a's verdicts change as follows:

| Candidate | Verdict under v1.9.2 | Where it goes |
|---|---|---|
| Pound and Australian dollar (1.1) | Move whole | New appendix item beside the view cards (Appendix C or E), one body line in 1.1 naming it |
| Weakly used second source (Eichenbaum et al.; Andersen et al.) | Move whole with its evaluation, or delete if it only repeats the kept source | Appendix item under the theory critique; the kept source's evaluation stays in 1.3 (C2) |
| Second euro comparator (1.4) | Move whole | Appendix D, beside the Table 1.2 workings |
| Time-stop sentence (1.5) | Move whole | Risk-rule appendix item, one body line |
| Figures 1.1 and 1.2 | Move if 1.2 states the process in prose | Appendix, named in 1.2; Figure 2.1 and Table 1.2 stay (C3, C4) |
| Repeated USD figures in the Conclusion; overlap of 1.2 and 2.3 | Delete: repetition adds nothing even as support | None |
| Lesson 3, perspectives paragraph, folding 1.5 | Unchanged from 4a: merge only, the C1, C3 and basic-question content stays in the body | Body |
| KN-009 rule breaches | One sentence in the body (C2); the full detail may move | Appendix F or G |
| Precision items in 3.5 | Wording, after the moves | Body |

Each move costs a short naming line in the body (about 8 to 15 words), so the net saving per move is smaller than a deletion. Pass 2 should therefore move the larger extras and delete only repetition. Appendices already run A to H, so new items join existing appendices where the topic fits, and the build relabels them in order of first citation.

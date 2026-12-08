# Refine cycle 2, Stage 1: critique of draft v3 (8 December 2026)

Draft: `draft/ASM3_draft_v3.md` (5,339 counted words). Read adversarially against the rubric (four criteria of 20 points each) and the brief, after cycle 1's fixes. Phase A: no cutting for length.

IDs: **R** = rubric gaps, **L** = logic and evidence, **W** = written expression. Figures quoted as new were computed from the platform fills and the trade logs before this critique (see each item).

---

## Rubric gaps

**R1. Criterion 2: "market expectations" means what the market priced, and Section 1 shows only the team's own expectations.**
The HD descriptor lists market expectations separately from Assessment 2 and theory. Section 1 never says what prices already assumed when the trades were made. The trade log records it for KN-004:
- a Fed rise about 99% priced;
- a BoJ rise in December 59% to 93% priced (press, REPORTED);
- intervention not priced, so the payoff was asymmetric.

The asymmetric payoff was the real case for the yen trade. Buying a currency whose upside risk (intervention) was unpriced is a stronger justification than the expected BoJ rise, which was already largely priced.
*Fix:* 1.3, third theory (expectations and surprise). Add what was priced at the start (Fed rise fully priced, CME Group 2026; BoJ partly priced, as reported; intervention unpriced) and say that the strategy traded only the unpriced part. KN-004 is the example.

**R2. Criterion 2: the risk rules are stated but not justified as "sound".**
The USD 10,000 loss cap and the reward-to-risk ratio of 1.5 appear without scale or reason. The draft never says how much was actually at risk. From the log:
- KN-004 used 0.93% of the account;
- its stop (a daily close below 0.006173 JPY/USD) put USD 338.25 at risk, or 0.007% of the account;
- the USD 10,000 cap is 0.2% of the account.

*Fix:* one or two sentences in 1.3 or 1.4. Give the cap and the actual risk relative to the account. Then judge it: the risk was small enough that one wrong view could not threaten the corporation's capital, and small enough that a correct view earned little (KN-004 +USD 164).

**R3. Criterion 2 and the primary task: "lowest possible cost" is judged against one comparator only, and the strongest fact is missing.**
- *Minimum tickets.* The team used the minimum possible number of tickets for each currency under the deal limits: 5 for EUR 250,000, 2 for CNY 1,000,000 and 4 for JPY 50,000,000. Fees therefore could not have been lower, which the draft does not say.
- *Second comparator.* Buying the whole euro reserve at the first fill (EUR/USD 1.08542, 2 December) would have cost USD 271,355.00. The spread purchase cost USD 271,151.00, so spreading saved USD 204.00. This is the comparator that tests the spreading decision itself; the end-of-window price tests only early buying.

*Fix:* add both to 1.5 and name each comparator.

**R4. Criterion 3: no benchmark for the overall result except rank.**
The obvious benchmark is holding USD (zero return): the account beat it by USD 2,035.50. Rank 1 of 8 is a relative benchmark but says nothing about the size of the result. *Fix:* one sentence in 2.3 next to the reconciliation. Say that the account beat holding USD by USD 2,035.50 (0.04%), that it ranked first of the eight teams shown, and that both margins are small against the USD 5 million base.

---

## Logic and evidence

**L1. 1.2 says "TA never chose the direction"; PN-001 contradicts it.** The log shows that PN-001 used the zone app's "EUR gets stronger" option with no card, against the team outlook's "stay in USD". In effect TA chose the direction in that one trade, and it lost USD 119. *Fix:* "By design, TA never chose the direction; PN-001, the one trade where it effectively did, lost USD 119 (Section 2.3)." This also strengthens lesson 3.

**L2. 1.3 says the carry theory "failed to predict the yen's resilience: the yen did not weaken after US data ...".** 2.2 now says that on the day of the release the yen closed about 0.2% weaker. The resilience is over the window, not the day: the yen gained from KN-004's fill to 8 December. *Fix:* "the yen gained over the window despite the rate gap"; drop "did not weaken after US data".

**L3. 1.3: the managed-float theory is applied in one direction only.** The theory pointed to a stronger yuan (buy early) but also to a slow pace, because the PBoC sets the speed (no reason to hurry). The early yuan purchase cost USD 222, which is the second reading proving right. *Fix:* say the theory supported both readings, that the team acted on the direction, and that the pace reading proved right in the window. This is the critical evaluation the HD band asks for.

**L4. 1.3: the third theory (expectations and surprise) has no evaluation.** The paragraph opens "Each theory helped in one part of the window and failed in another", but the third theory gets no "helped" or "failed". *Fix:* it helped by keeping the team out of the 30 minutes before the release; it failed because the rule assumed a one-number surprise, and the release was mixed (Section 2.3). R1's pricing point also belongs here.

**L5. 1.4 promises a test that never comes.** "This weakens the claim that the zones improved entry prices, and it is tested against the fills in Section 2.3", but 2.3 never tests it. *Fix:* add one sentence in 2.3. The only entry made inside a zone (PN-001) lost USD 119; the two entries made outside the zone rule gained (KN-004 +USD 164.32 open; KN-009 +USD 85). With three trades, the fills give no support for the zones improving entries.

**L6. 1.4: "the checks removed bad entries, which explains why losses stayed small" is a causal claim without support.** Losses also stayed small because positions were few and small. *Fix:* "the checks refused three entries on 7 December; together with small position sizes, this kept losses small".

**L7. 1.5: "the single shared account meant that one member's order could not be undone by another" is unclear and unsupported.** *Fix:* "the single shared account meant members had to announce each order in the team chat before placing it, so orders did not conflict (team records)".

**L8. 2.1: "the largest data surprise inside the trading window" is an unsupported comparison.** No other release's surprise is measured; China's trade data and the RBA fell on 8 December. *Fix:* "the window's main scheduled US release, with a dated consensus and team decisions before and after it".

**L9. 2.2: "because no euro-area policy change was in play that evening" is unsupported.** The 4 December forecast lists three ECB speakers that day, at unknown times. *Fix:* "because the release did not change the euro's own drivers".

**L10. 2.3: KN-004 is "up USD 164.32, about half of the risk taken", but the risk is not stated.** *Fix:* "about half of the USD 338 at risk to its stop" (from the log, R2).

**L11. 2.4, lesson 3: the lecturer's request is quoted without a source.** *Fix:* "(lecturer's announcement, 2 December; team records)".

**L12. 1.6: the dropped time stop has no record cited.** *Fix:* cite the team records for 8 December (decisions log or team review).

---

## Written expression

**W1. The Executive Summary states the source of the gain twice,** in its fourth sentence and its last. *Fix:* keep the last (the more precise one) and cut the fourth to the yen figure.

**W2. 1.1's opening question is never answered in Section 1.** Section 1 opens with "how should Corporation 5 buy ... and where should it take a view", but no section close answers it. *Fix:* close 1.6 with the answer: buy the required yen and yuan early and spread the euro; take small views only where the market had not priced a risk; otherwise hold USD.

**W3. Figure 2.1 is still cross-referenced** but does not exist. The decision is open (screenshot or drop).

**W4. Glossary updates for this cycle:** add "asymmetric payoff" and "market estimate (of the fixing)", if they are used.

**W5. Deferred to Phase B:** section balance (Section 1 is longer than Section 2), Executive Summary length (442 words), and short forms.

---

## Overall list, by severity
1. R1 Market pricing and the asymmetric payoff (criterion 2)
2. R3 Minimum tickets and the second euro comparator (primary task)
3. R2 Risk relative to the account
4. L3 Managed float read both ways
5. L4 Evaluation of the third theory
6. L5 Test of zones against the fills
7. L1 PN-001 as the TA-led trade
8. R4 Benchmark against holding USD
9. L2 Yen resilience wording
10. L6 Causal claim about the checks
11. L8 "Largest surprise"
12. L9 "No euro-area policy change"
13. L10 Risk of KN-004
14. W2 Answer to the opening question
15. L7 Shared account
16. L11 Source for the lecturer's request
17. L12 Record for the time stop
18. W1 Executive Summary repetition
19. W4 Glossary
20. W3 Figure 2.1 (open decision)
21. W5 Phase B items

All fixes use the team's records and sources already held; none needs a new retrieval. Proposed: apply all.

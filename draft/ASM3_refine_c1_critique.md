# Refine cycle 1, Stage 1: critique of draft v2 (8 December 2026)

Draft: `draft/ASM3_draft_v2.md` (4,723 counted words, Executive Summary 407 not counted). Read against the brief, the rubric (four criteria of 20), plan v2.2, the evidence log and the cite-audit (`draft/ASM3_cite_audit_v2.md`, items A1 to A10 and U1 to U9, carried in here by reference). Phase A rule: no cutting for length; word count is handled in Phase B.

Item IDs: **R** = rubric-critical, **L** = logic and evidence, **W** = written expression and presentation. Each has its location, the problem, and the proposed fix.

---

## Rubric-critical

**R1. Criterion 2 names Assessment 2 evidence; the draft says it was not used (1.1).**
The HD descriptor for criterion 2 is "critically justifies the trading strategy using evidence from Assessment 2". Section 1.1 ends: "the team decided to use the trading-week forecasts instead ... [AUTHOR DECISION]". A marker reading this finds the HD condition openly unmet. The team's records already contain the link: each view card condensed the member's Assessment 2 forecast. For example, the yuan card KN-USDCNY-v1 condensed the author's Assessment 2 forecast of a slow USD/CNY drift lower (three-month central value 6.64). The trade log also has an `asm2_link` column.
*Fix:* keep the author's decision that the trading-week forecasts set the window's expectations. Add one or two sentences saying that the cards carried each member's Assessment 2 conclusion and that the daily forecasts tested it, with the yuan as the worked example. Remove the bracketed editorial note.
*Needs:* the author's agreement, and the other members' Assessment 2 pair conclusions (one line each), or the yuan example alone.

**R2. Criterion 1 (interlinkages, linked to the Executive Summary) lives only in the Executive Summary.**
The Executive Summary sets out the global (dollar and Fed path), national (MoF and BoJ, PBoC, ECB) and local (Corporation 5's timing) chain. The body then never names the chain again. Section 2.2 analyses exactly these links but does not label them, and the Conclusion does not close them. The HD descriptor asks the report to "justify the application of the related diverse perspectives" and integrate them into the strategy.
*Fix:* in 2.2, say in one sentence per currency which level dominated and why (euro: global Fed path; yen: national MoF and BoJ; yuan: national PBoC fixing). In the Conclusion, close the chain in one sentence. In 1.5, mark the deal limits and the shared account as the local constraints (already present; label them).

**R3. The headline result is not reconciled with its parts (Executive Summary, 1.5, 2.3).**
The report gives +USD 2,447.25 on the required purchases (09:04 prices), −USD 34 on closed speculation, +USD 164.32 on KN-004 (09:04) and USD 160 in fees. Together these make USD 2,417.57, not the headline USD 2,035.50 at 13:35. A marker who adds them up finds a USD 382 gap with no explanation.
The account does reconcile exactly. Cash is USD 4,222,087.57 (USD 5,000,000 less USD 731,082.75 and USD 46,635.68 of purchases, USD 160 of fees and USD 34 of speculative loss). Holdings were valued at USD 779,947.93 at 13:35 (E38). The sum is USD 5,002,035.50. The USD 382.07 gap is the repricing of the holdings between the 09:04 quotes and the 13:35 screenshot.
*Fix:* one reconciliation sentence in 2.3 (or the Conclusion), and a new evidence row E53.

**R4. Criterion 3: Table 2.1 mixes event decisions with non-event decisions (2.3).**
The table is titled "Positions affected by the event", but PN-001 and KN-005 were made on 3 December, before the release, and KN-009 and KN-010 on 7 December. Only KN-006 to KN-008 (purchases after the release) and the decision to hold KN-004 were event decisions. The HD descriptor asks for "excellent analysis of trading decisions" around the event. Blurring which decisions the event drove weakens that analysis.
*Fix:* retitle as "Decisions around the event and speculative results", and add a column marking each row as before, at or after the release. The prose should open with the two event decisions (buy the rest of the reserve; hold KN-004), then the later euro test as the event's after-effect, then PN-001 as the non-event control.

**R5. The plan for the release is asserted, not evidenced (2.3, 2.4 lesson 1).**
"The plan had no row for a mixed result", "the in-line row of the plan suggested" and "the team chose the weak-result row" carry lesson 1. No record is cited.
*Fix:* cite the 4 December daily forecast (team records), or quote its rows in an appendix. This is evidence for criterion 3's "lessons learned supported by evidence".

---

## Logic and evidence

**L1. Contradiction between 1.2 and 1.4.** 1.2 says "Every speculative trade passed through the five stages". 1.4 shows that PN-001 had no card and that KN-004 and KN-009 were exceptions to the zone rule. *Fix:* "Each trade was designed to pass through five stages ... Section 1.4 reports where trades departed from them."

**L2. The Conclusion over-claims.** "The team's trading-week forecasts shaped every decision" is contradicted by PN-001 (no card). *Fix:* "shaped every decision except PN-001".

**L3. Hedging and speculation are framed inconsistently.**
- The Executive Summary says "The result reflects disciplined hedging of known payments more than speculative skill". The Conclusion says the return "came from hedging ... not from speculation".
- Section 1.5, citing Adam et al. (2017), says that timing a hedge on a view is selective hedging, which is a form of speculation.
- The early yen purchase earned USD 2,150 because the yen view was right in direction.
*Fix:* say the gain came from timing the required purchases on the forecasts (selective hedging), a view that paid on the yen and cost a little on the yuan, rather than from the separate speculative positions.

**L4. The euro and yen comparison mixes time points (2.2, 2.4 lesson 2).**
- The draft compares the euro's +0.4% at 20:45 ICT with the yen's move to the close. At the close the euro was up about 0.25% (1.0800 to 1.08275) and the yen about 0.2% weaker against the dollar (160.4 to 160.72).
- "The yen did not move" is therefore inaccurate as stated.
- The "before" levels (about 1.0800 and 160.4) are REPORTED, not platform figures (E50).
*Fix:* compare both at the close, or both at 20:45. Say the yen "did not strengthen and closed slightly weaker", and label the before levels as approximate.

**L5. KN-009's second rule breach is not reported (2.3).** The log records KN-009 as a "test outside the zone rules (no valid leg; bounce 0.86 ATR; RR 0.87)". Its reward-to-risk ratio of 0.87 was below the 1.5 rule. The draft mentions only the sizing breach. *Fix:* add the second breach. It strengthens the "no forecast, no trade" lesson and the critique of process discipline.

**L6. Lesson 3 rests on a placeholder and on two trades (2.4).** The Barber and Odean sentence is unread (cite-audit U7). "No forecast, no trade" is drawn from one loss and one gain. *Fix:* cut the Barber and Odean sentence unless R5 is retrieved, and state that two trades illustrate the rule rather than test it.

**L7. Lesson 2 has no action.** Lessons 1 and 3 say what to do differently; lesson 2 does not. *Fix:* add what Corporation 5 or the team would do: check the change in the futures-implied path (FedWatch) before acting on a headline surprise, and size the reaction to that change.

**L8. Cite-audit items to apply.**
- Adam et al. wording and DOI (A1).
- Eichenbaum et al.: drop "only" (A2).
- Stavrakeva and Tang: "variation", not "changes" (A3).
- CME attribution across 1 to 7 December, with the 8 December reversal (A4).
- CFETS supports the fixings, not the estimates (A5).
- Jermann et al.: label the application as the report's inference (A6).
- BLS: the unemployment rate "was 4.0%" (A7).
- FOMC minutes: "high probabilities" (A8).
- ECB deposit rate of 2.50% from the ECB account (U6).
- "Intervened above about 160" softened (U8).
- Euro expectation rephrased: both central banks were expected to raise rates, the Fed from a higher level (U9).
- Reference entries completed (A10).

**L9. Placeholders that only the author can clear.**
- Consensus and the "seven sessions" line: Reuters, 4 December (U1, U3; retrieval R1).
- Model estimates of the fixing (U2, R2).
- ISM and the MoF call (U4, U5; R3, R4).

*Proposed fallback if not retrieved by the cut-off:*
- **Consensus:** keep "+90,000 (Reuters poll, as reported)" with the Reuters citation once R1 arrives. This is the one item that cannot be dropped.
- **Estimates:** say "weaker than market estimates reported in the press" without the pip number.
- **ISM and the MoF call:** keep the ISM release and the MoF call date as team-record facts with the official sources, or drop the alternative-explanation sentence to one clause.

---

## Written expression and presentation

**W1. Editorial brackets in the body:** two [AUTHOR DECISION] notes, and placeholders in 1.1, 1.3, 1.6, 2.1, 2.2 and 2.4. All must be cleared before Phase B ends (R1, L6, L9).

**W2. Figure 2.1 is missing.** The event analysis has no chart. *Fix:* a member's TradingView screenshot (EUR/USD and USD/JPY, 15-minute bars, about 19:30 to 23:30 ICT on 4 December). Otherwise drop the figure and its cross-reference in 2.2; the numbers in 2.2 carry the point.

**W3. Short forms are used inconsistently.** The text alternates between "Federal Reserve" and "Fed", "Bank of Japan" and "BoJ", and so on. The abbreviations table is excluded from the count, so the counted text can use the short forms from the first use. This will be applied in Phase B.

**W4. Balance against rubric weight.** Section 1 has about 2,700 words; Section 2 has 1,846. In the final version, Section 2 (criterion 3) should be the larger. This is noted for Phase B.

**W5. Executive Summary length.** It is 407 words for a section the brief limits to one paragraph, against a plan budget of 160. This is noted for Phase B, with the global, national and local chain kept (criterion 1 is linked to it).

---

## Overall list, by severity

1. R1 Assessment 2 evidence (needs the author)
2. R3 Reconciliation of the headline result
3. R2 Interlinkages in the body and the Conclusion
4. R4 Table 2.1 and event decisions
5. R5 Evidence for the release plan
6. L1 Contradiction between 1.2 and 1.4
7. L3 Hedging and speculation framing
8. L4 Comparison at mixed time points
9. L5 KN-009 reward-to-risk breach
10. L2 Conclusion over-claim
11. L7 Lesson 2 action
12. L6 Lesson 3 placeholder
13. L8 Cite-audit softenings and entries
14. L9 Placeholders awaiting retrieval
15. W1 Editorial brackets
16. W2 Figure 2.1
17. W3 Short forms (Phase B)
18. W4 Section balance (Phase B)
19. W5 Executive Summary length (Phase B)

## Decisions needed from the author
- **R1:** cite the Assessment 2 link through the view cards (yuan example; other members' pair conclusions if supplied)? Proposed: yes.
- **W2:** Figure 2.1 from a member's screenshot, or drop it? Proposed: get it if possible; drop it at Phase B if not.
- **L9:** accept the fallbacks above if the retrievals do not arrive?

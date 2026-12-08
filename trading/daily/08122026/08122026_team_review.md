# Team review: Tuesday 8 December 2026 (final session; trading ended 12:00 ICT)

Written by kn's session at about 11:55 ICT Tue 8 Dec, from the StockTrak leaderboard screenshot received at 11:51 ICT and both Excel exports (byte-identical to Monday's `data/exports/TransactionHistory_2026-12-07_1.csv` and `TradeNotes_12_6_2026_1.csv`, so no new copy was saved: no trade or note was added today). The leaderboard shows no time; a portfolio screenshot taken after 12:00 would confirm the locked value, and this file is updated in place if it differs.

**Portfolio value:** USD 5,001,689.15 at about 11:51 ICT (screenshot data/screenshots/kn_20261208_1151_StockTrak_leaderboard.png)

- **Leaderboard (VERIFIED, screenshot):** account Han01_Team5, **rank 1 of the 8 teams shown**; market value (positions) USD 779,601.58; portfolio value USD 5,001,689.15; 16 trades made; return **+0.03%**. Next: hntut2team7 USD 5,000,720.10 (+0.01%, 22 trades); the other six shown are between −0.01% and −0.06% (19 to 37 trades).
- **Reconciliation (DERIVED):** portfolio value − market value = USD 4,222,087.57, exactly Monday's cash after KN-010 (`07122026_team_review.md`), so the account is the team's and no trade was made today. Against Monday's close (USD 5,002,274.55 at 21:52): −USD 585.40, all from price moves in the positions (market value −USD 599.77).
- **Against the start (DERIVED):** +USD 1,689.15 on USD 5,000,000 (+0.034%), after USD 160 of fees on 16 tickets (USD 10 assumed per ticket, open question 17).

**Trades today:** 0 (PRIMARY 0, SPEC 0 opening / 0 closing); team_log.py: all 16 fills match; tradelog_check.py: 0 errors, 0 warnings; table in 08122026/08122026_trade_log.csv (empty)

**Primary task: complete (unchanged).** EUR reserve USD 271,151.00 of 250,000 (5 tickets); CNY 1,000,000 (USD 150,082.00, 2 tickets); JPY 50,000,000 (USD 309,849.75, 4 tickets). None sold.

**Transactions:** 16 in total (case minimum 15 met; all trades count, author decision 5 Dec); SPEC 5 (3 opening, 2 closing). Realised speculative results before fees: PN-001/KN-005 −USD 119.00; KN-009/KN-010 +USD 85.00; together −USD 34.00 (−USD 84.00 after the five SPEC fees). **KN-004** (JPY 7,500,000 at 0.0062181) stayed open and is valued at the 12:00 price: about +USD 164 (+0.5R) at 09:04 on a quote of 0.00624; no positions screen today, so its 12:00 value is not recorded. Stop (daily close above USD/JPY 162) and target (JPY/USD 0.0063) not hit.

**Forecasts against outcome** (statuses from `08122026_daily_forecast.md`, 09:10):
- **USD/CNH, Weakened:** fixing 6.7062, about 427 pips weaker than the estimate (estimate from one source); China's November trade came out close to the poll (exports +30.2% against +30.5%; imports +41.8% against +40%; surplus USD 117.5bn against 122bn; news reports): no surprise. CNH/USD 0.14986 at 09:04, never in the buy area 0.14941 to 0.14947 on the quotes seen. No trade.
- **USD/JPY, Holds:** Japan Q3 GDP −0.8% annualised against −0.1% expected (a downside surprise); reports kept the BoJ hike to 1.5% on track and the yen firm. JPY/USD 0.00624, above the add zone 0.006205 to 0.006210. KN-004 held.
- **EUR/USD, card v2:** 1.08668 at 09:03, above 1.0834 and under the resistance band 1.0872 to 1.0888; no new zone. No trade.
- **GBP/USD, Weakened:** 1.29874 at 09:03, back below its 1.2988 condition. Stay in USD, confirmed.
- **AUD/USD, Weakened:** 0.65609 at 09:03 (−0.6% from Monday afternoon, cause not found). RBA held at 4.85%, unanimous, with a "restrictive for a time" tone (news reports): no hike and no tightening bias, so the buy trigger was not met. Stay in USD.

**What went well / what went wrong:**
- Well: every pair was checked after each scheduled release (fixing, GDP, China trade, RBA) against written triggers, and no trade was forced in the last session to add to the count or chase a price (`08122026_daily_forecast.md`; `trading/analysis/ta_log_kn.csv`, 8 Dec 09:10).
- Well: the final value reconciles to the cent with Monday's cash, so the team's figures in the report can be traced from the exports to the leaderboard.
- Limitation: no positions or portfolio screenshot today, so KN-004's value at 12:00 and the split of the USD 599.77 fall across EUR, JPY and CNH are not recorded.
- Limitation: the five-session window gave one observation of each case (one EUR test, one event entry, one card-rule exit), so results are evidence of process, not of skill (`docs/ASM3_report_plan.md`, limitation 7 Dec).

**Decisions recorded today:** none new in `docs/decisions_log.md` (no trade; all verdicts followed the 09:10 review).

**Next (after trading):**
- If possible, a portfolio and positions screenshot after 12:00 (locked value; KN-004's value) and a Transaction History screenshot; this file is updated if the value differs.
- Update section 10 of `docs/interview_prep_team.md` (final results); confirm the team name Han01_Team5 in `docs/decisions_log.md` (team facts still open).
- Report: fix the `team_log.py` "SPEC EUR bought" sum before any report table; open questions to the lecturer: valuation time, Q16 (count rule), Q17 (fees).

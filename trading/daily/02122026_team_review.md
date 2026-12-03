# Team review: Wednesday 2 December 2026 (day 1 of 5)

Written at the end of the day by kn (team lead). Moved on 3 December 2026 from `trading/analysis/team_daily_review.md` (the standing notes now sit in `trading/daily/README.md`); content unchanged.

**Trades today:** 8, all PRIMARY, 0 SPEC. `team_log.py` (21:24 ICT, from `data/screenshots/kn_20261202_2124_StockTrak_transactionhistory.png`): all 8 platform fills match the member logs on amount, fee, ICT time and price.

| Time (ICT) | ID | Member | Trade | Rate (exact) | USD amount | Fee |
|---|---|---|---|---|---|---|
| 10:17 | KN-001 | kn | Buy EUR 50,000 | 1.08542 | 54,271.00 | 10 |
| 10:18 | KN-002 | kn | Buy EUR 50,000 | 1.08527 | 54,263.50 | 10 |
| 16:45 | NN-001 | nn | Buy CNH 500,000 | 0.1500760 | 75,038.00 | 10 |
| 18:46 | TT-001 | tt | Buy JPY 15,000,000 | 0.0061981 | 92,971.95 | 10 |
| 18:48 | TT-002 | tt | Buy JPY 15,000,000 | 0.0061968 | 92,952.30 | 10 |
| 18:48 | TT-003 | tt | Buy JPY 15,000,000 | 0.0061964 | 92,946.00 | 10 |
| 18:49 | TT-004 | tt | Buy JPY 5,000,000 | 0.0061959 | 30,979.50 | 10 |
| 19:25 | KN-003 | kn | Buy CNH 500,000 | 0.1500880 | 75,044.00 | 10 |

**Primary task.**
- CNY: complete. CNH 1,000,000 for USD 150,082.00 plus USD 20 fees (average 0.1500820).
- JPY: complete. JPY 50,000,000 for USD 309,849.75 plus USD 40 fees (average 0.0061970).
- EUR reserve: 2 of 5 tickets. EUR 100,000 for USD 108,534.50 plus USD 20 fees; USD 141,465.50 short of USD 250,000. Remaining EUR 135,000 (50,000, 50,000, 35,000) after US payrolls, by Mon 7 December.
- Fees today: USD 80.

**Speculative.** 0 of at least 15; no open speculative positions; P&L not recorded (no dated portfolio value yet). With four trading days left, about four speculative transactions a day are needed to reach the floor.

**Forecast checks.**
- kn, USD/CNH (KN-USDCNY-v1): Holds. A first check at 19:17 said Weakened, but it compared a StockTrak fill with a TradingView quote; corrected at 19:20 (`kn_trade_reviews.md`). No trigger hit; StockTrak's CNH price is about 0.45% from the card stop (6.6928).
- kn, EUR/USD (KN-EURUSD-v1, written 17:55): EUR weaker or flat; stay in USD; reserve tickets 3 to 5 after payrolls.
- nn and tt: see their own reviews (`nn_trade_reviews.md`, `tt_trade_reviews.md`).

**What went well.** Both required currencies the team expects to strengthen (CNY and JPY) were bought in full on day 1, in the fewest tickets the deal limits allow, which fixes their USD cost. All fills reconcile with the platform.

**What went wrong (process).**
- Trade notes: six notes needed correcting (case 3 wording on the EUR notes, wrong fills, an unfilled template on NN-001, a wrong amount on TT-004). Corrections were added between 21:08 and 21:12 ICT (`data/exports/TradeNotes_12_1_2026_1.csv`). Cause: notes written from plans before the fill was checked, and a note length limit not known.
- The 10:10 EUR/USD zone run used the wrong view setting, so its zone is void; the EUR tickets did not need a zone.
- No speculative trade was placed on day 1.

**Plan for Thursday 3 December.**
- 08:15 ICT PBoC fixing: kn checks the USD/CNH triggers (fixing above 6.7100; gap to estimate above 550 pips).
- kn redraws the CNH/USD zone with correct conversions before any speculative CNH entry.
- Each member looks for speculative entries in their card's direction; aim for about four speculative transactions.
- No EUR reserve tickets before payrolls (Fri 4 December, 20:30 ICT).

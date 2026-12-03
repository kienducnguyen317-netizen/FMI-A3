# Team daily trading review (ASM3, Practical case 5)

One dated entry per trading day, written at the end of the day by the author (kn) as team lead. Append only: a later view is a new entry, never an edit. Each entry links to the members' own reviews (`trading/analysis/<initials>_trade_reviews.md`) instead of copying them. Numbers come from `trading/analysis/team_log.csv`, which `python3 output/tools/team_log.py` rebuilds from the member trade logs and the platform fills; nothing here is computed by hand.

## Standing notes (apply every day; do not restate them in the daily entries)

1. **Platform time is New York time (US Eastern).** StockTrak's Transaction History and Trade Notes show New York time. Indochina time (ICT, Asia/Ho_Chi_Minh) is New York + 12 hours while New York is on standard time (all of the trading window). Example: 12/01/2026 22:17 on the platform = 2 December 2026 10:17 ICT. Every log, note and review uses ICT; `team_log.py` converts automatically.
2. **Fills come from the Transaction History screen, not the Excel export.** The export rounds prices (EUR/USD 1.08527 appears as 1.0853). Screenshot the screen at the end of each day (`data/screenshots/<initials>_<yyyymmdd_hhmm>_StockTrak_transactionhistory.png`) and transcribe new rows into `trading/platform/transaction_history.csv`. For JPY/USD the screen also rounds (0.00620), so the exact rate is the USD amount divided by the quantity (`rate_exact` in the team log). The Excel exports are still downloaded and submitted unchanged (missing either costs 20%).
3. **Trade notes:** at most 300 characters, one line with ` | ` separators; a saved note cannot be edited or deleted, only added to. A wrong note is fixed by adding a new note, and **the latest note on a trade (by NoteCreateDate) is the one that stands**. Check the fill and time against the order confirmation before saving.
4. **Practice notes before the reset** (before 8 a.m. Wed 2 December ICT) appear in the Trade Notes export, some in currencies outside the case. They are practice only (lecturer question Q23).
5. **Every trade is against USD; buy and sell only; fee USD 10 per ticket** (shown on the platform as commission; whether it counts as "cost" is open question 17).
6. **Required purchases (PRIMARY):** EUR reserve worth at least USD 250,000 (EUR 235,000 in 5 tickets), CNY 1,000,000 (2 tickets of CNH 500,000), JPY 50,000,000 (4 tickets). They are never sold to act on a view.
7. **Speculative trades (SPEC):** at least 15 by 12:00 ICT Tue 8 December; the lecturer asks for as many as the strategy supports. Each follows a member's card and a zone, and has a note.
8. **End-of-day routine:** (a) screenshot Transaction History and add the new rows to `trading/platform/transaction_history.csv`; (b) download both Excel exports into `data/exports/` unchanged; (c) run `python3 output/tools/team_log.py` and `python3 output/tools/tradelog_check.py`; (d) write the day's entry below; (e) run `python3 output/tools/daily_digest.py <yyyy-mm-dd>` to build the day's digest `trading/analysis/daily/ASM3_trading_day_<yyyymmdd>.md` (every trade, zone report, verdict, forecast review, trade-review entry including important non-trade decisions, decision-log row and this day's entry, copied from the members' files; generated, never edited by hand); (f) push to `main`. Members record important non-trade decisions (a skipped or delayed trade, an avoided chase, a position held through a release, a forecast weakened) in their own `<initials>_trade_reviews.md` the same day, so the digest picks them up.

## Daily entry template

```
## <date>: day <n> of 5
Trades today: <n> (PRIMARY <n>, SPEC <n>); team_log.py: <OK / mismatches>
Primary task: EUR <USD x of 250,000>; CNY <x of 1,000,000>; JPY <x of 50,000,000>; cost and fees
Speculative: <count of 15>; open positions; P&L (platform portfolio value, dated)
Forecast checks: <card, verdict, trigger status>
What went well / what went wrong (process and decisions), with the file that shows it
Plan for tomorrow: events (ICT), trades planned, who does what
```

## 2026-12-02 (Wednesday): day 1 of 5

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

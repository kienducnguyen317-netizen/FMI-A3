# Daily trading files (2 to 8 December 2026)

Each trading day has its own folder, named with the date as **DDMMYYYY** (for example `03122026/`), and every file inside also starts with the date (`03122026_daily_forecast.md`), so a file keeps its date when it is shared on its own. The window lies inside December 2026, so the folders sort in date order. This README, the forecast template and `overall_summary.md` stay at the top.

```
trading/daily/
  README.md  _daily_forecast_template.md  overall_summary.md  trade_log_primary.csv  trade_log_speculate.csv
  02122026/  02122026_daily_forecast.md  02122026_team_review.md  02122026_trade_log.csv  02122026_trade_reviews.md
  03122026/  03122026_daily_forecast.md  03122026_trade_log.csv  03122026_trade_reviews.md  03122026_team_review.md
```

| File | When | Written by | Contents |
|---|---|---|---|
| `<DDMMYYYY>/<DDMMYYYY>_daily_forecast.md` | Beginning of day, before 08:30 ICT | Reviewer (kn), with prompt 1a of the previous forecast | Forecast review of all five pairs in the format of `_daily_forecast_template.md` (prompts, inputs, per-pair status and triggers, app options, cards, events, required purchases, team chat summary, unverified items, sources). One forecast per day, written after the 08:15 fixing; a later review the same day (only if a trigger is hit) adds `_<hhmm>`, and the day keeps only the version that stands (superseded versions are removed and stay in git history) |
| `<DDMMYYYY>/<DDMMYYYY>_trade_log.csv` | End of day | **Generated** (`daily_build.py`) | Every platform fill of the day in ICT, joined with the member's trade-log row and the latest platform trade note (the Transaction History and Trade Notes in one table), with a check column |
| `trade_log_primary.csv` (top level, whole window) | Rerun any time; at least end of day | **Generated** (`daily_build.py`) | Every PRIMARY fill so far, in time order, with ticket number, running quantity, USD and fees, average rate, the case 5 requirement (EUR reserve USD 250,000; CNY 1,000,000; JPY 50,000,000), what remains and progress (COMPLETE when met) |
| `trade_log_speculate.csv` (top level, whole window) | Rerun any time, for example after each fill; at least end of day | **Generated** (`daily_build.py`) | Every SPEC position so far, one row per opening trade: entry, stop, 1R move-stop level (entry + (entry - stop), skill Phase 3) and target, each as a platform-quote rate and as a USD order total (quantity x rate, to compare with StockTrak's Estimated Order Total), reward to risk, closes (`closes_id`), exit rate and USD, realised P&L before fees, fees, status (OPEN, PARTLY CLOSED, CLOSED) and a one-line watch instruction. Levels come from the member's log row; P&L is the platform USD amounts, never a live price |
| `<DDMMYYYY>/<DDMMYYYY>_trade_reviews.md` | End of day | **Generated** (`daily_build.py`) | The day's trades, every analysis and verdict (Wait and Stay out included), zone reports and screenshots, and every member's trade-review entries: trades and important non-trade decisions |
| `<DDMMYYYY>/<DDMMYYYY>_team_review.md` | End of day | kn (team lead) | The team's performance today (template below) |
| `overall_summary.md` | Updated every end of day | **Generated** (`daily_build.py`) | One line per day (trades, PRIMARY, SPEC, SPEC count to date, fees, portfolio value from the team review) and totals |

**Evening sessions (author, 4 December 2026):** a session that starts in the evening and runs to the weekend close is logged under the next day's folder. The payrolls session from 20:00 ICT on Friday 4 December is logged as `05122026/`; `daily_build.py` (`SESSION_STARTS`) collects its fills, analyses and review entries there, and every log keeps the true ICT date and time.

Generated files are never edited by hand: rerun the script. Forecasts and team reviews are never edited after they are pushed; a later view is a new file (`_<hhmm>`). Members keep writing their own running files (one writer per file): `trading/trade-log/<initials>.csv`, `trading/analysis/ta_log_<initials>.csv`, `trading/analysis/<initials>_trade_reviews.md`. Screenshots and the Excel exports stay in `data/` (records are never moved); the daily files link to them.

## Start-of-day routine (kn says "begin trading day", after the 08:15 PBoC fixing)
1. Pull `main`.
   If today's `<DDMMYYYY>_daily_forecast.md` already exists as a **DRAFT** (items carried in the evening before), complete that file rather than starting a new one: keep the carried-in items in section 2 with their outcome and remove the DRAFT status line.
2. Supply the morning inputs: the PBoC fixing and its estimate, release results against consensus, headlines (central bank comments, intervention warnings, US-China trade), and current prices (StockTrak or the app) if you have them.
3. Claude writes today's `<DDMMYYYY>/<DDMMYYYY>_daily_forecast.md` from the latest forecast (prompt 1a, template `_daily_forecast_template.md`): Holds / Weakened / Invalidated per pair, triggers, events in ICT, required purchases still missing, the team chat summary.
4. Run `python3 output/tools/tradelog_check.py`; review every open position (stop, target, move-stop rule).
5. Push to `main`; post the summary in the team chat. If a verdict changed, each member adds a dated line to their own card's change log before trading on it.

## End-of-day routine (kn, after the last trade of the day) (kn says "end of trading day")

1. Screenshot the StockTrak Transaction History screen (`data/screenshots/<initials>_<yyyymmdd_hhmm>_StockTrak_transactionhistory.png`) and the **portfolio page** (`..._StockTrak_portfolio.png`, for the day's portfolio value).
2. Add the day's new fills to `trading/platform/transaction_history.csv` from the screen (5-decimal price, exact USD amount; New York time as shown).
3. Download both Excel exports (Trade Notes and Transaction History) into `data/exports/`, unchanged, with the date in the file name.
4. Run `python3 output/tools/team_log.py` and `python3 output/tools/tradelog_check.py` (both must report no mismatch or error).
5. Check that every member has recorded the day's important non-trade decisions (a skipped or delayed trade, an avoided chase, a position held through a release, a forecast weakened) in their own `trading/analysis/<initials>_trade_reviews.md`.
6. Run `python3 output/tools/daily_build.py <DDMMYYYY>`: it writes `<DDMMYYYY>/<DDMMYYYY>_trade_log.csv`, `<DDMMYYYY>/<DDMMYYYY>_trade_reviews.md`, `trade_log_primary.csv`, `trade_log_speculate.csv` and `overall_summary.md`, and lists anything to check (for example a trade with no platform note yet).
7. Write `<DDMMYYYY>/<DDMMYYYY>_team_review.md` (template below), including a line `**Portfolio value:** USD <value> at <time> ICT (screenshot <file>)` so the overall summary can pick it up.
8. Push to `main`.

In a Claude session, "end of day" runs steps 2 to 8 once the screenshots and exports are uploaded.

## Team review template (`<DDMMYYYY>/<DDMMYYYY>_team_review.md`)

```
# Team review: <Weekday d Month yyyy> (day <n> of 5)
**Portfolio value:** USD <value> at <time> ICT (screenshot <file>)
**Trades today:** <n> (PRIMARY <n>, SPEC <n> opening / <n> closing); team_log.py <OK / mismatches>; table in <DDMMYYYY>/<DDMMYYYY>_trade_log.csv
**Primary task:** EUR <USD x of 250,000>; CNY <x of 1,000,000>; JPY <x of 50,000,000>; cost and fees
**Speculative:** <count to date> of 15; open positions with stop, target and progress (R)
**Forecasts against outcome:** each pair's morning status and what happened; any trigger hit
**What went well / what went wrong:** decisions and process, each with the file that shows it
**Decisions recorded today:** rows dated today in docs/decisions_log.md
**Plan for tomorrow:** events (ICT), trades planned, who does what
```

## Standing notes (apply every day; not restated in the daily files)

1. **Platform time is New York time (US Eastern).** StockTrak's Transaction History and Trade Notes show New York time. Indochina time (ICT, Asia/Ho_Chi_Minh) is New York + 12 hours while New York is on standard time (all of the trading window). Example: 12/01/2026 22:17 on the platform = 2 December 2026 10:17 ICT. Every log, note and review uses ICT; `team_log.py` converts automatically.
2. **Fills come from the Transaction History screen, not the Excel export.** The export rounds prices (EUR/USD 1.08527 appears as 1.0853). Screenshot the screen at the end of each day (`data/screenshots/<initials>_<yyyymmdd_hhmm>_StockTrak_transactionhistory.png`) and transcribe new rows into `trading/platform/transaction_history.csv`. For JPY/USD the screen also rounds (0.00620), so the exact rate is the USD amount divided by the quantity (`rate_exact` in the team log). The Excel exports are still downloaded and submitted unchanged (missing either costs 20%).
3. **Trade notes:** at most 300 characters, one line with ` | ` separators; a saved note cannot be edited or deleted, only added to. A wrong note is fixed by adding a new note, and **the latest note on a trade (by NoteCreateDate) is the one that stands**. Check the fill and time against the order confirmation before saving.
4. **Practice notes before the reset** (before 8 a.m. Wed 2 December ICT) appear in the Trade Notes export, some in currencies outside the case. They are practice only (lecturer question Q23).
5. **Every trade is against USD; buy and sell only; fee USD 10 per ticket** (shown on the platform as commission; whether it counts as "cost" is open question 17).
6. **Required purchases (PRIMARY):** EUR reserve worth at least USD 250,000 (EUR 235,000 in 5 tickets), CNY 1,000,000 (2 tickets of CNH 500,000), JPY 50,000,000 (4 tickets). They are never sold to act on a view.
7. **Speculative trades (SPEC):** at least 15 by 12:00 ICT Tue 8 December; the lecturer asks for as many as the strategy supports. Each follows a member's card and a zone, and has a note.

## Where older files went (moved 3 December 2026; old paths in append-only logs still name the old place)

| Old path | New path |
|---|---|
| `docs/daily_reviews/ASM3_daily_review_20261203.md` (08:05) | removed 3 Dec: superseded by the 09:30 review; kept in git history (commit 15b5121) |
| `docs/daily_reviews/ASM3_daily_review_20261203_0915.md` (09:15) | removed 3 Dec: superseded by the 09:30 review; kept in git history (commit 15b5121) |
| `docs/daily_reviews/ASM3_daily_review_20261203_0930.md` (09:30, the day's standing forecast) | `trading/daily/03122026/03122026_daily_forecast.md` |
| `docs/daily_reviews/_template.md` | `trading/daily/_daily_forecast_template.md` |
| `docs/daily_reviews/README.md` | this file |
| `trading/daily/<DDMMYYYY>_*` (flat, 3 Dec, briefly) | `trading/daily/<DDMMYYYY>/<DDMMYYYY>_*` |
| `trading/analysis/team_daily_review.md` | standing notes: this file; 2 Dec entry: `trading/daily/02122026/02122026_team_review.md` |
| `docs/ASM3_pair_outlook_20261202.md` (as written 2 Dec; uploaded by kn on 3 Dec) | copy kept as `trading/daily/02122026/02122026_daily_forecast.md`; the outlook itself stays in `docs/` |
| `trading/analysis/daily/ASM3_trading_day_<yyyymmdd>.md` and `output/tools/daily_digest.py` | replaced by the generated files above and `output/tools/daily_build.py` |

The forecast files moved here keep their original text, so the prompts inside `03122026/03122026_daily_forecast.md` still name `docs/daily_reviews/`; use `trading/daily/` (the template has the current prompts).

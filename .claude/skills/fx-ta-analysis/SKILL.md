---
name: fx-ta-analysis
description: Use for ASM3 FX trading: card-led macro check, buy and sell zones from FRED data and TradingView, trade plan with risk checks, open-position review, a verdict and a ready trade note.
---

# FX zone analysis (ASM3 trading: macro first, technical zones second)

Five-phase workflow for the BAFI3182 ASM3 team repository (Practical case 5, Corporation 5, located in Europe; trading ends 12:00 ICT on Tue 8 December 2026). It follows the team plan (`docs/ASM2_ASM3_team_plan.docx`, sections 5.2 and 6, Appendices C and D) and the tools in `trading/`:

- `trading/fx_ta/fx_ta.py`: the zone engine (Claude runs this; `--fred` downloads the pair's FRED series first).
- `trading/app/`: the RStudio Shiny app with the same rules, for members (parity tested by `trading/app/tests_parity.R`).
- `trading/charts/`: raw price files (FRED downloads, untouched); `trading/analysis/ta/`: zone reports; `trading/analysis/ta_log_<initials>.csv`: the running log.
- `cards/<initials>_<PAIR>.md`: each member's dated view card (the macro view and trade rule).
- `trading/trade-log/<initials>.csv`: the member's own trades (open positions have `status` OPEN).

**Facts that shape every analysis**
- **Data:** the team's only free download is FRED (Federal Reserve H.10 noon rates): `DEXCHUS` USD/CNY, `DEXJPUS` USD/JPY, `DEXUSEU` EUR/USD, `DEXUSUK` GBP/USD, `DEXUSAL` AUD/USD (pages: https://fred.stlouisfed.org/series/<ID>, for example https://fred.stlouisfed.org/series/DEXJPUS). One rate per day (no high or low), updated on Mondays with about a week's lag (the 30 November update ends on 23 November), so the file can be up to two weeks old. The gap is filled automatically from **Alpha Vantage FX_DAILY** (free key; last 100 daily open/high/low/close bars; USD/CNH for the yuan): app step 3, or `fx_ta.py --fred --recent` (keys in `ALPHAVANTAGE_API_KEY` or `~/.alphavantage_key`, several allowed: the next is used when one reaches its daily limit; `--recent-csv` merges a saved file; the recent bars are flipped automatically if their scale is inverted, and the 'quoted the other way round' box is ignored for USD/JPY and USD/CNY). Fallback: closes typed by hand (the app's "Only if step 3 fails" box, `--closes`). If `added_closes` is 0 and the data are over 3 days old, ask the member to click step 3. For the price used, the member clicks **Get the current price now** (step 5; live Alpha Vantage rate with bid, ask and time; `fx_ta.py --live`) just before trading; StockTrak's own quote still decides the fill. Alpha Vantage data set zones only and are never cited; FRED stays the cited source. Never scrape TradingView: its terms forbid automated collection. A cloud Claude session may not reach either site: the member runs the download on their own computer and pastes the block. The tools run in close-only mode (ATR = average daily close-to-close move; stop buffer 1.0 ATR instead of 0.5) and warn when the last bar is more than 3 days old.
- **Final levels and today's price** come from TradingView's free live chart (built-in Fibonacci tool, EMA, RSI, ATR). Viewing and drawing are free; exporting is paid and is not used.
- **Every trade is against USD:** the platform has no cross trades, so a switch between two non-USD currencies takes two tickets and two fees.
- **StockTrak's yuan is CNH (offshore), quoted CNH/USD (about 0.149).** It stands for the case's CNY. FRED's USD/CNY is onshore history only; final yuan levels and today's price come from TradingView CNHUSD and StockTrak. A CNH/USD price typed into the app or `--price` is flipped automatically (1 / price).
- **CNH chart in the tools:** after step 3 (Alpha Vantage), the app's box 'Use only the recent prices from step 3' (or `fx_ta.py --av-only --recent`) analyses the last 100 days of USD/CNH with real open, high, low and close instead of FRED's onshore CNY. Prefer it for yuan zones; the block's `data:` line shows `OHLC | bars 100` when it was used. If the block shows FRED (close only), say the zone is onshore and may sit a few pips off StockTrak's CNH.
- **`on_stocktrak` line:** for USD/CNY and USD/JPY the block adds the zone, entry, stop, target and price used in StockTrak's quote (CNH/USD, JPY/USD; higher = the yuan or yen stronger). Use these numbers in trade notes and when placing orders; the app's chart shows the same view when its StockTrak box is ticked.
- **Price gaps:** StockTrak's quote decides the fill. If TradingView's CNH/USD and StockTrak's differ, use StockTrak's price in step 5 and shift the zone, stop and target by the same gap before placing the order.
- **Quote direction:** FRED and the team plan use market convention (USD/CNY, USD/JPY, EUR/USD, GBP/USD, AUD/USD). The TradingView chart linked from StockTrak for the yuan is CNH/USD (dollars per offshore yuan), the flip of USD/CNY: on it, number **up** means the yuan is stronger. Always state which convention a level is in.
- **Buy and sell only (no Short or Cover; author, 2 December 2026).** Card says the currency gets stronger → **Buy** it, later **Sell** it to close. Card says it gets weaker → **no new trade**; the only action is to **Sell** speculative holdings of it (best inside the zone, which becomes an exit zone). Never sell the required (PRIMARY) purchases to act on a view. A stronger-dollar view means staying in USD. Verdicts, trade notes and the trade-log `side` use BUY and SELL only, always about the non-USD currency.

Phases:
- **Phase 0 - Card, calendar and data check.** **Never skip it.** No card, no direction: Phase 1 may describe levels, but every verdict is `Stay out`.
- **Phase 1 - Zones:** run the zone engine on the FRED file and explain the result in plain words.
- **Phase 2 - Trade plan and risk check:** entry, stop, target, tickets and USD risk, checked against the team's risk rules and the open positions, then confirmed on the live TradingView chart.
- **Phase 3 - Review open positions:** for every OPEN row in the member's trade log, hold, add, trim, take profit, move the stop to entry, or close. **Runs whenever there are open positions, before Phase 2.**

Every reply that runs a phase ends with **Today's verdict**: a holdings table that says, for each position held, whether to hold, add (buy more), trim, take profit, move the stop or close, and how many tickets; a new-trades table; and a one-line action summary. In addition, every verdict that means a transaction (Enter, Take profit, Close, and every required purchase) comes with a **ready-to-paste trade note** (the case requires a note on every transaction, and the Trade Notes export is one of the three submitted files).

## Standard session inputs (official trading, from the reset)
A member usually uploads three things together: the **zone report block** (app Report tab or `fx_ta.py`), the **TradingView screenshot** of the same pair with the drawing, and **their trade-log CSV** (`trading/trade-log/<initials>.csv`). Handle them in one reply, in this order:
1. **The CSV.** First official run (no `trading/trade-log/<initials>.csv` on `main` and none uploaded): create it from `trading/trade-log/_template.csv` (header only, no rows), and create `trading/analysis/ta_log_<initials>.csv` from its template the same way; say so. Later runs: the file on `main` is the record. Compare the upload with it: rows only in the upload are the member's own new rows, so show them and append them after the member confirms; a row that differs from the committed one is never overwritten (report the difference and ask). Then read the open positions from the merged file.
2. **The block.** Interpret it (Interpreting a zone report).
3. **The screenshot.** Check the drawing against the block (Drawing rules): same pair and quote direction (CNH/USD on TradingView against USD/CNY in the block), same leg, zone within a few pips; final levels come from the TradingView CNH chart and the platform quote, FRED only approximates them.
4. **Verdict.** Phase 3 for the open positions in the CSV, then Phases 1 and 2 for the pair; Today's verdict with a trade note for every action.
5. **Record and push.** For each trade the member then places, Phase 4. At the end of the session, save the screenshot as `data/screenshots/<initials>_<yyyymmdd_hhmm>_<pair>.png` and the block as `trading/analysis/ta/<initials>_<PAIR>_<yyyymmdd>.md`, append the ta_log row, and push it to `main` (Phase 4, step 4).
If one of the three is missing, work with the other two and say what the missing one would have added.

## Detect what to do
- **The standard upload: zone report block + TradingView screenshot + a CSV, together** → run the whole chain in one reply, without asking which step to do:
  1. Identify the CSV by its header: a price file (FRED `observation_date,DEXxxxx` or an OHLC export) is saved untouched to `trading/charts/` and used to recheck the block only if a figure looks wrong; a trade-log file (header starting `id,date_ict,time_ict,member`) is the member's `trading/trade-log/<initials>.csv` and gives their open positions for Phase 3.
  2. Interpret the block (Interpreting a zone report).
  3. Check the screenshot against the Drawing rules and against the block: same pair, same quote direction (CNH/USD on TradingView against USD/CNY in the block: convert with 1/price), zone levels within about one ATR of the block's, anchors on completed swings. Say plainly where they disagree; the TradingView chart decides the final levels, the block decides the rules.
  4. Phase 3 for any open positions in the trade log, then Phase 2, then Today's verdict and the trade notes.
  5. Save the screenshot as `data/screenshots/<initials>_<yyyymmdd_hhmm>_<pair>.png`, append the `ta_log` row, and push as in Phase 4, step 4.
- A pasted **zone report block** (it starts `=== ZONE REPORT FOR CLAUDE (fx-ta-analysis) ===`, from the app's Report tab, a `trading/analysis/ta/*.md` file or `fx_ta.py`) → interpret it automatically (see Interpreting a zone report), then give Today's verdict and the trade notes. Do not rerun the tool unless a figure is missing or looks inconsistent.
- "Analyse <pair>", a FRED file, or a TradingView screenshot → Phase 0, then Phase 3 if the member has open positions, then Phases 1 and 2, in one reply.
- A TradingView screenshot with a Fibonacci drawing → check the anchors (low to high for an up-leg, high to low for a down-leg, on completed swing points, not the current bar), the quote direction, and whether a second tool agrees inside 38.2 to 61.8%.
- "Review my positions" or news about a pair held → Phase 0 and Phase 3 for those pairs.
- "Review my forecast" (or news, a release result or an invalidation trigger for a pair) → Forecast review below; then Phase 3 for any position in that pair.
- "I bought / sold ...", "log this trade" or a platform confirmation screenshot → Phase 4 (record and push).
- "Push", "save my work" or the end of a session → Phase 4, step 4 only.
- "Begin trading day" (kn) → load this skill, pull main, then the Group daily review (Forecast review, step 7): start from the latest `trading/daily/<DDMMYYYY>/<DDMMYYYY>_daily_forecast.md`, ask for the morning inputs if not given (PBoC fixing and estimate, release results against consensus, headlines, current prices), write today's `trading/daily/<DDMMYYYY>/<DDMMYYYY>_daily_forecast.md` after the 08:15 fixing (if it already exists as a DRAFT with items carried in the evening before, complete it and keep those items in section 2), run `tradelog_check.py`, review all open positions (Phase 3), and push.
- "End of day" or "end of trading day" (kn) → the end-of-day routine in `trading/daily/README.md`: platform fills, exports, `team_log.py`, `tradelog_check.py`, `daily_build.py <DDMMYYYY>` (the day's trade log, trade reviews and overall summary), then the team review `trading/daily/<DDMMYYYY>/<DDMMYYYY>_team_review.md`, and push.
- "What's the verdict?" with no new file → answer from the latest rows of `trading/analysis/ta_log_<initials>.csv` and say how old the data is.
- First ask which member is running the session (if not stated) and touch only that member's files.

Research and process support for a university simulation, not investment advice. Say so once per reply, briefly. Never invent prices, levels or news: every figure comes from a FRED file, a TradingView or platform screenshot, or a cited, dated source. Files in `trading/app/demo/` are synthetic: practice only.

---

## Forecast review (when asked, every morning, after each release, or when a trigger is hit)
The card's view is the member's own judgement; Claude checks it against evidence and proposes, the member decides.
1. Read the member's card (`cards/<initials>_<PAIR>.md`, change log included) and the team outlook (`docs/ASM3_pair_outlook_*.md`, latest date) for the pair.
2. Check each driver, catalyst and "what would prove the view wrong" trigger against what the member supplies (news, release actual against consensus, the fixing, today's price) and, if web search is available, primary sources dated today. Never invent a figure; mark anything unverified.
3. Verdict for the forecast: **Holds** (no trigger hit, drivers unchanged), **Weakened** (a driver turned or a trigger is close: smaller size, tighter stops, no adds), or **Invalidated** (a trigger was hit: no new trades in the card's direction; Phase 3 closes speculative positions in that pair; required purchases are never sold).
4. Expectation and surprise: say whether the latest release was a surprise against what was priced, and in which direction for the currency.
5. If the view changed and the member agrees, append one dated line to the card's change log (date and time ICT, the change, the reason and source); never edit an earlier line. Push as in Phase 4, step 4.
6. End with a short table: driver, status (unchanged / turned / unverified), source and date; then the forecast verdict and what it means for open and planned trades.
7. **Group daily review** (one member, every morning): start from the latest `<DDMMYYYY>_daily_forecast*.md` in the latest day folder `trading/daily/<DDMMYYYY>/` (it holds the prompts, verdicts, triggers and cards; open the outlook only if a figure is missing) and every member's trade log; do steps 1 to 6 for all five pairs; run the log checker; write a **new file** `trading/daily/<DDMMYYYY>/<DDMMYYYY>_daily_forecast.md` (one per day, after the 08:15 fixing; a second review the same day only if a trigger is hit, then keep only the version that stands) that follows `trading/daily/_daily_forecast_template.md` exactly: the same ten sections in the same order, including prompts 1a and 1b, the app-option table and a pasteable card per pair. Push only the new file. Never edit an earlier review or another member's card: a changed verdict is reported, and each member updates their own card.

## Phase 0 - Card, calendar and data check
1. Read the member's card for the pair (`cards/<initials>_<PAIR>.md`), including its change log. **If the member has no card file for the pair, the team outlook is the card** (author, 3 December 2026): the pair's verdict and 'Wrong if' triggers in `docs/ASM3_pair_outlook_20261202.md`, as updated by the latest `<DDMMYYYY>_daily_forecast*.md` in the latest day folder `trading/daily/<DDMMYYYY>/`; card ID `OUTLOOK-<PAIR>-20261202`. Record the card ID, the direction for the non-USD currency (`foreign_up` or `foreign_down`), the invalidation level and the dated catalysts.
2. Translate the direction into screen terms for each convention in use: on USD/JPY and USD/CNY the foreign currency strengthening means the number goes **down**; on EUR/USD, GBP/USD, AUD/USD and on TradingView's CNH/USD it means the number goes **up**.
3. List releases in the next 48 hours from the card and the team plan calendar (US jobs Fri 4 Dec 20:30, China trade and the RBA on Tue 8 Dec at about 10:00 and 10:30, PBoC fixing at about 08:15 ICT; trading ends 12:00 ICT Tue 8 Dec). If one is within 30 minutes, the verdict is `Wait` whatever the chart shows.
4. If the price has passed the card's invalidation level, stop: the card must be updated (new dated change-log entry) before any new trade. Verdict `Stay out`.
5. Data age: FRED's last value can be a week old. The verdict from the tool uses the last bar; ask for today's price from TradingView or the platform before any `Enter`.

## Phase 1 - Zones
Run, with the card's view:
```
python3 trading/fx_ta/fx_ta.py --fred --pair <PAIR> --view <foreign_up|foreign_down> --out trading/analysis/ta --png
```
If the session cannot reach FRED, use the latest file in `trading/charts/` (`--csv`) or ask the member to download it with the app's FRED button. Add `--fixing <rate>` for USD/CNY when the member gives the day's PBoC fixing.

Explain in plain words, once each:
- the trend filter (EMA 20 against EMA 50) and whether it agrees with the card;
- the latest leg and the Fibonacci 38.2 to 61.8% zone ("where the price may pause on its way back");
- the support or resistance zone and EMAs inside it (the tools that agree: at least two are needed);
- ATR ("a normal day's move") and RSI (only a warning above 70 or below 30);
- every warning the tool prints (close-only data, stale data), and what it means for the trade.
Show the PNG path so the member can attach it to the trade note.

## Interpreting a zone report (automatic, every time a block is pasted)
Read every line of the block and explain it in this order, one or two plain sentences each, then give the verdict. Never change a number from the block; if two figures contradict each other, say so and ask for a fresh run.

| Line in the block | What to say | Check against the rule |
|---|---|---|
| `pair`, `card_view` | Which currency the card favours, and which way the number on screen should move | The member's card must say the same; if not, `Stay out` until the card or the app setting is fixed |
| `data`, `data_age_days`, `added_closes` | Where the history comes from, how old it is, how many recent closes were typed in | Close-only data: zones are rough, stop buffer 1.0 ATR. Age over 3 days: the verdict is only valid if `price_used` says today's price was entered; if `added_closes` is 0, the zone may miss the last week's swings: ask for the missing closes |
| `price_used` | Which price the verdict used | If it says "last close", ask for today's price from TradingView or StockTrak before any Enter or Add |
| `trend`, `agrees_with_card` | Whether the 20-day average is above or below the 50-day, and whether that matches the card | Disagree: half size or wait |
| `atr14` | A normal day's move, in price and in pips | Stops closer than about 0.5 ATR are inside noise |
| `rsi14` | How stretched the recent move is | Above 70 (buying the base) or below 30 (selling it): no new entry; at 1R or more in profit it means Trim |
| `leg` | The move the zone is measured on, its dates and length | 10 to 40 trading days; at least 3 bars since its end; otherwise say the zone is weak or unconfirmed |
| `fib`, `zone` | Where the price may pause on its way back, and that this is the buy or sell area | Zone only, never a forecast |
| `price_vs_zone` | Inside, not yet reached, or gone through towards the stop | Inside: an entry is possible. Not yet reached: Wait for zone (give the level to watch). Through towards the stop: the setup is failing; no entry |
| `tools_agreeing` | What supports the zone | At least 2, or `Wait` |
| `plan` | Entry, stop, target, and what reward to risk means in plain words (for every 1 at risk, about X to gain) | At least 1.5; buying above the zone fails it (no chasing) |
| `money` | What one ticket costs, loses at the stop and gains at the target, and how many tickets fit the USD 10,000 thesis limit | Check against open positions for the exposure caps (Phase 2) |
| `support_resistance` | The nearest support and resistance on each side of the price, and whether one blocks the target | A resistance (or support) before the target lowers the real reward to risk |
| `fixing` | Distance from the PBoC fixing (USD/CNY) | Far from the fixing: expect the PBoC to lean against further moves |
| `verdict` | The tool's verdict, then the skill's own verdict | Agree unless a check above fails (stale price, card mismatch, caps, event within 30 minutes); say which check changed it |
| `position`, `position_action` | What to do with the position held, with quantities and the stop after | Phase 3 rules; an Add needs today's price and must keep the stop unchanged |
| `warning` | Each warning in plain words and its effect on the decision | |
| `technical_zone` | Paste this into the trade log | |

Then end with Today's verdict (holdings table, new-trades table, action summary) and a trade note for every action. Keep the explanation short enough to read in two minutes; the member can ask about any line.

## Drawing rules for TradingView (check every screenshot against these)
- **Leg length:** about 10 to 40 trading days on the daily chart. Shorter legs give zones narrower than daily noise and small targets; longer legs give zones price may not reach inside the seven-day window. Use 4-hour bars only to time an entry inside a daily zone.
- **Confirmed swings only:** a high or low counts once about 3 daily candles after it have failed to go beyond it. Never anchor on the current or previous candle.
- **Wick to wick:** anchor on the extreme wick, not a candle body. The leg's end must be its extreme (no higher high, or lower low, between start and end).
- **Order of clicks:** for a move up, click the low then the high (zone below price, a buy zone for the base currency); for a move down, the high then the low (zone above price, a sell zone).
- **Levels beyond 1 or below 0:** TradingView's retracement tool draws 1.618 and 2.618 in the bounce direction; they are not targets for a trade in the leg's direction. Use the leg end as target 1 and the **Trend-Based Fib Extension** tool (or the zone tool's extensions) for further targets.
- **Confluence:** a zone counts only where a second tool agrees: an earlier swing low or high, an old support or resistance area, or EMA 20 or 50 inside the band. An earlier bounce exactly at a Fibonacci level is strong evidence and worth recording for the report.
- **Quote direction and conversion:** FRED, the app and the plan use USD/CNY and USD/JPY; StockTrak's linked TradingView chart for the yuan is CNH/USD. Convert with 1 / price (0.14924 on CNH/USD is about 6.701 on USD/CNH) and state both. CNH is offshore and differs slightly from onshore CNY: when the member's drawing and the app's zone disagree, report the overlap, which is the stronger area.
- **Ignore TradingView's SELL/BUY boxes:** they are indicative quotes; costs, spreads and fills come from StockTrak only.

## Phase 2 - Trade plan and risk check
From the report's plan (or the member's own levels, checked the same way):

| Check | Rule (team plan 6.5 and 6.7) |
|---|---|
| Direction | Target in the card's direction (state it in screen terms and name the convention) |
| Confluence | At least two tools agree on the zone |
| Reward to risk | At least 1.5 to 1 |
| RSI | No new entry above 70 when buying the base, or below 30 when selling it |
| Trend filter | If it disagrees with the card: half size or wait |
| Stop | 0.5 ATR beyond the 61.8% level (1.0 ATR with close-only FRED data) |
| Thesis loss limit | Loss at the stop for all tickets of the thesis (including those already open) at most USD 10,000, with USD 10 per ticket each way (assumed) |
| Total speculative loss | At most USD 25,000 across all theses; if open losses plus the new risk exceed it, no new trade and a team review |
| Exposure caps | JPY at most 15% of the USD 5,000,000 account including the primary purchase; any other currency at most 10%; net USD short at most 15% across theses |
| Deal limits | CNY 100,000 to 500,000; GBP 10,000 to 50,000; JPY 5,000,000 to 15,000,000; EUR 10,000 to 50,000; AUD 10,000 to 100,000 per ticket |
| USD legs only | Every ticket buys or sells one currency against USD; a switch between two non-USD currencies costs two tickets |
| Event rule | No entry within 30 minutes before a scheduled release |

**Trade count.** The case sets at least 15 speculative transactions, and the lecturer asks for as many as possible based on the strategy and analysis (2 December 2026). Look for every valid zone entry and planned exit in the card's direction, smaller tickets included, but never place a trade the card and zone do not support only to raise the count; each trade still needs its note.

**Required purchases come first.** Case 5's EUR reserve (the local currency, at least USD 250,000 worth: about EUR 235,000 in 5 tickets, 4 of 50,000 and 1 of 35,000, to stay above USD 250,000 if the euro dips), CNY 1,000,000 (2 tickets of CNH 500,000) and JPY 50,000,000 (4 tickets: 15m, 15m, 15m, 5m) are hedges of known needs, not speculation. If the card expects that currency to strengthen, buy the required amount early (over the first fixings or days, fewest tickets the deal limits allow) and say so: waiting for a better price would be a bet against the card. If the card expects it to weaken, spreading the purchases across the window is defensible. Tag these PRIMARY; they never wait for a technical zone.

**Never chase.** If price is outside the zone in the card's direction, test reward to risk at the current price with the same stop and target. It almost always fails; say so with the numbers (a two-column table: buy now against buy in zone) and keep the verdict `Wait for zone`. Prefer an entry at or below the 50% level: at the zone's near edge the target is closer and the stop further, and 1.5 to 1 often fails.

**Breakout rule.** A daily close beyond the leg's end (a new high for an up-leg, a new low for a down-leg) means the old zone is out of date: redraw from the last confirmed swing to the new extreme and trade the first pullback into the new zone. No pullback and no breakout means no speculative trade; the view may still be expressed through the required purchases.

Use open positions from all members' trade logs for the caps (one shared account), reading only. Then ask the member to confirm the zone on TradingView's live chart (redraw the Fibonacci on the same swing points) and the platform's current quote and spread. Give the number of tickets, the order to place them (first ticket at the zone's near edge), the stop and target, and the USD loss and gain. End with the `technical_zone` line to paste into the trade log.

## Phase 3 - Review open positions
For each OPEN row in the member's trade log, using today's price (the app's **Positions** tab and `review_position()` in `trading/fx_ta/fx_ta.py` apply the same rules, first match wins):

| Verdict | When | Action |
|---|---|---|
| **Close** | Stop reached, or the card is invalidated or no longer points the same way as the position, or a release is about to hit a position the card did not plan to hold through | Close all tickets; record the reason in the card's change log if the view changed |
| **Take profit** | Target reached | Close about half; move the stop on the rest to entry |
| **Trim** | In profit by 1R or more and RSI stretched in the position's favour (above 70 when the screen number should rise, below 30 when it should fall) | Close about a third; move the stop to entry |
| **Move stop to entry** | In profit by 1R or more, stop not yet at entry | Keep the tickets; stop to entry so the trade cannot lose |
| **Add** | Price back inside the current zone in the card's direction, at least two tools agree, reward to risk at least 1.5, RSI not stretched, the position no worse than -0.5R, fewer than 4 tickets, and the thesis loss at the unchanged stop (including the new ticket) within USD 10,000 | Add one ticket; keep the stop. This is planned scaling into the zone, never averaging down a broken idea |
| **Hold** | None of the above | Keep the tickets; state the stop |

R = distance moved in favour divided by the distance from entry to the original stop. Never widen a stop; a stop moves only towards profit. Every Take profit, Trim, Close and Add is a transaction and needs its own trade note.

---

## Today's verdict (end of every reply that runs a phase)

1. **Card line:** card ID, direction in screen terms, next catalyst with time (ICT), e.g. `kn-USDJPY-v1: JPY stronger (USD/JPY down); next: US jobs Fri 4 Dec 20:30.`
2. **Data line:** source and last bar date, e.g. `FRED DEXJPUS to 27 Nov (4 days old); live price checked on TradingView: 158.40.`
3. **Holdings table** (every open position, from all trade-log OPEN rows in the pairs analysed; always shown when anything is held, even if the member asked only about a new trade):

| Position | Verdict | Do now | Stop after | Progress | Why | What would change it |
|---|---|---|---|---|---|---|
| SPEC 1 long CNY, 2 tickets from 6.684 | **Trim** | Sell 1 of 2 tickets (CNY 500,000) | 6.684 (entry) | +1.4R, about USD +229 | RSI 28 stretched in our favour at more than 1R | A close back above 6.680 |
| SPEC 2 long JPY, 1 ticket from 157.20 | **Add** | Buy 1 more ticket (JPY 15,000,000) at about 156.90 | 158.10 (unchanged) | -0.3R | Back in the buy-JPY zone 156.6-157.3, card holds, thesis loss after adding USD 1,900 | A close above 158.10 |

   The **Do now** column always states the quantity: how many tickets to sell (Trim: about a third; Take profit: about half; Close: all) or to buy (Add: exactly one), in tickets and in the currency amount. **Stop after** shows where the stop goes once the action is done (to entry after Trim, Take profit or Move stop to entry; unchanged after Add or Hold).
4. **New trades table** (pairs analysed where nothing is held): pair, verdict (Enter / Wait for zone / Wait / Stay out), zone, entry / stop / target, reward to risk, tickets, one-line reason, what would change it.
5. **Action summary** in one line, so the member can act without rereading: e.g. `Today: trim CNY by 1 ticket and move its stop to 6.684; add 1 JPY ticket at about 156.90; no new trades.` If nothing is to be done: `Today: no action; next check after <event or time>.`
6. **Trade note** for every action in the summary (see Trade note), or a one-line watch for `Wait for zone`.

Verdict words (only these): **Enter: buy X** or **Enter: sell X** (add "half size" when the trend filter disagrees), **Wait for zone** (state the zone), **Wait** (name the blocker), **Stay out** (no card, card invalidated, or a cap or loss limit reached); for open positions **Hold**, **Add**, **Trim**, **Take profit**, **Move stop to entry**, **Close** (rules in Phase 3). Never give Enter or Add against the card's direction, never Add to a position below -0.5R or outside the zone, and never give Enter or Add on a stale last bar without today's price. The figures in the examples above are illustrations of the format only.

---

## Trade note (every transaction)
Give the note as one line the member pastes into the platform's trade note field, then the matching `trading/trade-log/<initials>.csv` row, which Phase 4 appends once the member confirms it. **StockTrak accepts at most 300 characters per note, and a note can only be added, never edited or deleted** (author decision, 2 December 2026). Write every note as one line with ` | ` separators, count its characters, and show the count in brackets after the block; if it is over 300, shorten the "Why" part first (abbreviate: k for thousand, >= , <, vs). The trade-log row still carries the full D6 fields, so detail that does not fit goes there. For a `Wait` or `Stay out` verdict give no note; give a one-line "watch" instead (the level and event to wait for).

**Entry (SPEC):** the trade, time and fill; the card ID and one driver; the zone; stop, target and reward to risk.
```
SPEC 1 | BUY CNH 500,000 vs USD | 2026-12-02 09:40 ICT | fill 0.14966 | Why: KN-USDCNY-v1, CNY stronger (managed appreciation) | Zone 0.14952-0.14986 (Fib+EMA50) | Stop 0.14941 | Target 0.15042 | RR 2.6
```
Fill and time come from the platform; the card ID and driver come from the member's card. State the fill **and every level** in the platform's quote (CNH/USD, JPY/USD; EUR/USD, GBP/USD and AUD/USD are the same either way), so the note matches the screen the member trades on (author, 3 December 2026); on CNH/USD and JPY/USD a stronger foreign currency means the number goes **up**. Convert the tool's USD/CNY or USD/JPY levels with 1 / price and give the market-convention level only if the member asks. Add `Trigger: <event, date>` only if it fits.

**Required purchase (PRIMARY):**
```
PRIMARY 1/2 CNY supplier payment (case 5) | BUY CNH 500,000 vs USD | <date> <time> ICT | fill <rate> | Why: card expects CNY strength; buying early fixes the USD cost
```
**Exit (Take profit, Trim or Close):** `closes SPEC n`, tickets, fill, P&L as shown by the platform, the reason (target, RSI stretched at 1R or more, stop, card invalidated, event risk) and the stop on any tickets left, in one line under 300 characters.

**Add:** a SPEC entry note that names `adds to SPEC n`, the zone and the thesis loss at the unchanged stop. A closing order is a transaction and needs its own note whether or not it counts towards the 15 (open question Q16).

**Correction:** a wrong note cannot be edited, so add a new note on the same trade starting `CORRECTION (supersedes earlier notes) | ` followed by the full corrected note, still within 300 characters. The report states that the last CORRECTION note on a trade is the one that stands.

Rules for every note: written at the time of the trade, never reconstructed later; fill and time from the platform (check them against the order confirmation before saving, since a saved note cannot be changed); every claim the report will make about the trade must be traceable to this note.

## Log (memory between sessions)

Every verdict, Wait and Skip included, gets one `ta_log_<initials>.csv` row. In addition, write a dated entry in `trading/analysis/<initials>_trade_reviews.md` (create it from `_trade_reviews_template.md` if missing) for every trade placed and for no-trade decisions that matter: a delayed required purchase, an avoided chase, a position held or skipped around a release, or a forecast weakened or invalidated. Never edit an earlier entry.
After each analysed pair, append one row to `trading/analysis/ta_log_<initials>.csv` (create it from `trading/analysis/ta_log_template.csv` if missing; append only; one writer per file):
`date_ict,time_ict,member,pair,card_id,view,data_file,last_bar,last_close,trend,atr14,rsi14,zone_low,zone_high,tools,entry,stop,target,rr,verdict,report_file,note`
Leave a field empty rather than guess. Commit with `<initials>: TA <PAIR> <date>` and push as in Phase 4, step 4.

## Phase 4 - Record and push (after every transaction)
The member places the order on the platform; Claude never trades. Claude records only what the platform shows, never from memory or from the plan.
0. **First official trade.** `trading/trade-log/<initials>.csv` is created at the first official run after the reset, not before: if it does not exist, copy the header from `trading/trade-log/_template.csv` and start ids at `<INITIALS>-001`. Practice trades before the reset are never logged in it. If the member uploads their trade-log file, use the uploaded copy only if the repository has none or it is a strict extension of the repository's (same rows plus new ones); otherwise stop and show the difference.
1. **Get the fill.** Platform times are New York time: convert to ICT (+12 h in December). Prefer the Transaction History screen (5-decimal price, exact USD amount) over the Excel export, which rounds; add the fill to `trading/platform/transaction_history.csv` and run `python3 output/tools/team_log.py`. Ask for the platform confirmation (screenshot or the typed fill: date and time ICT, side, currency, amount, executed price, USD value, fee, order number). Missing fields are asked for, never guessed. The platform's yuan is CNH.
2. **Write the row.** Build the `trading/trade-log/<initials>.csv` row (columns in `trading/trade-log/README.md`; `side` refers to `deal_ccy`; the next unused id, for example KN-007; card ID, driver, trigger, zone, stop and target from the card and the plan; `closes_id` for an exit). Show the row and the platform trade note side by side and ask "Add this row?". Append it only after the member says yes; append only, never edit an earlier row, and only to the member's own file. If the note was already placed with different wording, the row follows the note and the difference goes in `note`.
3. **Check.** Run `python3 output/tools/tradelog_check.py` and report errors, deal-limit breaks, the speculative count and primary-task progress. Ask for the screenshot to be saved as `data/screenshots/<initials>_<yyyymmdd_hhmm>_<what>.png` (Claude saves it there if the member uploaded it to the session).
4. **Push straight to `main`, own files only** (author decision, 2 December 2026: no member branches or pull requests during trading). Run `git fetch origin && git checkout main && git pull --rebase origin main`, stage only the member's own files (names or folders carrying their initials: `trading/trade-log/<initials>.csv`, `cards/<initials>_*`, `trading/analysis/ta_log_<initials>.csv`, `trading/analysis/<initials>_*`, `trading/analysis/ta/` files the member made, `data/screenshots/<initials>_*`, `data/exports/` only for the data owner), commit as `<initials>: <tag> <pair> <date time>`, then `git push origin main`. If the push is rejected because someone else pushed first, run `git pull --rebase origin main` and push again. Never force-push, never stage or edit another member's file, never rewrite an earlier trade-log row. On a rebase conflict in a file that is not the member's own, stop and tell the member.
5. **Confirm.** Report the commit pushed to `main` and the GitHub link to the member's trade-log file.
End with one line: what was logged, the checker result and the commit pushed to `main`.

## For the report (after trading)
The log, the reports and the trade log let the team test the zones against its own fills: compare each fill with the price when the card was written, and count how many stops and targets came from zones that held. Present the zones as an execution and risk tool, not a forecast; evidence on technical rules in FX is mixed, and the window is about seven trading days (team plan 6.5; fetch list row 25). FRED data are official (Federal Reserve) and can back rate figures, each with an evidence-log row.

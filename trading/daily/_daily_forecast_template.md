# Daily forecast review: <Weekday d Month yyyy>, <hh:mm> ICT (day <n> of 5)

**Reviewer:** <initials>, for the group (<tool>). **Previous review:** `<file>`. **Trading ends:** 12:00 ICT, Tue 8 Dec 2026. Every section below is kept, in this order, in every review; a review is never edited after it is pushed (a later view is a new file).

## 1. Prompts (copy and paste)

**1a. Next daily review** (reviewer, every morning before 08:30 ICT; one message; fill in item 4)
1. GitHub link (https://github.com/kienducnguyen317-netizen/FMI-A3/tree/main)
2. "Skill: /fx-ta-analysis; I am kn; daily forecast review for the group, all five pairs (USD/CNH, USD/JPY, EUR/USD, GBP/USD, AUD/USD); pull main first; start from the latest `<DDMMYYYY>_daily_forecast*.md` in the latest day folder `trading/daily/<DDMMYYYY>/` (it holds the verdicts, triggers and cards; open `docs/ASM3_pair_outlook_20261202.md` only if a figure is missing) and the team trade logs in `trading/trade-log/`; check each pair's drivers and 'wrong if' triggers against the news below and, if web search is available, primary sources dated today; write a new file `trading/daily/<DDMMYYYY>/<DDMMYYYY>_daily_forecast.md` (one per day, after the 08:15 fixing; a second review the same day only if a trigger is hit, then keep only the version that stands) following `trading/daily/_daily_forecast_template.md` exactly, including these prompts with today's date; push only that new file, straight to main"
3. "Mark anything unverified; never invent a figure; keep every section of the template, in order."
4. What happened since the last review: the morning PBoC fixing and its estimate; release results against consensus (eg: payrolls +60K vs +90K); headlines (central bank comments, Japanese intervention warnings, US-China trade); current prices if available (app step 5 or StockTrak)

**1b. Trade prompt for members** (one message; item 4 is the pair's card from section 5 of this file)
1. GitHub link (https://github.com/kienducnguyen317-netizen/FMI-A3/tree/main)
2. "Skill: /fx-ta-analysis; I am <initials> (kn/tt/nn/pn); review my open positions (if available); fetch, edit and push files named with my initials only (kn/tt/nn/pn), straight to main"
3. Copy block for Claude (from the app's Report tab, one per pair; app step 4 as in section 4 of this file)
4. Forecast card: paste the pair's card from section 5 of this file (`trading/daily/<DDMMYYYY>/<this file>`)
5. TradingView Fibonacci screenshot (daily chart, 1D)
6. Buy purpose (Buy for reserve / hedge / speculate)

7. Go ahead only on **Enter** (or a required purchase). After the fill: "Log this trade" with the StockTrak confirmation and the trade note.

## 2. Inputs used
- PBoC fixing and estimate: <value, estimate, gap; source, date>
- Releases against consensus: <release, actual vs consensus; source, date>
- Headlines: <one line each; source, date>
- Prices: <pair, price, source, time ICT>

## 3. Per-pair review

| Pair | Status (Holds / Weakened / Invalidated) | Reason (dated source) | Nearest trigger and distance | Verdict | Team holds |
|---|---|---|---|---|---|
| USD/CNH | | | | | |
| USD/JPY | | | | | |
| EUR/USD | | | | | |
| GBP/USD | | | | | |
| AUD/USD | | | | | |

**Changes from the previous review:** <verdict or app-option changes, or "none">. If a verdict changes, each member adds a dated line to their own card's change log before trading on it.

## 4. Which option to select in the app (step 4, "What the view card says")

| App pair | Verdict today | Select |
|---|---|---|
| USDCNY | | CNY gets stronger (USD/CNY number DOWN): buy CNY (close later with Sell) / CNY gets weaker (USD/CNY number UP): do not buy CNY; sell speculative CNY you hold, never the required purchase |
| USDJPY | | JPY gets stronger (USD/JPY number DOWN): buy JPY (close later with Sell) / JPY gets weaker ... |
| EURUSD | | EUR gets stronger (EUR/USD number UP): buy EUR (close later with Sell) / EUR gets weaker (EUR/USD number DOWN): do not buy EUR; sell speculative EUR you hold, never the required purchase |
| GBPUSD | | GBP gets stronger ... / GBP gets weaker (GBP/USD number DOWN): do not buy GBP; sell speculative GBP you hold |
| AUDUSD | | AUD gets stronger ... / AUD gets weaker (AUD/USD number DOWN): do not buy AUD; sell speculative AUD you hold |

Required purchases do not wait for the app's verdict: <what is still due and when>.

## 5. Forecast cards for today (paste the pair's card as item 4 of prompt 1b)

**<PAIR>: <verdict>** (<confidence>; status <status>)
- Direction:
- Drivers:
- Window range to Tue 8 Dec: <range>. 3 months: <level>.
- Wrong if:
- Catalysts (ICT):
- Team holds:

(one card for each of the five pairs, same fields, same order)

## 6. Today's events (ICT)

| When | Event | Consensus or prior | Pairs |
|---|---|---|---|
<!-- Keep this standing row while the window spans a weekend, in date order: -->
| **Sat 5 Dec 05:00 to Mon 7 Dec 05:00** | **FX market closed for the weekend** (17:00 Fri to 17:00 Sun New York); no exit until the reopen, so a post-payrolls position is held over the weekend; spreads wide around the reopen; StockTrak's own order hours not confirmed | n/a | All |

## 7. Required purchases and trade count (`tradelog_check.py`, <time>)
- EUR reserve: <USD x of 250,000>; CNY: <x of 1,000,000>; JPY: <x of 50,000,000>
- Speculative transactions: <n> (at least 15; as many as the strategy supports)

## 8. Team chat summary (five lines)
1.
2.
3.
4.
5.

## 9. Unverified
<anything not confirmed by a primary source, or "none">

## 10. Sources (accessed <date, time ICT>)
- [<title>](<link>)

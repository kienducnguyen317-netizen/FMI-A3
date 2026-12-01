---
name: fx-ta-analysis
description: Use for ASM3 FX trading: card-led macro check, buy and sell zones from FRED data and TradingView, trade plan with risk checks, open-position review and a verdict.
---

# FX zone analysis (ASM3 trading: macro first, technical zones second)

Four-phase workflow for the BAFI3182 ASM3 team repository (Practical case 3, Corporation 3). It follows the team plan (`docs/ASM2_ASM3_team_plan.docx`, sections 5.2 and 6, Appendices C and D) and the tools in `trading/`:

- `trading/fx_ta/fx_ta.py`: the zone engine (Claude runs this; `--fred` downloads the pair's FRED series first).
- `trading/app/`: the RStudio Shiny app with the same rules, for members (parity tested by `trading/app/tests_parity.R`).
- `trading/charts/`: raw price files (FRED downloads, untouched); `trading/analysis/ta/`: zone reports; `trading/analysis/ta_log_<initials>.csv`: the running log.
- `cards/<initials>_<PAIR>.md`: each member's dated view card (the macro view and trade rule).
- `trade-log/<initials>.csv`: the member's own trades (open positions have `status` OPEN).

**Facts that shape every analysis**
- **Data:** the team's only free download is FRED (Federal Reserve H.10 noon rates): `DEXCHUS` USD/CNY, `DEXJPUS` USD/JPY, `DEXUSEU` EUR/USD, `DEXUSUK` GBP/USD, `DEXUSAL` AUD/USD (pages: https://fred.stlouisfed.org/series/<ID>, for example https://fred.stlouisfed.org/series/DEXJPUS). One rate per day (no high or low) and updated weekly. The tools run in close-only mode (ATR = average daily close-to-close move; stop buffer 1.0 ATR instead of 0.5) and warn when the last bar is more than 3 days old.
- **Final levels and today's price** come from TradingView's free live chart (built-in Fibonacci tool, EMA, RSI, ATR). Viewing and drawing are free; exporting is paid and is not used.
- **Every trade is against USD:** the platform has no cross trades, so a switch between two non-USD currencies takes two tickets and two fees.
- **Quote direction:** FRED and the team plan use market convention (USD/CNY, USD/JPY, EUR/USD, GBP/USD, AUD/USD). The TradingView chart linked from StockTrak for the yuan is CNH/USD (dollars per offshore yuan), the flip of USD/CNY: on it, number **up** means the yuan is stronger. Always state which convention a level is in.

Phases:
- **Phase 0 - Card, calendar and data check.** **Never skip it.** No card, no direction: Phase 1 may describe levels, but every verdict is `Stay out`.
- **Phase 1 - Zones:** run the zone engine on the FRED file and explain the result in plain words.
- **Phase 2 - Trade plan and risk check:** entry, stop, target, tickets and USD risk, checked against the team's risk rules and the open positions, then confirmed on the live TradingView chart.
- **Phase 3 - Review open positions:** for every OPEN row in the member's trade log, hold, take profit, move the stop to entry, or close. **Runs whenever there are open positions, before Phase 2.**

Every reply that runs a phase ends with **Today's verdict**.

## Detect what to do
- "Analyse <pair>", a FRED file, or a TradingView screenshot → Phase 0, then Phase 3 if the member has open positions, then Phases 1 and 2, in one reply.
- A TradingView screenshot with a Fibonacci drawing → check the anchors (low to high for an up-leg, high to low for a down-leg, on completed swing points, not the current bar), the quote direction, and whether a second tool agrees inside 38.2 to 61.8%.
- "Review my positions" or news about a pair held → Phase 0 and Phase 3 for those pairs.
- "I bought / sold ..." → do not write a trade-log row. Prepare the row text (including the `technical_zone` field) for the member to check and add to their own file, as `CLAUDE.md` requires.
- "What's the verdict?" with no new file → answer from the latest rows of `trading/analysis/ta_log_<initials>.csv` and say how old the data is.
- First ask which member is running the session (if not stated) and touch only that member's files.

Research and process support for a university simulation, not investment advice. Say so once per reply, briefly. Never invent prices, levels or news: every figure comes from a FRED file, a TradingView or platform screenshot, or a cited, dated source. Files in `trading/app/demo/` are synthetic: practice only.

---

## Phase 0 - Card, calendar and data check
1. Read the member's card for the pair (`cards/<initials>_<PAIR>.md`), including its change log. Record the card ID, the direction for the non-USD currency (`foreign_up` or `foreign_down`), the invalidation level and the dated catalysts.
2. Translate the direction into screen terms for each convention in use: on USD/JPY and USD/CNY the foreign currency strengthening means the number goes **down**; on EUR/USD, GBP/USD, AUD/USD and on TradingView's CNH/USD it means the number goes **up**.
3. List releases in the next 48 hours from the card and the team plan calendar (US jobs, RBA, FOMC, US CPI, PBoC fixing at about 08:15 ICT). If one is within 30 minutes, the verdict is `Wait` whatever the chart shows.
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

Use open positions from all members' trade logs for the caps (one shared account), reading only. Then ask the member to confirm the zone on TradingView's live chart (redraw the Fibonacci on the same swing points) and the platform's current quote and spread. Give the number of tickets, the order to place them (first ticket at the zone's near edge), the stop and target, and the USD loss and gain. End with the `technical_zone` line to paste into the trade log.

## Phase 3 - Review open positions
For each OPEN row in the member's trade log, using today's price:

| Verdict | When |
|---|---|
| **Hold** | Stop and target not reached; card still valid. State the stop |
| **Take profit** | First target reached: close part (say how much, usually half) and move the stop to entry |
| **Move stop to entry** | Price has covered at least 1R in favour |
| **Close** | Stop reached, card invalidated, or a release is about to hit a position the card did not plan to hold through |

Never widen a stop. A stop moves only towards profit. Record the reason for every Close in the member's card change log if the view changed.

---

## Today's verdict (end of every reply that runs a phase)

1. **Card line:** card ID, direction in screen terms, next catalyst with time (ICT), e.g. `kn-USDJPY-v1: JPY stronger (USD/JPY down); next: US jobs Fri 4 Dec 20:30.`
2. **Data line:** source and last bar date, e.g. `FRED DEXJPUS to 27 Nov (4 days old); live price checked on TradingView: 158.40.`
3. **Verdict table:** open positions first, then pairs analysed. Columns: pair, held (yes/no), verdict, zone, entry / stop / target, reward to risk, tickets, one-line reason, what would change it.

Verdict words (only these): **Enter: buy X** or **Enter: sell X** (add "half size" when the trend filter disagrees), **Wait for zone** (state the zone), **Wait** (name the blocker), **Stay out** (no card, card invalidated, or a cap or loss limit reached); for open positions **Hold**, **Take profit**, **Move stop to entry**, **Close**. Never give Enter against the card's direction, and never on a stale last bar without today's price.

---

## Log (memory between sessions)
After each analysed pair, append one row to `trading/analysis/ta_log_<initials>.csv` (create it from `trading/analysis/ta_log_template.csv` if missing; append only; one writer per file):
`date_ict,time_ict,member,pair,card_id,view,data_file,last_bar,last_close,trend,atr14,rsi14,zone_low,zone_high,tools,entry,stop,target,rr,verdict,report_file,note`
Leave a field empty rather than guess. Commit with `<initials>: TA <PAIR> <date>` and push, then remind the member to open a pull request (see `docs/TEAM_SYNC.md`).

## For the report (after trading)
The log, the reports and the trade log let the team test the zones against its own fills: compare each fill with the price when the card was written, and count how many stops and targets came from zones that held. Present the zones as an execution and risk tool, not a forecast; evidence on technical rules in FX is mixed, and the window is about seven trading days (team plan 6.5; fetch list row 25). FRED data are official (Federal Reserve) and can back rate figures, each with an evidence-log row.

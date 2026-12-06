# Daily forecast review: Sunday 6 December 2026, 07:35 ICT (weekend review 2; market closed) (between days 4 and 5)

**Reviewer:** kn, for the group (Claude Code session, web search). **Previous review:** `trading/daily/05122026/05122026_daily_forecast_weekend.md` (08:15 ICT, 5 Dec). Weekend reviews were decided on 5 Dec (`docs/decisions_log.md`): KN-004 is held through the weekend, and weekend news can open Monday's prices away from Friday's close. Plan for the last two days: `trading/daily/game_plan_07-08122026.md`. **Trading ends:** 12:00 ICT, Tue 8 Dec 2026. Every section below is kept, in this order, in every review; a review is never edited after it is pushed (a later view is a new file).

## 1. Prompts (copy and paste)

**1a. Next daily review** (reviewer, Monday after the 08:15 fixing; one message; fill in item 4)
1. GitHub link (https://github.com/kienducnguyen317-netizen/FMI-A3/tree/main)
2. "Skill: /fx-ta-analysis; I am kn; daily forecast review for the group, all five pairs (USD/CNH, USD/JPY, EUR/USD, GBP/USD, AUD/USD); pull main first; start from the latest `<DDMMYYYY>_daily_forecast*.md` in the latest day folder `trading/daily/<DDMMYYYY>/` (it holds the verdicts, triggers and cards; open `docs/ASM3_pair_outlook_20261202.md` only if a figure is missing) and the team trade logs in `trading/trade-log/`; check each pair's drivers and 'wrong if' triggers against the news below and, if web search is available, primary sources dated today; write a new file `trading/daily/<DDMMYYYY>/<DDMMYYYY>_daily_forecast.md` (one per day, after the 08:15 fixing; a second review the same day only if a trigger is hit, then keep only the version that stands) following `trading/daily/_daily_forecast_template.md` exactly, including these prompts with today's date; push only that new file, straight to main"
3. "Mark anything unverified; never invent a figure; keep every section of the template, in order."
4. What happened since the last review: the Monday PBoC fixing and its estimate; any gap at the reopen against Friday's close (StockTrak: USD/JPY 160.72, EUR/USD 1.08275, CNH/USD 0.149941); weekend and Monday headlines; first StockTrak prices for all five pairs; KN-004's sell-screen order total.

(Short form: "I am kn, begin trading day" with item 4.)

**1b. Trade prompt for members** (one message; item 4 is the pair's card from section 5 of this file, or of Monday's review once written). **No trades until the Monday reopen (05:00 ICT), and none in its first hour.**
1. GitHub link (https://github.com/kienducnguyen317-netizen/FMI-A3/tree/main)
2. "Skill: /fx-ta-analysis; I am <initials> (kn/tt/nn/pn); review my open positions (if available); fetch, edit and push files named with my initials only (kn/tt/nn/pn), straight to main"
3. Copy block for Claude (from the app's Report tab, one per pair; app step 4 as in section 4 of this file)
4. Forecast card: paste the pair's card from section 5 of this file (`trading/daily/06122026/06122026_daily_forecast.md`)
5. TradingView Fibonacci screenshot (daily chart, 1D)
6. Buy purpose (Buy for reserve / hedge / speculate)

7. Go ahead only on **Enter**. After the fill: "Log this trade" with the StockTrak confirmation and the trade note. Check that the app's step 4 option matches section 4 below before reading any verdict.

## 2. Inputs used
- **No market prices since Friday's close** (market closed). StockTrak close (derived from the 5 Dec 07:40 positions screen): EUR/USD 1.08275; JPY/USD 0.00622181 (USD/JPY 160.72); CNH/USD 0.149941 (USD/CNH 6.6693). Reuters-based close: DXY 104.86, EUR/USD 1.0834, GBP/USD 1.2988, USD/JPY 160.64 (day-close report, 4 Dec).
- **Dollar:** up about 1% on the week before payrolls and a sixth straight weekly gain, the longest since December 2024 (Yahoo Finance/Reuters, 4 Dec).
- **Fed (meeting ends Wed 9 Dec New York, Thu 10 Dec about 02:00 ICT):** previews still see a near-certain quarter-point hike next week despite payrolls (−6K), with a small chance of a half point; the dot plot matters most for the dollar if the hike is 25bp (Marc to Market; FXStreet week ahead, 4 Dec). After the window.
- **Japan:** no weekend action or new statement found. Katayama's line stands: Japan is ready for bold action against rapid, one-sided moves; the Finance Ministry let USD/JPY trade above 160 for several sessions without acting (MarketScreener; MENAFN, week of 1 Dec). Japan Q3 GDP final estimate Tue 8 Dec 06:50 ICT.
- **China:** November trade on Tue 8 Dec; CPI and PPI on Wed 9 Dec (after the window). One preview expects exports +31.0% y/y and imports +43.0% y/y (its own forecasts; treat with caution). The PBoC keeps nudging the fixing lower (Marc to Market, 4 Dec). FX reserves (usually the 7th): no date or time confirmed.
- **Australia:** previews see the RBA on hold on Tue 8 Dec (10:30 ICT) "for the foreseeable future" (FXStreet week ahead, 4 Dec).
- **UK:** no source found for the Bailey speech date or time.
- **Weekend headlines (to 07:35 ICT Sun):** none found that change a view.

## 3. Per-pair review

| Pair | Status (Holds / Weakened / Invalidated) | Reason (dated source) | Nearest trigger and distance | Verdict | Team holds |
|---|---|---|---|---|---|
| USD/CNH | **Holds** | PBoC still nudging the fixing lower; no weekend change; China trade Tue (Marc to Market, 4 Dec) | Fixing above 6.7100 for two sessions (next Mon 08:15); CNH above 6.70: about 0.5% above 6.6693 | Buy CNH, in the zone only (CNH/USD 0.14939 or lower; Friday 0.149941, 0.4% above) | CNH 1,000,000 PRIMARY |
| USD/JPY | **Holds** | No weekend action; Tokyo's bold-action line stands, but it has tolerated levels above 160; a near-certain Fed hike keeps the carry in USD's favour (MarketScreener; Marc to Market, 4 Dec) | Above 162 for two days with no action: **0.8%** above 160.72 | Buy JPY, small; KN-004 held | JPY 50,000,000 PRIMARY; **SPEC KN-004 OPEN** |
| EUR/USD | **Weakened** | Unchanged since Friday: one-day rise on payrolls inside a sixth weekly fall; Fed hike still expected (FXStreet, 4 Dec) | Close above 1.100: about **1.6%** above 1.08275 | Stay in USD | EUR 250,000 PRIMARY |
| GBP/USD | **Weakened** | Unchanged; below 1.30; Bailey speech time not found | Close above 1.316: about **1.3%** above 1.2988 | Stay in USD | None |
| AUD/USD | **Weakened** | RBA hold expected for the foreseeable future, so a hawkish surprise (the card's trigger) is less likely (FXStreet week ahead, 4 Dec) | RBA Tue 8 Dec 10:30; close above 0.668 | Stay in USD until the RBA | None |

**Changes from the previous review:** none. One expectation added: the RBA hold looks firmer, so the AUD buy case on Tuesday is less likely. The gap table in `05122026_daily_forecast_weekend.md` (section 3) applies at the Monday reopen.

## 4. Which option to select in the app (step 4, "What the view card says")

| App pair | Verdict today | Select |
|---|---|---|
| USDCNY | Buy CNH (in the zone only) | CNY gets stronger (USD/CNY number DOWN): buy CNY (close later with Sell) |
| USDJPY | Buy JPY, small | JPY gets stronger (USD/JPY number DOWN): buy JPY (close later with Sell) |
| EURUSD | Stay in USD (Weakened) | EUR gets weaker (EUR/USD number DOWN): do not buy EUR; sell speculative EUR you hold, never the required purchase |
| GBPUSD | Stay in USD (Weakened) | GBP gets weaker (GBP/USD number DOWN): do not buy GBP; sell speculative GBP you hold |
| AUDUSD | Stay in USD (Weakened; until the RBA on 8 Dec) | AUD gets weaker (AUD/USD number DOWN): do not buy AUD; sell speculative AUD you hold |

Required purchases do not wait for the app's verdict: **none due** (all three complete; never sold).

## 5. Forecast cards for today (paste the pair's card as item 4 of prompt 1b)

**USD/CNH: Buy CNH** (medium confidence; status Holds)
- Direction: CNH stronger, so USD/CNH falls and StockTrak's CNH/USD rises.
- Drivers: exporters' year-end conversion; the PBoC nudging the fixing lower (6.7050 on 4 Dec); a weaker dollar after payrolls.
- Window range to Tue 8 Dec: 6.62 to 6.68 (CNH/USD 0.1497 to 0.1511). 3 months: 6.60.
- Wrong if: the fixing is above 6.7100 for two sessions; the gap to estimates passes about 550 pips; CNH trades above 6.70; the reserve ratio goes to 8%.
- Catalysts (ICT): fixing Mon 7 Dec about 08:15; China FX reserves (time to confirm); China trade Tue 8 Dec (about 10:00, to confirm).
- Team holds: CNH 1,000,000 PRIMARY; no speculative CNH (buy only at CNH/USD 0.14939 or lower, prefer 0.14925; stop 0.14889; target 0.15015; rerun the zone on Monday).

**USD/JPY: Buy JPY, small** (low to medium confidence; status Holds)
- Direction: JPY stronger, so USD/JPY falls and StockTrak's JPY/USD rises.
- Drivers: USD/JPY above 160 in the intervention zone; Katayama's bold-action line and US-Japan coordination; BoJ hike expected on 18 Dec; a near-certain Fed hike keeps carry in USD's favour, so the size stays small.
- Window range: 157.0 to 162.5. 3 months: 155.
- Wrong if: USD/JPY holds above 162 for two days with no action and no sharper warnings; BoJ sources point to January.
- Catalysts: Finance Ministry comments at any time; the Monday reopen; Japan Q3 GDP final Tue 06:50.
- Team holds: JPY 50,000,000 PRIMARY; SPEC JPY 7,500,000 (KN-004) at JPY/USD 0.0062181: +0.08R at Friday's close; stop USD 46,296.30 (daily close), move stop to entry at USD 46,972.50, target USD 47,250.00 (order totals).

**EUR/USD: Stay in USD** (low to medium confidence; status Weakened)
- Direction: EUR flat; no speculative EUR buy.
- Drivers: ECB hike on 17 Dec priced; a Fed hike on 9 Dec still near-certain after payrolls; sixth weekly fall.
- Window range: 1.080 to 1.098. 3 months: 1.085.
- Wrong if: EUR/USD closes above 1.100; ECB speakers point to another hike in early 2027; a second weak US release.
- Catalysts: ECB speakers (times not found); FOMC and US CPI on 10 Dec ICT (after the window).
- Team holds: EUR 250,000 PRIMARY (reserve complete); no speculative EUR.

**GBP/USD: Stay in USD** (medium confidence; status Weakened)
- Direction: GBP flat.
- Drivers: BoE hike priced (about 85%) more firmly than economists expect; GBP below 1.30.
- Window range: 1.292 to 1.316. 3 months: 1.295.
- Wrong if: GBP/USD closes above 1.316; MPC speakers converge on a December hike (the weak-payrolls half is met).
- Catalysts: Governor Bailey speech (date and time not confirmed).
- Team holds: none.

**AUD/USD: Stay in USD** (medium confidence; status Weakened)
- Direction: AUD flat, until the RBA.
- Drivers: RBA hold at 4.85% expected "for the foreseeable future"; Q3 GDP missed; China demand soft; weaker dollar after payrolls.
- Window range: 0.655 to 0.668. 3 months: 0.655.
- Wrong if: the RBA hikes or restores its tightening bias (then switch the app to "AUD gets stronger"); AUD/USD closes above 0.668.
- Catalysts: China trade Tue 8 Dec; RBA decision Tue 8 Dec 10:30 (trading ends 12:00).
- Team holds: none.

## 6. Today's events (ICT)

| When | Event | Consensus or prior | Pairs |
|---|---|---|---|
| **Sat 5 Dec 05:00 to Mon 7 Dec 05:00** | **FX market closed for the weekend** (17:00 Fri to 17:00 Sun New York); no exit until the reopen; spreads wide around the reopen; StockTrak's own order hours not confirmed | n/a | All |
| Sun 6 Dec, any time | Weekend headline risk: Japanese officials; China policy; geopolitics (Fed in its quiet period) | n/a | JPY, CNH, AUD |
| **Mon 7 Dec 05:00** | Market reopens; no orders until 06:00; check for gaps against Friday's close | USD/JPY 160.72, EUR/USD 1.08275, CNH/USD 0.149941 (StockTrak) | All |
| Mon 7 Dec 06:00 | KN-004 order total; gap table (`05122026_daily_forecast_weekend.md`, section 3) | Sell all 47,250; move stop 46,972.50; stop 46,296.30 (daily close) | JPY |
| Mon 7 Dec about 08:15 | PBoC fixing, then "begin trading day" (`07122026_daily_forecast.md`) and zone reruns | Prior 6.7050 | CNH, AUD |
| Mon 7 Dec (times to confirm) | China Nov FX reserves; BoE Governor Bailey speech | n/a | CNH; GBP |
| Tue 8 Dec 05:00 | Daily close: check stops | n/a | All |
| Tue 8 Dec 06:50 | Japan Q3 GDP, final estimate | Preliminary figure to confirm | JPY |
| Tue 8 Dec about 10:00 and 10:30 | China Nov trade; RBA decision | Exports +31.0% y/y (one preview); hold at 4.85% | CNH, AUD |
| **Tue 8 Dec 11:45 / 12:00** | Time stop for speculative positions / trading ends | n/a | All |

## 7. Required purchases and trade count (`tradelog_check.py`, 6 Dec 07:35)
- EUR reserve: **USD 271,151 of 250,000 (met)**; CNY: 1,000,000 of 1,000,000 (met); JPY: 50,000,000 of 50,000,000 (met). Fees to date USD 140 on 14 tickets (USD 10 assumed per ticket).
- Transactions towards the 15: **14** (all trades count; author decision 5 Dec), of which SPEC 3 (2 opening, 1 closing). One more meets the case minimum; the aim is as many card-led trades as the zones support (game plan addendum). Portfolio USD 5,000,405.15 (+0.01%) at Friday's close.

## 8. Team chat summary (five lines)
1. Weekend: no Japanese action, no news that changes a view; market reopens Mon 05:00 ICT, no orders before 06:00.
2. Verdicts unchanged: buy CNH (zone only, 0.14939 or lower), buy JPY small; Stay in USD on EUR, GBP, AUD. All required purchases done.
3. Fed still expected to hike on 9 Dec despite payrolls; RBA hold looks firm, so an AUD trade on Tuesday is unlikely.
4. KN-004 held (+0.08R at Friday's close); Monday 06:00 kn checks the order total against the gap table.
5. Monday: fixing 08:15, then zone reruns for CNH and JPY; each member brings a card-led setup (game plan, `trading/daily/game_plan_07-08122026.md`); all speculative positions closed by 11:45 Tue.

## 9. Unverified
Friday closing levels (secondary, Reuters-based; StockTrak levels derived); Fed pricing after payrolls (previews, not futures data); the China export and import forecasts (one preview); the times of China's FX reserves, China trade data and the Bailey speech; Japan's preliminary Q3 GDP figure; StockTrak's order hours around the reopen; weekend headlines after 07:35 ICT Sun.

## 10. Sources (accessed 6 Dec 2026, 07:20 to 07:35 ICT)
- [Marc to Market: Week ahead: Fed to hike after economy loses jobs](https://www.marctomarket.com/2026/12/week-ahead-fed-to-hike-after-economy.html)
- [FXStreet: Week ahead: five central banks decide but US CPI might steal the show](https://www.fxstreet.com/analysis/week-ahead-five-central-banks-decide-but-us-cpi-might-steal-the-show-202612041203)
- [FXStreet: Japanese Yen firms after NFP shock, but monetary policy limits upside](https://www.fxstreet.com/news/japanese-yen-gains-on-us-jobs-shock-but-unchanged-fed-rate-hike-bets-could-cap-upside-202612041358)
- [Yahoo Finance: Dollar heads for sixth weekly gain as bets on Fed tightening grow](https://finance.yahoo.com/markets/currencies/articles/dollar-heads-sixth-weekly-gain-021529818.html)
- [MarketScreener: Yen again facing intervention risk ahead of Fed, BOJ meetings](https://www.marketscreener.com/news/yen-again-facing-intervention-risk-ahead-of-fed-boj-meetings-ce7851d2d98bff26)
- [MENAFN: Japan is ready for bold action on the yen](https://menafn.com/1112056736/Japan-Is-Ready-For-Bold-Action-On-The-Yen)
- [The Library: Forex day close report, 4 Dec 2026](https://thelibraryestate.com/forex-day-close-report-dollars-sixth-weekly-gain-survives-a-payrolls-shock-as-yen-closes-past-160-dec-4-2026/)
- [TradingView (Newsquawk): Week ahead: FOMC, RBA, BoC, SNB, UK GDP, China trade and inflation](https://www.tradingview.com/news/forexlive:5f546ee64094b:0-newsquawk-week-ahead-fomc-rba-boc-snb-uk-gdp-aussie-jobs-china-trade-and-inflation/)

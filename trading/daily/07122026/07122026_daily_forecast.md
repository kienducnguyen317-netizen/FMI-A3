# Daily forecast review: Monday 7 December 2026 (day 5 of 5, first half): DRAFT

**Status: DRAFT, prepared at about 08:00 ICT on Sunday 6 December 2026** from `trading/daily/06122026/06122026_daily_forecast.md` and `trading/daily/game_plan_07-08122026.md`. On Monday, after the 08:15 PBoC fixing, the reviewer completes this file in the format of `trading/daily/_daily_forecast_template.md` ("I am kn, begin trading day", Ask Claude prompt 2 below), keeps the checklists in sections A to D and removes this status line. Verdicts until then: those of the 6 Dec review (no changes). **Trading ends 12:00 ICT Tue 8 Dec**; all speculative positions are closed by 11:45 Tue (game plan).

## A. Positions going into Monday (trade logs, 6 Dec)

| Position | Levels | Status |
|---|---|---|
| **SPEC KN-004** JPY 7,500,000, bought at JPY/USD 0.0062181 (USD 46,635.68) | Stop USD 46,296.30 (0.006173, USD/JPY about 162.0), daily close; move stop to entry at USD 46,972.50 (0.006263); target USD 47,250.00 (0.0063); all order totals | OPEN, Hold; +0.08R at Friday's close (USD/JPY 160.72) |
| PRIMARY EUR 250,000 (KN-001, KN-002, KN-006 to KN-008) | Reserve USD 271,151 of 250,000 | Complete; never sold |
| PRIMARY CNH 1,000,000; PRIMARY JPY 50,000,000 | Requirements met | Complete; never sold |
| Watch: SPEC CNH (kn, nn) | Buy at CNH/USD 0.14939 or lower (prefer 0.14925); stop 0.14889; target 0.15015 (zone of 4 Dec, to rerun) | Friday close 0.149941, 0.4% above the buy level |
| Count | 14 transactions towards the 15 (all trades count, decision of 5 Dec); SPEC 3 | One more meets the minimum; aim for as many card-led trades as the zones support |

## B. Reopen and gap check (05:00 to 08:15 ICT)

Friday's StockTrak close: **USD/JPY 160.72 (JPY/USD 0.00622181), EUR/USD 1.08275, CNH/USD 0.149941.** No orders from 05:00 to 06:00 (wide spreads).

| At about 06:00, KN-004 sell-screen order total | Action |
|---|---|
| USD 47,250.00 or more | **Sell all** (target); trade note from Claude |
| USD 46,972.50 to 47,249.99 | **Move the stop to entry** (USD 46,635.68, daily close); Hold |
| USD 46,296.31 to 46,972.49 | **Hold** |
| USD 46,296.30 or less | Stop level reached, but the stop is a **daily close** (05:00 Tue): review at once against the card's "wrong if" (USD/JPY above 162 for two days); sell if the card is invalidated |

Gap of more than about 0.5% in any pair against Friday's close: name the weekend news that caused it (section 2 of the completed review) before any trade in that pair.

## C. Monday checklist (after the 08:15 fixing)

1. **Fixing** against 6.7050 (4 Dec) and the 6.7100 trigger (two sessions above it invalidates the CNH view); gap to the estimate against about 550 pips.
2. **First StockTrak prices**, all five pairs: EUR/USD, JPY/USD, CNH/USD, GBP/USD, AUD/USD.
3. **Zone reruns with Friday's bar** (app or `trading/fx_ta/fx_ta.py`, TradingView screenshot): USD/CNH (kn, nn) and USD/JPY (kn, tt). New zones replace the 4 Dec CNH zone only through a new zone report in `trading/analysis/ta/`.
4. **Entries only in a zone, scaled in** (game plan section 3): CNH 100,000 to 200,000 a ticket; new JPY positions 10,000,000 (closable in two tickets of 5,000,000). Every fill: log row, trade note naming the macro driver, the ASM2 link and the zone.
5. **EUR or GBP view check (kn's question of 6 Dec, "why stay when the USD is weaker"):** the cards stay at Stay in USD unless Monday gives a **second day** of dollar weakness. Condition for a change: EUR/USD (or GBP/USD) **holds above Friday's close through the Asian and European sessions** (EUR/USD above 1.0834, GBP/USD above 1.2988 at about 16:00 ICT) **and** no new hawkish Fed signal. Then, and only then: a dated line in the card's change log ("Stay in USD" to "Buy EUR, small", reason: payrolls −6K, revisions −78K, second day of dollar weakness), a zone rerun, a buy only in the zone with a stop and target, closed by 11:45 Tue. If the dollar recovers, the view stands and the reason is written in the review.
6. **China FX reserves and the Bailey speech:** find the times in the morning; no entry in a related pair in the 30 minutes before.

## D. Events (ICT)

| When | Event | Consensus or prior | Pairs |
|---|---|---|---|
| **Mon 7 Dec 05:00** | Market reopens (17:00 Sun New York); no orders until 06:00 | Friday close above | All |
| Mon 7 Dec 06:00 | KN-004 order total (section B) | n/a | JPY |
| Mon 7 Dec about 08:15 | PBoC fixing | Prior 6.7050 | CNH, AUD |
| Mon 7 Dec 09:00 to 11:30 | Asian session: entries in zones | n/a | CNH, JPY |
| Mon 7 Dec (times to confirm) | China Nov FX reserves; BoE Governor Bailey speech | n/a | CNH; GBP |
| Mon 7 Dec 14:00 to 16:00 | European open: second entry window; EUR/GBP condition checked at about 16:00 | n/a | All |
| Mon 7 Dec 20:00 to 23:00 | US session (no major US data); end of trading day 07122026 after the last trade | n/a | All |
| Tue 8 Dec 01:00 | US 3-year Treasury auction | n/a | USD, JPY |
| Tue 8 Dec 05:00 | Daily close: check every stop | n/a | All |
| Tue 8 Dec 06:50 | Japan Q3 GDP, final estimate | Preliminary figure to confirm | JPY |
| Tue 8 Dec about 10:00 and 10:30 | China Nov trade; RBA decision | Exports +31.0% y/y (one preview); hold at 4.85% | CNH, AUD |
| **Tue 8 Dec 11:45 / 12:00** | Time stop for speculative positions / trading ends | n/a | All |
| After the window | FOMC (Thu 10 Dec 02:00; 25bp hike to 4.00% to 4.25% expected), US CPI (Thu 10 Dec 20:30) | n/a | All |

## Ask Claude (paste into a Claude Code session; one message each)
1. **At about 06:00 ICT:** "Skill: /fx-ta-analysis; I am kn; KN-004 sell-screen order total USD <amount>, USD/JPY <rate>; apply section B of `trading/daily/07122026/07122026_daily_forecast.md`."
2. **After the 08:15 fixing:** "I am kn, begin trading day; fixing <rate> (estimate <rate if found>); StockTrak now: EUR/USD <rate>, JPY/USD <rate>, CNH/USD <rate>, GBP/USD <rate>, AUD/USD <rate>." Claude completes this DRAFT in the template format and pushes.
3. **Zone check (each member, for their pair):** prompt 1b of the completed review with the app's copy block and a TradingView screenshot.
4. **After each fill:** "I am <initials>; log this trade" with the Transaction History screenshot.
5. **At about 16:00 ICT:** "I am kn; EUR/GBP check: EUR/USD <rate>, GBP/USD <rate>; apply section C item 5."
6. **End of the day:** "I am kn, end of trading day 07122026" with the Transaction History, portfolio and positions screenshots and both exports.

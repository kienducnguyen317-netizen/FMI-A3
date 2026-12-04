# Daily forecast review: Saturday 5 December 2026 trading day (evening session from Friday 4 December, 20:00 ICT) (day 4 of 5): DRAFT

**Status: DRAFT, prepared at 13:30 ICT on 4 December 2026 for the payrolls session.** The team ended trading on 4 December early (no trades on 4 Dec); the session from 20:00 ICT on Friday 4 December to the weekend close (05:00 ICT Saturday 5 December) is logged as **5 December 2026** (author decision, 4 Dec; `daily_build.py` collects fills, analyses and review entries from 20:00 ICT on 4 Dec into `trading/daily/05122026/`; every log keeps the true ICT date and time). After the payrolls release, the reviewer completes this file in the format of `trading/daily/_daily_forecast_template.md` (Ask Claude prompt 1 below), keeps the plan in section 6 and removes this status line. Verdicts until then: those of `trading/daily/04122026/04122026_daily_forecast.md` (all Hold).

## Positions going into payrolls (from the trade logs, 4 Dec 13:30 ICT)

| Position | Levels (StockTrak quote, USD order totals for JPY 7,500,000) | Status |
|---|---|---|
| **SPEC KN-004** JPY 7,500,000, bought at JPY/USD 0.0062181 (USD 46,635.68) | Stop USD 46,296.30 (JPY/USD 0.0061728, USD/JPY 162.0), daily close; move stop to entry at USD 46,972.50 (0.006263); target USD 47,250.00 (0.0063) | OPEN, Hold, about +0.34R (4 Dec morning, secondary price) |
| PRIMARY EUR 100,000 (KN-001, KN-002) | Reserve 2 of 5; **USD 141,465.50 still to buy** (about EUR 135,000: 50,000 + 50,000 + 35,000) | Tickets 3 to 5 after payrolls |
| PRIMARY CNH 1,000,000; PRIMARY JPY 50,000,000 | Requirements met | Held; never sold |
| GBP and AUD | No holdings; cards say Stay in USD (`OUTLOOK-GBPUSD-20261202`, `OUTLOOK-AUDUSD-20261202`) | No trade unless a card changes |
| Watch: SPEC CNH 500,000 (kn) | Buy only at CNH/USD **0.14939 or lower** (prefer 0.14925); stop 0.14889 (daily close); target 0.15015 (`trading/analysis/ta/kn_USDCNY_20261204_1312.md`) | Wait for zone; **no entry from 20:00** |

## Payrolls plan: what to do at 20:30 ICT

**US November payrolls: Friday 4 December, 20:30 ICT (08:30 New York; BLS Employment Situation).** Consensus **+90K** (prior +165K); private +86K (Reuters); unemployment 4.1%. **No new entries from 20:00 to 20:30.** Read the headline number and the unemployment rate at 20:30; act from about **20:45** once spreads settle. About 8.5 hours remain to the weekend close (05:00 ICT Sat). Required purchases are never sold; every transaction gets a trade note and a log row.

| Result (against +90K, 4.1%) | USD | EUR reserve (3 tickets, USD 141,465.50 to buy) | CNH | KN-004 (JPY 7,500,000) | GBP | AUD |
|---|---|---|---|---|---|---|
| **Strong:** above about 150K, or unemployment 4.0% or lower | Up | EUR cheaper and the card holds: buy **2 tickets (EUR 50,000 each) tonight** after 20:45, the last (EUR 35,000) on Monday after 06:00 ICT (spreading is defensible when the card expects EUR weaker) | **CNH trigger met** (payrolls above 150K with DXY above 105): view **Invalidated**: no new CNH buys; the required CNH 1,000,000 is kept; each member's card gets a dated change-log line | Likely pushed towards the stop: check the order total; **close** on a daily close at or below USD 46,296.30 | Card strengthened: **Stay in USD** (GBP was at a 19-month low below 1.30) | Card strengthened: **Stay in USD** |
| **In line:** about 60K to 150K, unemployment 4.1% to 4.2% | Little change | Buy **2 tickets tonight** after 20:45, the last on Monday | No trigger: Wait for zone (CNH/USD 0.14939 or lower) | **Hold**; levels above | No trigger: **Stay in USD** | No trigger: **Stay in USD** |
| **Weak:** below about 50K with unemployment 4.3% or more | Down | **EUR view Invalidated** (EUR expected to rise): buy **all 3 tickets tonight** after 20:45 (EUR 50,000, 50,000 and 35,000) so the reserve does not get dearer; no speculative EUR until the card is updated | CNH view helped; price moves up away from the buy zone: Wait for zone (no chase) | Likely helped: at USD 46,972.50 or more **move the stop to entry** (46,635.68); at USD 47,250.00 or more **sell all** (take profit) | **Weakened**, not invalidated: the trigger needs a close above 1.316 **or** MPC speakers converging on a December hike together with weak payrolls; Bailey speaks Mon 7 Dec. No GBP buy until a card changes (then a dated change-log line first) | **Weakened**, not invalidated: the trigger is a close above 0.668 or a hawkish RBA on Tue 8 Dec 10:30. No AUD buy before the RBA unless AUD closes above 0.668 |

**Before the weekend close (decide at about 04:30 ICT Sat; the close is 05:00):** KN-004 cannot be exited from 05:00 Sat to 05:00 Mon. Suggested rule (kn to confirm): **hold over the weekend if the order total is at or above about USD 46,466 (−0.5R)**, because the card holds and Tokyo's intervention risk is the thesis; **close** if it is below that, or if USD/JPY is above 162, so a weekend gap cannot take it far through the stop.

## Ask Claude (paste into a Claude Code session; one message each)
(kn's session of 4 Dec: Claude reads the payrolls result itself at 20:35 ICT from the release and news (a scheduled reminder in that session), and asks kn only if it cannot reach or confirm it; kn still supplies StockTrak prices and KN-004's sell-screen order total.)
1. **At about 20:35 ICT (result in):** "Skill: /fx-ta-analysis; I am kn; payrolls result: <headline, e.g. +120K> vs +90K, unemployment <x.x>% vs 4.1%, revisions <if shown>; StockTrak now: EUR/USD <rate>, JPY/USD <rate>, CNH/USD <rate>, GBP/USD <rate>, AUD/USD <rate>; KN-004 sell-screen order total USD <amount>. Apply the payrolls plan in `trading/daily/05122026/05122026_daily_forecast.md`: which row applies, the forecast review for each pair (Holds / Weakened / Invalidated), Phase 3 for KN-004, how many EUR reserve tickets to buy now, and a trade note for each order; complete this DRAFT in the template format and push."
2. **After each fill:** "I am kn; log this trade" plus the Transaction History screenshot (or the fill: time, side, amount, price, USD amount, fee).
3. **At about 04:30 ICT Sat (before the weekend close):** "Skill: /fx-ta-analysis; I am kn; weekend check for KN-004: sell-screen order total USD <amount>, USD/JPY <rate>; apply the weekend rule in `trading/daily/05122026/05122026_daily_forecast.md` and give the verdict; if Close, the trade note."
4. **At the end of the session (after the last fill, or after the weekend check):** "I am kn, end of trading day 05122026" with the Transaction History and portfolio screenshots and both exports.

**After acting:** send the StockTrak confirmation for each fill (log rows, trade notes). Payrolls against consensus is the window's main event and a candidate for the report's one significant market event: record the result, the time and the moves in the 5 Dec team review with dated sources.

## Events (ICT)

| When | Event | Consensus or prior | Pairs |
|---|---|---|---|
| Fri 4 Dec 20:00 to 20:30 | No new entries (30-minute rule before payrolls) | n/a | All |
| **Fri 4 Dec 20:30** (08:30 New York) | **US payrolls (Nov)** | **+90K** (prior +165K); unemployment 4.1% | All |
| Sat 5 Dec about 04:30 | KN-004 weekend check | Weekend rule above | JPY |
| **Sat 5 Dec 05:00 to Mon 7 Dec 05:00** | **FX market closed for the weekend**; StockTrak's own order hours not confirmed | n/a | All |
| Mon 7 Dec (time to confirm) | BoE Governor Bailey speech; China Nov FX reserves | n/a | GBP; CNH |
| Tue 8 Dec about 10:00 and 10:30 | China Nov trade; RBA decision (trading ends 12:00) | Prior USD 105.3bn; hold at 4.85% | CNH, AUD |

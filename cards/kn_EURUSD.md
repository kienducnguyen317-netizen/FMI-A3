# View card: EUR/USD (member KN)

> **Status: DRAFT v1, condensed by Claude from the author's EUR/USD verdict (`docs/ASM3_pair_outlook_20261202.md`, 2 December research run); the author confirms the view.** Dated sources are evidence-log rows E27 and E28. Facts without a row are marked `[SOURCE NEEDED]`.

| Field | Entry |
|---|---|
| Card ID | KN-EURUSD-v1 |
| Written (date, time ICT) | 2 December 2026, 17:55 (after the EUR reserve tickets KN-001 and KN-002 of 10:17 and 10:18) |
| Data as at | FRED DEXUSEU to 23 Nov plus Alpha Vantage closes 24 Nov to 1 Dec (last close 1.08560); TradingView EURUSD 1.08560 at 17:52 ICT on 2 Dec |
| View horizon | Trading window (to 12:00 ICT Tue 8 Dec); the ECB meeting of 17 December falls after it |
| ASM2 link | Not the author's ASM2 pair (ASM2 is USD/CNY). View from the team pair outlook of 2 December |
| AI tools used for this card | Claude Code (Sonnet 5.5) condensed the outlook into this card (`docs/ai_use_ledger.md`) |

## 1. View
EUR weaker or flat against USD (EUR/USD number down): **stay in USD**, confidence medium. Window range 1.080 to 1.098, 3-month central 1.085 (80% range 1.040 to 1.130), CIP forward about 1.0926 (outlook, 2 Dec). The view is expressed by buying only the required EUR reserve (PRIMARY), spread to Mon 7 Dec, and by selling any speculative EUR held. No speculative EUR buy.

## 2. Macro drivers (each with a dated source)
| Driver | Reading | Source and date |
|---|---|---|
| Policy rate path (both central banks) | ECB deposit rate 2.50%; hike to 2.75% on 17 Dec about 98% priced, 71 of 71 economists in the Reuters poll. Fed hike of 9 to 10 Dec also priced. Two-year gap about 169bp in USD's favour | E27 (ECB, Reuters poll, 1 Dec 2026); E28 (US 2Y 4.80%, Germany 3.11%, Trading Economics, 1 Dec 2026, German 2Y REPORTED) |
| Inflation | November flash HICP 3.7%, core 2.4%, falling | E27 (Eurostat via Pollar, 1 Dec 2026) |
| Growth and employment | US payrolls Fri 4 Dec 20:30 ICT is the main in-window release | E07 (BLS schedule) |
| Risk sentiment, intervention, other | Bloomberg Economics sees December as the last ECB hike (euro-area rate support fades) | Outlook file, 2 Dec 2026 `[SOURCE NEEDED: Bloomberg Economics note]` |

## 3. Local, national and global chain (one line each)
- Local: Corporation 5 (case 5, Europe) needs a EUR reserve of at least USD 250,000 (EUR 235,000 in 5 tickets: 4 of 50,000 and 1 of 35,000); a weaker euro makes later tickets cheaper, so they are spread, mostly after payrolls.
- National: ECB hike fully priced and inflation falling, so no upside surprise from the ECB; the US rate gap stays in USD's favour.
- Global: dollar cycle and US payrolls decide the window; a weak payrolls print is the main risk to the view.

## 4. Dated catalysts inside the window
| Event | Date and time (ICT) | Expected | Why it matters for this pair |
|---|---|---|---|
| US non-farm payrolls | Fri 4 Dec, 20:30 | Strong enough to keep the USD gap | Below about 50K with unemployment at 4.3% or more would lift EUR/USD and invalidates the view |
| China trade data, RBA | Tue 8 Dec, about 10:00 and 10:30 | Indirect (risk sentiment) | Last tickets must be done before this |
| ECB decision (after the window) | Thu 17 Dec | Hike to 2.75%, priced | Positioning only |

## 5. FX theory used, and where it may fail
Interest differentials: a US two-year rate about 169bp above Germany's favours USD; the ECB hike is priced, so it adds nothing new (expectations and surprise). The view fails if US data disappoint sharply (the gap narrows) or ECB speakers point to hikes into 2027.

## 6. Expectation priced at entry
ECB 25bp on 17 Dec about 98% priced; CIP forward about 1.0926, above spot 1.0856, so a drift up to about 1.09 is already in the forward. Only a close above 1.100 would be a surprise.

## 7. Trade rule
| Item | Rule |
|---|---|
| Pair and direction | EUR/USD number down. No new buy of EUR. Sell speculative EUR held (none today; KN-001 and KN-002 are PRIMARY and are never sold to act on this view) |
| Size per ticket (inside the deal limit) | PRIMARY: EUR 50,000 (limit 10,000 to 50,000); 3 tickets left (50,000, 50,000, 35,000) |
| Buy or sell zone and tools that agree | Exit zone (sell speculative EUR): 1.13373 to 1.14697 (Fibonacci 38.2 to 61.8% of the leg 1.16840 to 1.11230, plus resistance 1.13728 to 1.13958, 3 touches). Zone is 480 pips above price and the leg is stale (price beyond its end): informational only |
| ATR (14, daily) used for the stop | 0.00454 (close-only FRED; 1.0 ATR buffer) |
| Reward to risk | 2.51 on the exit-zone plan (not traded) |
| Chart source and screenshot file | TradingView EURUSD daily; `data/screenshots/kn_20261202_1752_EURUSD.png` |
| Stop | 1.15151 (exit-zone plan only) |
| Target | 1.11230 (exit-zone plan only) |
| Maximum share of the account at risk for this thesis | No speculative thesis; PRIMARY reserve is a hedge |

## 8. What would prove the view wrong
- US payrolls below about 50K with unemployment at 4.3% or more.
- EUR/USD closes above 1.100.
- ECB speakers point to another hike in early 2027.
If any occurs, buy the remaining reserve tickets at once (the hedge no longer gains from waiting) and write a new dated entry below.

## 9. Change log (append only)
| Date and time (ICT) | Change of view or rule | Reason and dated source |
|---|---|---|
| 2 Dec 2026, 17:55 | v1 written: EUR weaker or flat, stay in USD; reserve bought as PRIMARY; no speculative EUR | Pair outlook of 2 Dec (E27, E28); zone report of 17:50 (`trading/analysis/ta/kn_EURUSD_20261202_1750.md`) agrees: trend down, EMA20 below EMA50, RSI 27.9. The 10:10 app run used the setting "EUR stronger" with no card, so its BUY zone (1.08245 to 1.10855) is void; the 17:50 run replaces it |
| 7 Dec 2026, 16:05 | **v2: tactical change to EUR stronger, to 11:45 Tue 8 Dec only.** Buy EUR, small: one position of EUR 10,000 to 50,000 (planned as two tickets of 25,000 so it can be closed in two parts), in a rerun zone only, no adds; close by 11:45 Tue 8 Dec at the latest. The reserve stays PRIMARY and is never sold. The medium-term view (rate gap favours USD, ECB hike priced) is unchanged | kn's condition of 7 Dec met: StockTrak EUR/USD 1.08575 at 16:04 ICT (bid 1.08574, ask 1.08576), above 1.0834; second day of dollar weakness after the payrolls miss (BLS, 4 Dec); no hawkish Fed signal (Fed blackout); DXY 104.73, −0.20% (TradingView, 16:00). Cause of today's move not confirmed by any news source (searches of 7 Dec reported a firmer dollar earlier in the day) |

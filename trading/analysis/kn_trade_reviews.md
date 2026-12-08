# Trade reviews: kn (Nguyen Duc Kien)

Dated assessments of kn's own trades, written at the time and never edited afterwards (a later view is a new dated entry). Fills come from the platform export; levels come from the zone report named in each entry. Material for the report (hedging against speculation, timing of required purchases) and for the Week 7 interview.

## 2026-12-02: EUR reserve tickets KN-001 and KN-002 (PRIMARY)

**Trades:** two buys of EUR 50,000 against USD at 10:17 and 10:18 ICT (platform time 12/01/2026 22:17 and 22:18, read as US Eastern) at 1.0854 and 1.0853, USD 108,534.50 in total plus USD 20 fees (`data/exports/TransactionHistory_2026-12-01.csv`; `trading/trade-log/kn.csv`).

**Entry quality.** The price was not a bad entry. The buys were at about 1.0853, near the bottom of the buy-EUR zone (61.8% retracement at 1.08245; zone 1.08245 to 1.10855), with RSI(14) at 27.9, stretched to the downside. The downtrend (EMA20 1.10099 below EMA50 1.11513) says more weakness is possible, not certain. Source: `trading/analysis/ta/EURUSD_20261202.md` (FRED DEXUSEU plus Alpha Vantage closes to 1 December 2026; today's price entered as 1.08520).

**Why PRIMARY and not SPEC.** The EUR reserve (at least USD 250,000 in the local currency, case 5) is required, so the trend decides the timing of the purchases, not whether they are made. The team plan spreads EUR 235,000 over five tickets to Monday 7 December, mostly after US payrolls (`docs/decisions_log.md`, 2 December 2026). A speculative EUR buy would have failed the rules: no card expects EUR to strengthen, the pair outlook says stay in USD on EUR, shorting is not allowed, and the zone's leg ended in April 2025.

**Departure from the plan.** Two tickets were bought before payrolls against a plan of one. If EUR/USD falls to about 1.075 before the second ticket would otherwise have been bought, the early ticket costs about USD 500 more than waiting (EUR 50,000 × about 0.010).

## 2026-12-02 19:17: USD/CNH forecast review (KN-USDCNY-v1): Weakened

**Check.** The author's restated view (card change log, 16:30) was checked against TradingView CNHUSD at 19:17 ICT (`data/screenshots/kn_20261202_1917_USDCNH.png`, indicative ICE data). No invalidation trigger was hit: CNH/USD 0.14967 is USD/CNH 6.6814, below the 6.70 trigger, and no daily close above the card stop (6.6928). The fixing and reserve-ratio triggers could not be checked for 2 December (no new fixing or announcement supplied).

**Why Weakened, not Holds.** The yuan lost about 0.27% between nn's PRIMARY fill (0.15008 = 6.6631, 16:45) and 19:17, leaving the price 0.17% from the card stop and 0.28% from the 6.70 trigger. TradingView shows CNH/USD −0.15% over one month, which does not support the "fifth monthly gain" claim (unverified either way: calendar month against rolling month). No driver has turned on the evidence available; the price is close to the triggers.

**Effect.** The required CNY purchase is not affected: it is a hedge of a known payment and the card still points to a stronger yuan, so kn buys the second CNH 500,000 ticket now (PRIMARY 2 of 2). No speculative entry or add while the view is Weakened.

## 2026-12-02 19:35: correction to the 19:17 review: Holds

The 19:17 entry compared two different price sources: nn's StockTrak fill (CNH/USD 0.15008, 16:45, NN-001) and TradingView's indicative ICE quote (0.14967, 19:17). On the same source the price did not move: TradingView showed 0.14972 at 16:23 (`ta_log_kn.csv`, 16:35 row) and 0.14967 at 19:17. The "0.27% fall" is withdrawn. StockTrak quotes CNH about 0.25 to 0.3% stronger than TradingView's indicative feed, so distances to triggers depend on the source: on TradingView the card stop (6.6928) is 0.17% away; on StockTrak's 0.15008 (6.6631) it is about 0.45% away and the 6.70 trigger about 0.55%. No trigger is hit and no driver has turned, so the forecast **holds**. The doubtful "fifth monthly gain" claim stays unverified. Lesson: compare prices from one source only; the platform quote decides fills and trigger checks for trades.

## 2026-12-02 19:30: CNY supplier ticket KN-003 (PRIMARY 2 of 2)

**Trade:** buy CNH 500,000 against USD at 19:25 ICT (platform 12/02/2026 07:25, US Eastern), price paid 0.15009 (USD/CNH about 6.6627), amount USD 75,044.00 plus USD 10 commission (`data/screenshots/kn_20261202_1925_StockTrak_transactionhistory.png`). With NN-001 (0.15008, 16:45 ICT) the CNY 1,000,000 payment is covered for USD 150,082 plus USD 20 fees.

**Why now.** The card expects a stronger yuan and the forecast held at the 19:20 check, so waiting would have been a bet against the card; no release was due within 30 minutes. The two tickets were bought one pip apart on the platform's quote.

**Timestamp correction.** The 19:17 correction entry above is headed 19:35 but was written at 19:20 ICT (commit d4683e5). The content stands.

## 2026-12-02 19:40: correction to the EUR reserve entry (KN-001, KN-002)

The StockTrak Transaction History (`data/screenshots/kn_20261202_1925_StockTrak_transactionhistory.png`) confirms both EUR tickets: 12/01/2026 22:17, EUR 50,000 at 1.08542, amount -54,271.00; 12/01/2026 22:18, EUR 50,000 at 1.08527, amount -54,263.50; commission -10 each. The platform shows US Eastern time, so the buys were at 10:17 and 10:18 ICT on 2 December; kn confirms buying at about 10 a.m. The times are therefore confirmed, no longer inferred. The prices in the first EUR entry (1.0854 and 1.0853) are the 4-decimal roundings of 1.08542 and 1.08527; the 5-decimal fills apply. The platform trade notes are rewritten in case 5 wording (EUR reserve in the local currency, not a lease payment) and follow the four-line format.

## 2026-12-02 19:55: correction: the EUR buy zone cited for KN-001 and KN-002 is void

The first EUR entry, the 19:40 correction and the trade-log rows KN-001 and KN-002 cite the buy-EUR zone 1.08245 to 1.10855 (10:10 zone report, `trading/analysis/ta/EURUSD_20261202.md`). That run used the setting "EUR stronger" with no card, and the EUR card (KN-EURUSD-v1, 17:55) records the zone as void. The two tickets were PRIMARY and did not need a zone: their reason is the case 5 reserve and the team plan's timing. "Entry quality" in the first entry is therefore withdrawn as a zone judgement. What stands: RSI(14) 27.9 and EMA20 below EMA50 (these do not depend on the view setting) show the euro was already falling and stretched when the tickets were bought. The trade-log rows are left unchanged (append only); this entry is the correction.

## 2026-12-02 21:15: correction notes added on the platform (KN-001, KN-002)

Source: Trade Notes export `data/exports/TradeNotes_12_1_2026_1.csv` (NoteCreateDate in US Eastern time; ICT = ET + 12 h). Notes added on the shared account between 21:08 and 21:12 ICT:

| Trade | Note added (ICT) | Text (as exported) | State |
|---|---|---|---|
| KN-001 (10:17) | 21:08:14 | "PRIMARY 1/5 (EUR reserve, local currency, case 5) ... fill 1.08542 ... Entry: no zone (PRIMARY); RSI 27.9 and EMA20 below" | Correct fill, time and reason; the text is cut at 300 characters (the four-line version was pasted); no CORRECTION prefix |
| KN-002 (10:18) | 21:08:32 | Four-line version, cut at "same conditi" | Superseded by the 21:09:56 note |
| KN-002 (10:18) | 21:09:56 | "PRIMARY 2/5 EUR reserve (case 5) \| BUY EUR 50,000 vs USD \| 2026-12-02 10:18 ICT \| fill 1.08527 \| Why: 2nd ticket bought before payrolls vs plan of 1; last 3 (EUR 135k) after payrolls, by 7 Dec \| No zone (PRIMARY)" | Correct; no CORRECTION prefix |

The same session added the corrected notes for NN-001 (21:10:36), TT-002 (21:11:25) and TT-004 (21:11:47); they match the texts drafted for nn and tt, without the CORRECTION prefix; nn and tt record them in their own files. On every corrected trade the most recent note (latest NoteCreateDate) is the correct one, so the report can state that the latest note on a trade stands. The trade-log rows KN-001 and KN-002 are unchanged (append only).

## 2026-12-03 09:24: SPEC 1, KN-004: buy JPY 7,500,000 (event entry)

**Trade:** buy JPY 7,500,000 against USD at 09:24 ICT (platform 12/02/2026 21:24 New York), USD 46,635.68 plus USD 10 (exact rate 0.0062181 JPY/USD, USD/JPY 160.82; the screen shows 0.00622). Source: `data/screenshots/kn_20261203_0924_StockTrak_KN-004.png`.

**Thesis.** Team outlook (OUTLOOK-USDJPY-20261202, held at the 3 Dec 08:05 review): above USD/JPY 160 the yen's fall is capped by a demonstrated joint intervention policy, and when Tokyo acts the move is large and fast. Carry favours USD, so the size is small.

**Why outside the zone rules.** The zone tool's buy-JPY zone (0.006254 to 0.006351) had failed: price was beyond its stop, the leg ended 58 bars earlier, and the trend filter was against the card. A pullback zone cannot time an intervention bet, so the author chose an event entry at half size instead of waiting (decision log, 3 Dec). Stop: a daily close below 0.006173 (the outlook's USD/JPY 162 trigger); target 0.006300 (50% of the 23 Oct to 2 Dec move on TradingView); reward to risk 1.81; loss at the stop about USD 339, gain at the target about USD 614.

**What to test in the report.** Whether an expectations-based event trade (intervention risk not priced) beat the zone rules; how close the fill (0.0062181) was to the expected price (0.00621881).

**Next check.** Daily close against 0.006173; MoF comments; US payrolls Fri 20:30 ICT (a strong print could push USD/JPY through 162).

## 2026-12-03 09:45: KN-004 exit levels in USD order totals

The platform's order screen shows an Estimated Order Total in USD, so the exit levels for KN-004 (JPY 7,500,000) are also given as order totals (JPY 7,500,000 × JPY/USD, before the USD 10 fee on each side):

| Level | Order total (USD) | JPY/USD | Action |
|---|---|---|---|
| Bought | 46,635.68 | 0.0062181 | Platform fill (the screen rounds the price to 0.00622; the amount gives the exact rate) |
| Target | 47,250.00 | 0.006300 | Sell all 7,500,000 (one ticket cannot be split: the JPY minimum is 5,000,000) |
| Move the stop to entry | 46,972.50 | 0.006263 | At +1R; the stop becomes a daily close at or below 46,635.68 |
| Stop | 46,296.30 | 0.006173 | Sell all on a daily close at or below (the outlook's USD/JPY 162 trigger) |

P&L before fees: about +614 at the target, about −339 at the stop. A check of the sell screen at about 09:40 showed an Estimated Order Total of USD 46,626.98 (about flat; unclear whether the fee is already deducted): no exit signal, position held.

**Move the stop to entry (rule, added at kn's request).** Once the trade is 1R in profit (order total 46,972.50, about USD +337, the same distance as the risk to the stop), the stop is raised from 46,296.30 to the entry, 46,635.68. From then on a fall back to entry closes the trade at about break-even (minus the two USD 10 fees) instead of a loss of about USD 339, and the target (47,250.00) stays in place. The stop only ever moves towards profit, never away from it. StockTrak does not move it automatically: kn checks the order total at each daily close, with a TradingView alert at JPY/USD 0.006263 as the reminder.

_Correction (10:31): the entry above was written at 10:30 ICT, not 09:45, and the sell-screen check time was not recorded (it was between 09:24 and 10:30)._

## 2026-12-03 20:45: KN-004 held through the Katayama-Bessent call (non-trade decision)

**Decision: Hold, no add** (two checks, written up at 20:45 ICT).

- **About 19:00 ICT:** the sell screen showed an expected order total of USD 46,750.50 (JPY/USD about 0.0062334, USD/JPY about 160.4): +USD 114.82 before fees, 0.34R. Not at the move-stop level (46,972.50) or the target (47,250.00), and no trim signal, so Hold.
- **Event:** a virtual call between Japan's Finance Minister Katayama and US Treasury Secretary Bessent was reported for about 14:00 GMT, 21:00 ICT on 3 Dec (Reuters via FXStreet, 3 Dec). kn expected a statement on US intervention on the yen; no official statement or intervention was found by about 19:00 ICT. News of the call had already pulled USD/JPY from about 161.47 to the mid-160s (secondary reports). MUFG expects action only after the Fed on 9 Dec. The call is the catalyst the trade was entered for, so the position is held through it with the stop unchanged; no add, because the position is already half size.
- **20:42 ICT portfolio screen:** JPY 57,500,000 at market value USD 358,529.18 (JPY/USD 0.0062353, USD/JPY about 160.4), so KN-004's share is about USD 46,764.68, +USD 129.00 before fees, 0.38R (derived from the screen's market value; the screen shows prices to 2 decimals only).
- **Carried forward:** the call's outcome, ISM services (22:00 ICT) and the weekend closure (Sat 05:00 to Mon 05:00 ICT, after payrolls) are in `trading/daily/04122026/04122026_daily_forecast.md` (DRAFT).

**Trade note to fix:** the platform note on KN-004 (export `data/exports/TradeNotes_12_2_2026.csv`) says "fill 0.00621881", which was the expected price on the order screen; the fill is 0.0062181 (USD 46,635.68 / 7,500,000). Add a CORRECTION note (text in the 3 Dec team review).

## 2026-12-04 22:19: KN-004 after US payrolls (non-trade decision; trading day 5 Dec, evening session)

**Decision: Hold** (Phase 3 position review).

- **Sell screen, 12/04/2026 10:19 New York (22:19 ICT 4 Dec):** JPY/USD bid 0.00623 (rounded); Estimated Order Total **USD 46,710.60**, so the exact rate is 0.0062281 (USD/JPY about 160.56). Screenshot `data/screenshots/kn_20261204_2219_StockTrak_KN-004_sellscreen.webp`; order not submitted.
- **Position:** +USD 74.92 before fees against entry 46,635.68; **+0.22R** (1R = USD 339.38). Below the move-stop level (46,972.50) and the target (47,250.00); far above the stop (46,296.30, daily close). Phase 3 verdict: **Hold**, stop unchanged.
- **Event:** payrolls −6K against +86K to +90K, unemployment 4.0%, revisions −78K (BLS, 4 Dec). The dollar fell against the euro (EUR/USD 1.08434 on StockTrak, from about 1.0800 before the release), but USD/JPY barely moved (about 160.4 on 3 Dec evening to 160.56): the miss helped the yen thesis less than expected, which the report can note as a limit of the rate-differential argument when markets still price a Fed hike next week.
- **Weekend:** the order total is above the proposed hold level (about USD 46,466, −0.5R), so under the weekend rule (kn to confirm) the position would be held over the weekend; final check at about 04:30 ICT Sat.

## 2026-12-05 04:21: KN-004 weekend check (non-trade decision; trading day 5 Dec)

**Decision: Hold over the weekend** (weekend rule, `docs/decisions_log.md`, 4 Dec).

- **Last StockTrak check (kn, about 22:35 ICT 4 Dec):** sell-screen order total USD 46,679 (+USD 43.32 before fees, +0.13R), USD 213 above the hold line (USD 46,466). StockTrak offers no stop order type (kn, 4 Dec), so the exit cannot be automated.
- **Public quotes after the release (secondary, intraday, not StockTrak):** USD/JPY about 160.50 to 160.58 after payrolls (FinScans; TipRanks; New York afternoon update, 4 Dec), far below the 162 cut-off and below the about 161.4 level that would put the order total at the hold line. No New York closing quote found.
- kn was not available at 04:20; under the rule's default the position is held through the weekend close (05:00 ICT Sat) and reviewed at the Monday reopen (05:00 ICT, 7 Dec) from the sell-screen order total. Stop USD 46,296.30 (daily close), move stop to entry at 46,972.50, target 47,250.00 unchanged.

## 2026-12-07 06:27: KN-004 at the Monday reopen (non-trade decision)

**Decision: Hold.** StockTrak quotes at 06:26 to 06:27 ICT (screen shows 12/06/2026 06:27 New York, a 12-hour clock: 18:27 Sunday New York): JPY/USD ask 0.0062234 (from a 250,000-unit buy quote, USD 1,555.86), so USD/JPY about 160.68 and KN-004's value about USD 46,675.80 at the ask (the sell screen's bid would be slightly lower): about +0.12R, between the stop (46,296.30) and the move-stop level (46,972.50). No gap: USD/JPY 160.72 at Friday's close. Other quotes: EUR/USD 1.08210 (Friday 1.08275), GBP/USD 1.29852 (1.2988), AUD/USD 0.65865, CNH/USD 0.15001 (0.149941). No pair moved more than 0.5%, so the weekend gap table needs no action. Screenshots `data/screenshots/kn_20261207_0627_StockTrak_quote_*.webp`; no orders submitted.

## 2026-12-07 10:25: USD/CNH, tool Enter overridden, Wait for zone (non-trade decision: avoided chase)

**Decision: Wait for zone** (zone report `trading/analysis/ta/kn_USDCNY_20261207_1016.md`; screenshot `data/screenshots/kn_20261207_1018_CNHUSD.webp`; `ta_log_kn.csv` 10:25 row).

- **Why not the tool's Enter:** the app used price 0.14994 (stale); TradingView showed CNH/USD 0.14953 at 10:18 ICT, which is the tool's own stop, so its setup had already failed. Its leg (8 trading days) is also below the 10-day guideline, and its support band 0.14958 to 0.14969 had just broken after the weaker PBoC fixing (6.7073, about 410 pips weaker than the 6.6663 estimate).
- **Card first:** the CNH view is Weakened today (`07122026_daily_forecast.md`) and is invalidated if CNH trades above 6.70 (CNH/USD 0.14925), so the stop goes just beyond that line (0.14920), not at 4 Dec's 0.14889. One ticket only.
- **Plan (CNH/USD):** zone 0.14936 to 0.14947 (overlap of the long-leg 38.2% at 0.14946 and the short-leg 50% and 61.8% at 0.14947 and 0.14936); buy CNH 200,000 at 0.14945 or lower (prefer 0.14939); stop 0.14920; target 1 0.14994, target 2 0.15015. Reward to risk 1.96 at 0.14945 and 2.89 at 0.14939, against 1.24 if bought at 0.14953 (fails 1.5). At the stop about USD −50 plus USD 20 fees; at target 1 about USD +98.
- **For the report:** an example of the zone tool overridden by the card (macro trigger sets the stop) and by a stale price; tests the zones as an execution and risk tool.

## 2026-12-07 17:30: KN-009 entry record (EUR test trade)

**Entry confirmed.** kn read the Transaction History amount column: **−54,271.00** for KN-009 (12/07/2026 05:21 New York = 17:21 ICT; Market - Buy EUR/USD 50,000 at 1.08542; commission −10). This confirms the USD value logged in `trading/trade-log/kn.csv` and `trading/platform/transaction_history.csv` as derived (50,000 × 1.08542 = 54,271.00): the value now stands as VERIFIED (kn, 7 Dec 17:30).

- **Plan:** pre-registered test (decisions log 7 Dec 17:20 and 17:21): post-payrolls drift against reversal. Sell below 1.0834 (signal fails; about −USD 101) or at 1.0872 (resistance; about +USD 89); otherwise valued at the 12:00 Tue lock. Size EUR 50,000 against EUR 10,000 pre-registered (author's choice at order).
- **Platform note:** a second note was added because the first (pasted at entry) did not state the size change or why EUR was chosen over GBP and AUD; the latest note stands.

## 2026-12-08 09:10: KN-004 morning review (Hold)
- **Price:** StockTrak JPY/USD 0.00624 at 09:04 ICT (five decimals only; USD/JPY about 160.26; screenshot `data/screenshots/kn_20261208_0904_StockTrak_JPYUSD.png`).
- **Progress (DERIVED):** 7,500,000 × 0.00624 = USD 46,800.00 against USD 46,635.68 paid: about +USD 164, +0.48R (stop rate 0.00617284 from the USD 46,296.30 order total); +0.37R to +0.59R across the quote's rounding.
- **Stop and target:** overnight daily close not supplied; at about 160.26 USD/JPY is about 1.1% below the 162 stop, so the stop is not in play. Target JPY/USD 0.0063 (USD 47,250.00) not reached; below 1R, so the stop stays where it is.
- **Card:** Holds. Japan Q3 GDP −0.8% annualised against −0.1% expected, but reports keep the BoJ hike to 1.5% on track and the yen held firm (daily forecast 08122026, section 2).
- **Verdict:** Hold, no add (price above the add zone 0.006205 to 0.006210). Valued at the 12:00 lock unless the stop or target is hit first.

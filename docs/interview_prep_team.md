# Interview prep: the team (kn, tt, nn, pn), ASM3 FX trading

Plain-language notes for the Week 7 interview, for every member (no notes allowed in the room, so read this, then practise saying it aloud). Each member must be able to explain their own contribution, the strategy and decisions, the macro and currency factors, the outcomes and the course concepts, and the report must say only what every member can defend. Every figure comes from the team's trade logs, the StockTrak screens or the daily files; the sources are named so a figure can be checked. Written 7 Dec 2026, about 11:00 ICT; final results added in section 10 after trading ended (12:00 Tue 8 Dec).

---

## 1. The task in one minute

- **Case 5 (Corporation 5, in Europe).** The Head of Finance received USD 5 million from a US subsidiary. At the lowest possible cost we had to:
  1. turn at least 5% (about USD 250,000) into **EUR**, the home currency, as a reserve;
  2. buy **CNY 1,000,000** to pay a Chinese supplier;
  3. buy **JPY 50,000,000** for lease payments in Japan.
- **Second task:** at least 15 transactions based on analysis of where currencies are going, with a note on every trade.
- **Platform rules:** StockTrak, one team account, every trade is a currency against USD, **buy and sell only (no shorting)**, deal size limits per ticket (for example JPY 5 to 15 million, EUR 10,000 to 50,000), assumed fee USD 10 a ticket. StockTrak's yuan is **CNH** (offshore yuan), which stands in for CNY.
- **Window:** official trading from the reset on Wed 2 Dec to 12:00 ICT Tue 8 Dec.

**Who did what (from the trade logs; each member checks and completes their own line):**

| Member | Trades placed | Other work |
|---|---|---|
| **kn** (team lead) | EUR reserve KN-001, KN-002, KN-006 to KN-008; CNH KN-003; speculative JPY KN-004; KN-005 (closed PN-001) | Team account; daily forecast and end-of-day reviews; trade logs and evidence in the repository (with Claude Code, named in the AI statement); CNH zone checks |
| **tt** | JPY requirement TT-001 to TT-004 (JPY 50,000,000) | USD/JPY zone report (2 Dec 18:28) |
| **nn** | CNH requirement NN-001 (CNH 500,000) | CNY card `nn-USDCNY-v1` |
| **pn** | Speculative EUR PN-001 (closed by KN-005) | EUR/USD zone report (3 Dec 07:25), run without a card |

Add any later trades (7 and 8 Dec), report sections and other tasks to your line before the interview; the peer review form must list the same parts.

---

## 2. Our strategy and the starting picture

### Our strategy in plain words

**Macro first, chart second.**
1. Each currency has a **view card**: a one-page forecast built from our ASM2 analysis (interest rates, central bank policy, inflation, trade). The card decides **which currency and which direction**. Example: the CNH card says the yuan should get stronger, so we may only *buy* CNH.
2. **Technical analysis only decides the price**: where to buy (a "zone"), where to admit we are wrong (stop) and where to take profit (target).
3. **Required purchases (PRIMARY)** are hedges of known payments, not bets. If our view says the currency will get stronger, buy early (waiting would be a bet against our own view). These are never sold.
4. **Speculative trades (SPEC)** only where card and zone agree, with a stop, a target and a trade note.

**Why this order?** Exchange rates over days are driven by news and interest rate expectations; charts alone have weak evidence. So the macro view sets the direction, and the chart is used as an execution and risk tool.

### The starting picture: why most cards said "the dollar is strong"

Start every answer about our views here: **going into the trading week the US dollar was strong and still rising**, and most of our cards follow from that.

**What the dollar index shows.** The **DXY** (US Dollar Index) measures the dollar against six major currencies (mostly the euro, then the yen, pound, Canadian dollar, Swedish krona and Swiss franc). The Fed's **broad dollar index** does the same against a wider basket of trading partners, including China. When either rises, the dollar is getting stronger against most currencies at once.
- 1 Dec: DXY about **104.7**, at its 52-week high (team outlook, 2 Dec).
- 3 Dec: DXY **above 105** for the first time since March 2025, after strong US services data.
- 4 Dec (before payrolls): DXY **105.28, a 21-month high**.
- 4 Dec close: DXY **104.86** after the payrolls miss, but still a **sixth weekly gain in a row**, the longest run since December 2024.
- These DXY figures are **REPORTED** (FXStreet, TMGM and other secondary sources quoted in the team outlook and the daily forecasts), not checked against a primary source. Say "about" in the interview; the report needs a primary source for any DXY level it quotes.

**Check against the Fed's broad dollar index (FRED series DTWEXBGS, downloaded by kn on 7 Dec; data to Fri 27 Nov, because FRED publishes it about a week late):** it **confirms the picture.**
- **27 Nov: 123.99.** Its highest close of the past year was **124.10 on 25 Nov**, the highest since **10 April 2025** (125.09): so the "highest in about 20 months" story holds on the broad index too.
- **Five weekly gains in a row** (Friday closes 30 Oct 121.67, 6 Nov 121.88, 13 Nov 122.65, 20 Nov 123.60, 27 Nov 123.99). The week to 4 Dec, the DXY's reported sixth gain, is not in the file yet.
- **+1.9% in November** (30 Oct to 27 Nov) and **+5.2% from the 8 Sep low** (117.91).
- One difference to know: the broad index includes the yuan and other emerging-market currencies, and the DXY does not (the euro is over half of the DXY). Both rose, so the dollar's strength was broad, not only against the euro.

**Why the dollar was strong (the events before the week):**
1. **The Fed was about to raise rates.** The Fed held at 3.75 to 4.00% on 28 October, but two members already voted for a hike. By late November markets priced a 0.25 point hike on 9 December at about 98 to 99% (CME FedWatch). Higher US rates make dollar deposits and bonds pay more, so money flows into dollars.
2. **US inflation was still high.** September CPI 3.7%; October core PCE (the Fed's preferred measure) 3.3%, a three-year high. High inflation is why the Fed was hiking.
3. **The US economy looked strong.** October payrolls were **+165,000 against 65,000 expected**, and unemployment fell to 4.1%. Strong data supports more hikes.
4. **US yields were high.** US 2-year about 4.80 to 4.85%, 10-year above 5% (1 Dec): about 169 basis points above Germany at 2 years, and about 3 points above Japan.
5. **Other central banks could not keep up.** The ECB and BoE hikes for 17 December were already priced; the RBA was expected to hold; the BoJ was at only 1.25%.

**What that meant for the cards (remember: we can only buy, not short):**
- **EUR, GBP, AUD: "Stay in USD".** The dollar's rate advantage was larger and still growing, so we expected these currencies to stay flat or weaken against the dollar. Since we could not short them, the way to express that view was to **keep our dollars**.
- **JPY: "Buy JPY, small", against the dollar trend, for a specific reason.** The yen was weak because of the rate gap (carry), but above 160 Japan had already intervened (with the US in July). The bet was that Tokyo would defend that level. Small size, because the dollar trend works against it.
- **CNH: "Buy CNH", against the dollar trend, for a local reason.** China manages its currency: the PBoC was letting the daily fixing drift stronger, and exporters convert dollars into yuan at year end. So the yuan could rise even while the dollar rose against others.

**The one big risk to the strong-dollar view** was the US jobs report on Fri 4 Dec. Analysts said only a very weak number could dent the dollar (ING: the dollar already "embeds a fairly rich set of positives"). It came in at −6,000; the dollar fell for one day but still finished the week higher. That is the event the report analyses (section 5).

Sources for this section: `docs/ASM3_pair_outlook_20261202.md` (the dollar side; evidence rows E12 to E33), the daily forecasts of 3 to 6 Dec in `trading/daily/`. The broad dollar index: FRED series DTWEXBGS, file `data/fetched/FRED_DTWEXBGS_to_20261127.csv` (downloaded by kn, 7 Dec), evidence-log row E34 (VERIFIED); figures computed from the file.

## 3. The views for each currency (and why)

| Pair | Our view | Main reason in one line |
|---|---|---|
| USD/CNH (yuan) | Buy CNH (yuan stronger) | Chinese exporters convert dollars at year end; the PBoC was letting its daily fixing drift lower (stronger yuan) |
| USD/JPY (yen) | Buy JPY, small | USD/JPY above 160 is where Japan has stepped in before (intervention); BoJ hike expected 18 Dec. Small because US rates are much higher (carry favours USD) |
| EUR/USD | Stay in USD | The Fed was expected to hike; the euro was at its lowest since April 2025 |
| GBP/USD | Stay in USD | Pound at a 19 to 20 month low; Bank of England hike already priced |
| AUD/USD | Stay in USD until the RBA | RBA expected to hold; China demand soft |

"Stay in USD" means: no buying that currency, because we cannot short it; the only way to express "dollar stronger" is to keep our dollars.

**How to explain any currency against the dollar.** A currency gets stronger against the dollar when money has a reason to move into it: a higher interest rate than the dollar (or one rising faster), a central bank that wants it stronger, or companies that must buy it. It gets weaker when the dollar offers more on all three. A key point: **what is already expected is already in the price.** A hike everyone expects does not move the currency; only a *surprise* does (expectations and surprise). So for each pair, compare the two sides and ask what could surprise.

### USD/CNH: yuan expected to get **stronger** against the dollar (medium confidence)
- **Year-end conversion:** Chinese exporters earn dollars all year and convert many of them into yuan in December and January (bonuses, wages, year-end accounts). That is real buying of yuan, so the yuan usually rises at this time of year. It was heading for a fifth monthly gain.
- **The PBoC lets it rise, slowly:** the yuan is a **managed float**: each morning at 08:15 ICT the PBoC sets a "fixing" and the yuan trades in a band around it. The fixing was moving lower (stronger yuan): 6.7069 on 1 Dec, the strongest since July 2022. But it was set about 480 to 500 pips *weaker* than models expected: Beijing allows the rise but **brakes** it, it does not reverse it.
- **Other signals:** the FX deposit reserve ratio went from 4% to 6% on 15 Nov (a tool to slow a rising yuan, so it confirms the trend); bank forecasts and the forward both point to about 6.60 to 6.62 in three months.
- **Why interest rates do not decide this one:** Chinese rates are far below US rates, so interest parity would say a weaker yuan. In a managed float the central bank sets the path, and the rate gap shows up only as a small carry cost (about 0.05% for a week).
- **Wrong if:** the fixing goes back above 6.7100 for two sessions, it is set more than about 550 pips weaker than expected, CNH trades above 6.70, or payrolls beat strongly with DXY above 105.
- **During the week:** on 7 Dec the fixing came in weaker (6.7073 against 6.7050 on Friday, about 410 pips weaker than expected), so the view was **Weakened**: still buy, but one small ticket only, no adds.

**Box: CNH (what we trade) and CNY (what the PBoC manages)**
- **Two markets, one currency.** **CNY** is the onshore yuan (mainland China): managed. Each morning at 08:15 ICT the PBoC publishes the central parity rate (the "fixing"), and onshore CNY may trade only within ±2% of it that day. **CNH** is the offshore yuan (mostly Hong Kong): no band, traded freely by banks, funds and firms outside the mainland. StockTrak quotes CNH.
- **Why CNH cannot drift far from CNY.** (1) **Arbitrage:** firms that settle trade in yuan can convert onshore or offshore; if CNH moves well away from CNY, they use the better rate and pull the two back together. (2) **The PBoC also acts offshore:** it can drain yuan liquidity in Hong Kong (making it expensive to borrow CNH and bet against the yuan), issue central bank bills there, and state banks follow its signal. So CNH floats, but within reach of Beijing. The gap is usually small; we found no dated CNH-CNY spread for this week, so do not quote a number.
- **Why we watch the fixing when we trade CNH.** It anchors onshore CNY, and CNH follows CNY. More useful is the **gap between the fixing and what models expected:** set stronger than expected means Beijing is pushing the yuan up; set weaker means it is braking. We saw braking all week: about 480 to 500 pips on 30 Nov and 1 Dec, about 410 pips on 7 Dec (6.7073 against an estimate of 6.6663). Our card says "Beijing lets the yuan rise slowly", and the fixing is the daily evidence for or against that, which is why its "wrong if" triggers are fixing-based (above 6.7100 for two sessions; a gap above 550 pips).
- **"Lower fixing = stronger yuan" and "the PBoC is braking" on the same day.** Both can be true, because they compare the fixing with two different things. The fixing is quoted USD/CNY (yuan per dollar), so a lower number means a stronger yuan.
  - **Against yesterday's fixing (the direction):** 8 Dec 6.7062 against 7 Dec 6.7073: 11 pips lower, so the official rate was set slightly stronger.
  - **Against the estimate (the signal):** the estimate is where the usual formula puts the fixing, mainly from the previous market close and overnight dollar moves. 8 Dec: estimate 6.6635 (one secondary source, unverified), fixing 6.7062, so the fixing was about 427 pips *higher*, that is, a weaker yuan than the market implied. That gap is the brake.
  - **Together:** the PBoC lets the yuan rise a little each day, but much more slowly than the market pushes it, like a car going downhill with the brake on.
  - **How we read it:** the gap is the signal. A large or widening gap means CNH upside stays slow (our status Weakened); a gap shrinking towards zero means the brake is coming off (upgrade the card); a fixing set *below* the estimate would mean Beijing is pushing the yuan up (not seen this week). The day-on-day change matters only for the trigger "fixing above 6.7100 for two sessions", which would mean the official rate itself turning weaker.

  | 8 Dec 2026 | USD/CNY or USD/CNH | What it shows |
  |---|---|---|
  | Market-implied estimate | 6.6635 | Where the market pushes |
  | Offshore CNH (StockTrak, 09:04 ICT) | 6.6729 | Where it actually trades offshore |
  | Today's fixing | 6.7062 | Where the PBoC sets it |
  | Monday's fixing | 6.7073 | Yesterday's official rate |

  CNH traded about 330 pips stronger than the fixing, close to the estimate. The ±2% onshore band (about 6.572 to 6.840) was not binding: the brake works through the signal and offshore liquidity, not the band.
  - **One line:** "A lower fixing than yesterday means a slightly stronger yuan, but a fixing far weaker than the estimate means the PBoC is slowing the rise. We read the gap, not the daily change."
- **One line for the interview:** "We traded CNH because that is what the platform quotes, but CNH is tied to onshore CNY by arbitrage and PBoC liquidity, and CNY is set around the PBoC's daily fixing. So the fixing, and how far it is set from expectations, tells us whether Beijing is pushing or braking the yuan."
- **Source note:** the ±2% band, the arbitrage channels and the offshore liquidity tools are general background, not yet in `sources/`. Fine to say in the interview; the report needs a citable source (for example a PBoC or BIS paper) via `docs/fetch_list.md`.

### USD/JPY: yen expected to get **stronger** against the dollar, but only a small bet (low to medium confidence)
- **Why the yen was weak:** **carry.** US rates about 4.3% against about 1.2 to 1.4% in yen. Investors borrow cheap yen and hold dollars, which pushes USD/JPY up. That had taken it back to about 161.
- **Why we still expected it to get stronger:** 160 is the level where Japan **intervened** (sold dollars, bought yen), jointly with the US Treasury on 31 July, the first US participation since 1998. When Tokyo acts, the move is big and fast (160.72 to about 155 in April 2026). So the payoff is **asymmetric**: above 160 the yen probably cannot get much weaker, but it can get a lot stronger. A **BoJ hike to 1.50% on 18 Dec** was also expected by 61 of 71 economists, which would narrow the rate gap.
- **Why small:** if nothing happens, carry slowly works against us. Intervention is a policy choice, not a rule.
- **Wrong if:** USD/JPY stays above 162 for two days with no action and no sharper warnings, or BoJ sources point to January.
- **During the week:** the US-Japan call on 3 Dec gave words, not action; USD/JPY eased to about 160.4 after the payrolls miss. The view **strengthened** after payrolls (a weaker dollar helps the yen).

### EUR/USD: euro expected to stay flat or get **weaker** against the dollar: Stay in USD (medium, then low to medium confidence)
- **Rate gap favours the dollar:** the US 2-year yield was about 169 basis points above Germany's. Money earns more in dollars.
- **The ECB hike is old news:** a hike to 2.75% on 17 Dec was about 98% priced (all 71 economists in the Reuters poll), so it cannot lift the euro unless the ECB signals more. Euro-area inflation fell to 3.7% (core 2.4%) and Bloomberg Economics saw December as the last hike: the next surprise was more likely to be dovish.
- **The Fed side was still rising:** a Fed hike on 9 Dec was 98 to 99% priced, and strong US data kept more hikes possible.
- **Wrong if:** payrolls below about 50K *and* unemployment at 4.3% or more, EUR/USD closes above 1.100, or the ECB points to another hike in early 2027.
- **During the week:** payrolls came in at −6K (the first half of the trigger) but unemployment fell to 4.0% (not 4.3%), so the view was **Weakened, not Invalidated**: still Stay in USD. kn's condition for changing it: a second day of dollar weakness (EUR/USD above 1.0834 at about 16:00 on 7 Dec).

### GBP/USD: pound expected to stay flat or get **weaker**: Stay in USD (medium confidence)
- **The hike is priced, but may not come:** markets priced about 85% for a BoE hike to 4.25% on 17 Dec, but most economists in the Reuters poll expected a **hold**, and Deputy Governor Breeden called a hike "possible rather than inevitable". So the surprise risk ran **against** sterling: if the BoE holds, the pound falls.
- **The UK economy is cooling:** pay growth and job vacancies were softening, which makes a hike less likely.
- **Carry is about neutral**, so there is no rate reason to hold pounds instead of dollars. The pound was at a 19 to 20 month low.
- **Wrong if:** GBP/USD closes above 1.316, or MPC members line up behind a December hike while US payrolls disappoint.
- **During the week:** payrolls met the US half of the trigger, but the pound barely moved (1.29993, near its low), so **Weakened**, still Stay in USD.

### AUD/USD: Australian dollar expected to stay flat or get **weaker**: Stay in USD until the RBA (medium confidence)
- **No help from the RBA:** a hold at 4.85% on Tue 8 Dec (10:30 ICT) was about 97 to 100% priced, and all eight banks tracked expected a hold. No surprise, no move.
- **Weak data at home:** Q3 GDP missed (0.3% q/q, 1.9% y/y against 0.5% and 2.1% expected).
- **Weak demand from China:** Australia sells iron ore and coal to China, so the AUD follows China's economy. China's manufacturing PMI was 49.4 (below 50 means shrinking).
- **Carry favours AUD only slightly**, not enough to beat the dollar's momentum.
- **Wrong if:** the RBA hikes or brings back a tightening bias, or a strong China trade figure plus a payrolls miss lifts AUD above 0.668. This is the only "Stay in USD" pair we planned to buy inside the window, on a hawkish RBA surprise, closed by 11:45 Tue.
- **During the week:** **Weakened** after payrolls (a weaker dollar helps AUD), but still below the 0.668 trigger.

Sources for this section: `docs/ASM3_pair_outlook_20261202.md` (pair notes and "the dollar side"), `trading/daily/05122026/05122026_daily_forecast.md` and `trading/daily/07122026/07122026_daily_forecast.md`.

---

## 4. Our trades and the reasoning behind each

### Our trades, one line each

**Required purchases (all done by 4 Dec):**

| Requirement | Tickets | Total USD | Notes |
|---|---|---|---|
| CNY 1,000,000 | NN-001 (2 Dec 16:45, CNH/USD 0.15008) and KN-003 (2 Dec 19:25, 0.15009), CNH 500,000 each | 150,082.00 | Bought early because the card expected the yuan to strengthen |
| JPY 50,000,000 | TT-001 to TT-004 (2 Dec 18:46 to 18:49; 15m + 15m + 15m + 5m) at USD/JPY about 161.3 to 161.4 | 309,849.75 | Bought early: yen expected to strengthen; intervention risk high |
| EUR reserve (at least USD 250,000) | KN-001, KN-002 (2 Dec, 1.08542 and 1.08527), then KN-006, KN-007, KN-008 (4 Dec 20:49 to 20:51, about 1.0841), EUR 50,000 each | 271,151.00 | Spread out because the card expected the euro to *weaken*; last three bought after the payrolls report |

**Speculative and other trades:**

| Trade | What happened | Result |
|---|---|---|
| **KN-004**: buy JPY 7,500,000 (3 Dec 09:24, JPY/USD 0.0062181, USD 46,635.68) | Bet that Japan would defend the yen above 160 (US-Japan finance ministers' call that night). Half size because carry works against us. Stop at USD/JPY 162 (order total USD 46,296.30), target 0.0063 (USD 47,250) | Still open; about +0.1R (small profit) at the Monday reopen; held over the weekend by a written rule |
| **PN-001**: buy EUR 50,000 (3 Dec 07:42, 1.08376) | Bought **on intuition, without a card**: the zone report was run with no card behind it (the app's view set to "EUR stronger", which no card said), and the team's EUR card said Stay in USD | Closed by kn as **KN-005** (sell 1.08138, 3 Dec 20:54): loss USD 119, USD 139 with fees |
| **KN-009 / KN-010**: buy EUR 50,000 (7 Dec 17:21, 1.08542), sold 19:28 at 1.08712 | Pre-registered test of the dollar weakening on a second day after payrolls (16:00 check met); outside the zone rules; target at resistance 1.0872 | **+USD 85.00** before fees, +65.00 after both (+0.84R) |

**Count:** 14 transactions by 5 Dec. **Update 7 Dec:** 16 transactions (KN-009 and KN-010 added). The team decided all trades count towards the 15 (PRIMARY and SPEC are only our labels); counted only as SPEC, it is 3. The report states both.

**Portfolio:** USD 5,000,405.15 at Friday's close (+0.01%).

### The reasoning behind each trade

For each trade: **what**, **why** (the macro reason from the card), **why then** (timing), **how much and why that size**, **the risk plan**, **what happened** and **the concept it shows**. The member who placed it should be able to say all of this without notes. Results use Friday's close (4 Dec) unless stated; on-paper figures are derived from the StockTrak positions screen.

#### EUR reserve, first two tickets: KN-001 and KN-002 (kn, Wed 2 Dec 10:17 and 10:18, EUR 50,000 each at 1.08542 and 1.08527)
- **Why:** Case 5 requires a reserve of at least USD 250,000 in EUR, the company's home currency. It is a required purchase (a hedge of a known need), so it happens whatever our view.
- **Why then, and why only part:** the EUR card said the euro would **weaken** against the dollar (Fed hike priced, euro at its lowest since April 2025). When you expect a currency to get cheaper, you **spread** the purchase: the plan was five tickets to Monday 7 Dec, mostly after payrolls. The euro was already stretched downwards (RSI 27.9, below 30) and in a downtrend (EMA 20 below EMA 50).
- **Departure:** kn bought **two** tickets before payrolls against a plan of **one**.
- **What happened:** the euro kept falling: the later tickets (KN-006 to KN-008) were bought at about 1.0841, so these two cost about **USD 119 more** than if they had been bought at the later average (EUR 100,000 × about 0.0012). The view was right; buying early went against it.
- **Note:** a buy-EUR zone was cited for them at first, but that zone report had no card behind it and was withdrawn the same day (kn's trade reviews, 2 Dec 19:55): required purchases do not need a zone.
- **Concept:** hedging a known payment; timing a purchase when the forecast says the currency will weaken.

#### CNY supplier payment: NN-001 (nn, 2 Dec 16:45, CNH 500,000 at 0.15008) and KN-003 (kn, 2 Dec 19:25, CNH 500,000 at 0.15009)
- **Why:** Case 5 requires CNY 1,000,000 for a Chinese supplier. StockTrak's yuan is CNH (offshore), so we bought CNH.
- **Why early:** both members' CNY cards said the yuan would **strengthen** (PBoC letting the fixing drift lower, exporters converting dollars at year end, reserve ratio raised to 6% to slow, not reverse, gains). If the yuan is expected to rise, waiting makes the payment **dearer**, so buying early fixes the USD cost. Waiting would have been a bet against our own card.
- **Size:** the fewest tickets the limits allow: 2 × CNH 500,000 (the maximum per ticket), so only USD 20 in fees. The two fills were one pip apart. Total USD 150,082.
- **Check before KN-003:** kn rechecked the card at 19:17 to 19:35 (no trigger hit) and compared prices on one source only (StockTrak quotes CNH about 0.25 to 0.3% stronger than TradingView's indicative feed).
- **What happened:** the yuan drifted slightly weaker by Friday (CNH/USD 0.149941): about **−USD 141** on paper. The view was early, not wrong: the PBoC braked the yuan on 7 Dec (weaker fixing).
- **Concept:** hedging with a forecast (buy early when you expect appreciation); managed float (the PBoC fixing).

#### JPY lease payments: TT-001 to TT-004 (tt, 2 Dec 18:46 to 18:49, JPY 15m + 15m + 15m + 5m at USD/JPY about 161.3 to 161.4)
- **Why:** Case 5 requires JPY 50,000,000 for lease payments in Japan.
- **Why early:** the team outlook said the yen would **strengthen** from here: USD/JPY above 160 is where Japan intervened before (jointly with the US in July 2026), so the downside for the yen looked capped and a sharp yen rally was possible. Buying early fixes the cost before any intervention.
- **Size:** the fewest tickets: three of JPY 15,000,000 (the maximum) and one of 5,000,000 (the minimum) to make exactly 50,000,000. Total USD 309,849.75.
- **Timing check:** placed before the US ADP release at 20:15 (no entry within 30 minutes of a release). The zone report was not needed for a required purchase.
- **What happened:** the yen was a little stronger by Friday (JPY/USD 0.0062218 against an average cost of 0.0061970): about **+USD 1,240** on paper (derived).
- **Concept:** hedging; central bank intervention; the asymmetric payoff (limited downside above 160, large upside if Tokyo acts).

#### Speculative yen: KN-004 (kn, Thu 3 Dec 09:24, buy JPY 7,500,000 at JPY/USD 0.0062181, USD 46,635.68)
- **Why:** the same yen view as above, as a speculative bet: Japan's finance minister and the US Treasury Secretary were due to talk about the yen that night (21:00), and the market had not priced an intervention.
- **Why outside the zone rule:** the chart tool's buy zone had already failed (price past its stop, an old leg, trend against the card). A pullback zone cannot time an intervention, so kn chose an **event entry** and recorded the exception in the decisions log (3 Dec).
- **Size:** **half size** (JPY 7,500,000; the per-ticket range is 5 to 15 million), because carry (US rates about 3 points above Japan's) works against holding yen.
- **Risk plan:** stop on a **daily close at USD/JPY 162** (the card's "wrong if" level; order total USD 46,296.30, about USD 339 at risk); move the stop to entry at +1R (USD 46,972.50); target JPY/USD 0.0063 (USD 47,250, about USD 614): reward to risk 1.8.
- **What happened:** the call was words only, no intervention. USD/JPY eased from about 161.5 to 160.4, then payrolls barely moved it. The trade sat between +0.08R and +0.38R; held through the call and over the weekend under a written rule (hold if the order total stays above about USD 46,466).
- **Concept:** expectations and surprise (an unpriced event); carry against intervention risk; R multiples and stops on a daily close.

#### PN-001 and its exit KN-005 (pn bought, kn sold)
- **PN-001 (pn, 3 Dec 07:42, buy EUR 50,000 at 1.08376):** bought **on intuition, without a card** (confirmed by pn). The zone report behind it was run with the app set to "EUR stronger", which no card said; the team's EUR card said Stay in USD.
- **KN-005 (kn, 3 Dec 20:54, sell EUR 50,000 at 1.08138):** the card rule says a speculative position against the card is closed. kn considered and rejected three alternatives: hold to the stop (keeps a trade the strategy does not support), re-tag it as part of the reserve (would rewrite the record) and sell a reserve ticket instead (never sell a required purchase). Sold one ticket at market.
- **Result:** loss USD 119, **USD 139 with both fees**.
- **Concept:** discipline and the card rule; a chart zone sets the price, never the direction.

#### EUR reserve, last three tickets: KN-006 to KN-008 (kn, Fri 4 Dec 20:49 to 20:51, EUR 50,000 each at about 1.0841)
- **Why:** to complete the reserve (USD 141,465.50 still needed) after payrolls, as planned.
- **Why then:** payrolls came in at −6,000 against +90,000 and the euro jumped to 1.0843; kn judged the dollar was falling and bought all three before the euro got dearer, 15 minutes after the release (after spreads settled).
- **Departure:** the plan said 2 that night and the last on Monday for an in-line or mixed result (and EUR 35,000, not 50,000, for the last ticket). See lesson 3 in section 8.
- **What happened:** the euro gave back the spike: about **−USD 204** at Friday's close and −USD 301.50 at Monday's open on these three tickets. Reserve completed at USD 271,151 (USD 21,151 above the minimum).
- **Concept:** expectations and surprise (first moves overshoot); following a written plan under time pressure.

#### EUR test trade: KN-009 and KN-010 (kn, Mon 7 Dec, buy 17:21 at 1.08542, sell 19:28 at 1.08712, EUR 50,000)
- **Why:** kn's rule after payrolls: change the EUR view only if the dollar keeps falling on a **second day**, checked at 16:00 ICT against Friday's close (1.0834). At 16:04 StockTrak showed **1.08575**, so the card changed to "EUR stronger, short-term" (v2, 16:05).
- **Why outside the zone rules:** the chart had no buy zone (the bounce was too small to measure a pullback from; reward to risk below 1.5). So it was run as a **pre-registered test**, written in the decisions log before the order (17:20): does the dollar keep weakening after a surprise (**drift**) or give the move back (**reversal**)?
- **Why EUR, not GBP or AUD:** EUR passed its condition clearly (+0.22%); GBP only by noise (1.29960 against 1.2988, +0.06%, fading; the UK half of its trigger unmet); AUD not at all (0.66009 against 0.668; waits for the RBA). EUR is also Corporation 5's home currency and the payrolls effect on EUR/USD is the report's event.
- **Size:** EUR 50,000 against EUR 10,000 pre-registered (kn's choice at the order; recorded at 17:21).
- **Risk plan:** stop if EUR/USD falls below 1.0834 (the second-day signal fails; about −USD 101); target 1.0872, the bottom of the resistance band (explained below); otherwise valued at the 12:00 Tue lock.
- **What happened:** the euro rose into the band; KN-010 sold at 1.08712: **+USD 85.00 before fees, +USD 65.00 after both, +0.84R.** Drift supported on day 2: **one observation, not proof.**
- **Concept:** expectations and surprise (post-announcement drift against overshoot); a pre-registered test; support and resistance as a target.

**How the 1.0872 target was found: support and resistance, step by step**

**1. What the app looks for.** It scans the last 100 daily candles for **turning points**: a day whose low is the lowest of the 3 days before and the 3 days after (a dip that turned up), or whose high is the highest of that 7-day window (a peak that turned down).

**2. Where the 1.0872 target came from.** One turning point was a **dip to about 1.0880 around 22 Nov 2026**: a long red candle whose lower wick reached the band, followed by green, higher candles (about 1.090 to 1.097 to 27 Nov). The price bounced off that low. Then from 30 Nov to 3 Dec it **broke below** and fell to about 1.080. (Date read from the app chart `data/screenshots/kn_20261207_2013_EURUSD_appchart.webp`; the exact day is in the app's data file, not in the zone report.)

**3. The band.** Markets do not turn at one exact number, so the app puts a margin of one-eighth of a normal day's move (ATR 0.00639, so about 0.0008) on each side: 1.0880 ± 0.0008 = **1.0872 to 1.0888**. "(1)" in the zone report means one turning point: a weak level.

**4. Why an old low is called "resistance".** The app labels any turning point **above today's price** as resistance. A level that held the price up in November (a **floor**) becomes a **ceiling** once the price breaks below it: buyers at about 1.088 in November are happy to sell at break-even when the price returns, and that selling stalls the rise. **Old floor becomes new ceiling.**

**5. Why the target was its bottom edge, not 23.6% or 38.2%.** Going up from our entry, the price meets the levels in this order:
```
1.0985   Fibonacci 38.2%   (2.0 ATR away; +USD 654 on EUR 50,000)
1.0915   Fibonacci 23.6%   (1.0 ATR away; +USD 306)
1.0888 ┐
1.0880 │  resistance band (the 22 Nov dip ± 1/8 ATR)
1.0872 ┘ ← target: sell as the price enters the band (+USD 89)
1.0854   entry (KN-009)
```
To reach 23.6% the euro had to break through the band first, against a downtrend, with about 18 hours left. The previous falling leg (1.17133 to 1.11203) also shows weak bounces: its bounce only just reached 23.6% (1.12602) and turned down. So the honest target was **just before the first wall**.

**6. What happened.** The euro rose into the band (quote 1.08744) and KN-010 sold at **1.08712** (19:28 ICT): **+USD 85.00 before fees, +USD 65.00 after both, +0.84R.**

**7. Its limit.** One turning point is weak evidence; two or more touches are stronger, and a band that sits on a Fibonacci line (**confluence**) is the strongest. Here they did not coincide, so we used the nearer one.

**One line for the interview:** "The app found an old turning point at about 1.0880, a November low the euro had broken below, and drew a small band around it, 1.0872 to 1.0888. An old floor often becomes a new ceiling, and it was the first obstacle above our entry, so we set the target at its bottom edge, before the Fibonacci lines higher up."

#### Decisions not to trade (also part of the strategy)
- **CNH speculative, 4 Dec and 7 Dec: Wait for zone.** On 7 Dec the app said "Enter", but its price was stale and the live price was already at its stop; buying at 0.14953 gave only 1.24 to 1 (below the 1.5 minimum). The card's own stop (daily close below CNH/USD 0.14941) was kept, not widened, because the card was Weakened.
- **EUR, GBP, AUD: no buys.** The cards said Stay in USD, and we cannot short. After payrolls, kn set a written condition for changing the EUR view (a second day of dollar weakness) instead of reacting to one day.

## 5. The events, explained simply

### The big one: US payrolls (Fri 4 Dec, 20:30 ICT)
- **What it is:** the monthly US jobs report (Bureau of Labor Statistics). It moves the dollar because it changes what the Fed is expected to do.
- **Expected:** about +90,000 jobs, unemployment 4.1%.
- **Actual:** **−6,000 jobs** (jobs fell), unemployment **4.0%**, and the two previous months revised down by 78,000.
- **Surprise:** a big miss on jobs, but unemployment actually fell: a **mixed** signal.
- **Market reaction:** the dollar fell; EUR/USD rose from about 1.0800 to 1.0843 (StockTrak). But USD/JPY barely moved (about 160.4 to 160.6), because the market still expected a Fed hike the next week.
- **What we did:** bought the last three EUR reserve tickets 15 minutes after the release (we wait for spreads to settle), because a weaker dollar makes the euro dearer each hour.
- **Lessons:** our plan had rows for "strong / in line / weak" but no row for a mixed result; and kn bought all three tickets on the spike instead of leaving one for Monday: they were down USD 204 on paper by Friday's close (euro back to 1.0828) and USD 301.50 at Monday's open (lesson 3, section 8).

### The PBoC fixing (every day about 08:15 ICT)
- China sets a **daily reference rate** for the yuan; the onshore yuan may move only 2% either side of it (a **managed float**).
- We compare the fixing with what models expected. If it is set **weaker** than expected, Beijing is slowing the yuan's rise.
- Through 2 to 4 Dec the fixing got stronger (6.7079, 6.7052, 6.7050: strongest since July 2022), which supported our buy-CNH card.
- **Mon 7 Dec: 6.7073**, weaker than Friday and about 410 pips weaker than the estimate (6.6663): Beijing braking. So we marked the CNH card **Weakened**: one small ticket only, no adds.

### US-Japan finance ministers' call (Thu 3 Dec, 21:00 ICT)
- Japan's Finance Minister Katayama and US Treasury Secretary Bessent discussed the yen. It was talk only: no intervention, no joint statement. USD/JPY eased from about 161.5 to about 160.4 on the news. KN-004 was held through it.

### Other data
- **US ISM services (3 Dec):** 55.8 against 54.5 expected: stronger US economy, dollar up (DXY above 105, a 21-month high).
- **Still to come in the window:** China trade and the RBA (Tue 8 Dec 10:00 and 10:30). After the window: the Fed decision (Thu 10 Dec 02:00 ICT, a 0.25 point hike expected) and US inflation (10 Dec).

---

## 6. Technical analysis, explained simply

| Tool | What it is | How we used it |
|---|---|---|
| **Support and resistance** | Price levels where the price turned before | Confirms a zone; also blocks a target if it sits in the way |
| **Fibonacci retracement** | After a move (a "leg"), prices often pull back 38.2%, 50% or 61.8% of it before carrying on | The 38.2 to 61.8% band is our **buy zone** in the card's direction. Drawn on TradingView from swing low to swing high (wick to wick, confirmed swings only) |
| **EMA 20 and EMA 50** | Moving averages that weight recent prices more | Trend filter: if the 20 is below the 50 the trend is down. If the trend disagrees with the card: half size or wait |
| **ATR** (Average True Range) | A normal day's move | Stops closer than about half an ATR are inside normal noise |
| **RSI** | How stretched a move is (0 to 100) | No buying above 70 or selling below 30 |
| **Reward to risk** | Possible gain divided by possible loss to the stop | At least 1.5 to 1, or no trade |
| **R multiple** | Profit measured in units of the risk taken (1R = distance from entry to stop) | At +1R move the stop to entry (the trade can no longer lose); take profit at target |

### Fibonacci retracement, step by step (worked on our CNH chart, 7 Dec)

**1. The leg.** On TradingView the yuan rose from a **low of 0.14835 (28 Sep)** to a **high of 0.15016 (2 Nov)**: a rise of 0.00181 (about 1.2%). That rise is the "leg".

**2. The idea.** After a strong move, prices rarely go straight on: some traders take profit, so the price **pulls back** part of the way and then often **bounces** and continues. Fibonacci measures how far it has pulled back, as a share of the leg (each level = high − share × leg; for 50%: 0.15016 − 0.5 × 0.00181 = 0.14925).

| Level | Price on the CNH chart | Meaning |
|---|---|---|
| 0% | 0.15016 | the high |
| 23.6% | 0.14973 | shallow pullback; the trend is still strong |
| **38.2%** | **0.14947** | **start of the buy zone** |
| **50%** | **0.14925** | middle of the zone |
| **61.8%** | **0.14904** | **last line of the zone** |
| 78.6% | 0.14874 | deep; the trend is in doubt |
| 100% | 0.14835 | the rise is fully undone: the view was wrong |

**3. Why 38.2 to 61.8% is the buy zone.** If the card says the currency should rise, this band is the cheapest place to buy while the uptrend is still alive. Shallower, and we pay near the high; deeper, and the trend may be breaking. It is not magic: many traders watch the same lines, so orders bunch there, which is why the price often pauses at them. It works better when another tool agrees (support, an EMA): **confluence**.

**4. It worked once on this chart.** About 1 Dec the long red candle fell to about **0.1490, right on the 61.8% line (0.14904)**, and bounced back to about 0.1500.

**5. Three rules that go with it.**
- **Only in the card's direction.** After a strong **rise** in a currency the card expects to keep rising, the pullback zone is a **buy zone**. After a strong **drop**, the same levels are where a bounce back up tends to stall: **resistance**, so they are **targets or exits**, not a buy zone. Example: on the JPY/USD chart (7 Dec) the leg ran down from 0.006404 (23 Oct) to 0.006195 (2 Dec), so its 23.6%, 38.2% and 50% lines (0.006244, 0.006275, 0.006299) were targets for KN-004, not places to buy more. Since we can only buy, we use the zone only after a rise in the currency the card likes.
- **"Might", not "will".** The zone is where a bounce is more likely, not certain; sometimes the price slices straight through. So every buy has a **stop beyond 61.8%** (0.5 ATR further, on a daily close): if it closes there, the rise has turned into a fall and we exit with a small, planned loss.
- **Wait for the price to come to the zone.** Buy when the price is *in* the zone (ideally as it starts to turn up), not while it is still above it hoping it gets there. At 16:00 on 7 Dec CNH was 0.14960 on TradingView, between 23.6% and 38.2%: still "wait".

**6. Targets.** First the old high (0.15016), then the **extensions above the high**: 127.2% ≈ 0.15065 and 161.8% ≈ 0.15128 (high + share × leg above the start). Trap: TradingView's retracement tool drew a "1.618" line at 0.14723, *below* the start of the leg. That is a downside projection, not our target.

**7. Its limit.** Fibonacci cannot tell you which way the currency will go; it only shows where a pullback tends to pause. That is why the card sets the direction and the chart only sets the price.

**One line for the interview:** "After a strong move in the direction our card expects, prices often pull back before continuing. Fibonacci 38.2 to 61.8% marks where that pullback usually pauses, so we buy there, with a stop just beyond 61.8% in case the trend has actually turned."

**Support and resistance, worked example:** how the EUR target (1.0872) was found is explained with KN-009 and KN-010 in section 4.

**Confluence:** a zone only counts when at least two tools agree (for example a Fibonacci level and an old support level).

**Never chase:** if the price is already past the zone, buying there makes the reward to risk too small. Example (7 Dec, CNH): buying at 0.14953 gave 1.24 to 1 (fails); waiting for 0.14945 gave about 2 to 1.

**Example: today's CNH check (7 Dec 10:16).** The app said "Enter", but its price was stale; TradingView showed the price already at the app's stop. Two Fibonacci drawings overlapped at CNH/USD 0.14936 to 0.14947. Our card's own stop (a daily close below 0.14941) sits inside that, so we kept the stop (a Weakened card means tighter risk, never looser) and narrowed the buy area to 0.14941 to 0.14947, one ticket of CNH 100,000.

**Quote direction trap:** StockTrak shows JPY/USD and CNH/USD (dollars per yen or yuan). A **higher** number there means the yen or yuan is **stronger**; on USD/JPY or USD/CNH a stronger yen or yuan is a **lower** number. Convert with 1 / price (0.14925 CNH/USD = 6.70 USD/CNH).

---

## 7. Course concepts linked to our trades

- **Interest rate differentials and carry:** US rates (about 4%) far above Japan's (about 1%) make holding dollars pay; that is why the yen was weak and why KN-004 was half size.
- **Interest rate parity / forward discount:** the yuan trades at a forward discount to the dollar because Chinese rates are lower.
- **Expectations and surprise:** prices move on the *difference* from what was expected. A Fed hike is almost fully priced, so it barely moves the dollar; payrolls at −6,000 against +90,000 did.
- **Hedging against speculation:** the required purchases fix the cost of known payments (hedging); KN-004 is a bet on a view (speculation). We never sold a hedge to act on a view.
- **Managed float and central bank intervention:** China's daily fixing (the PBoC leans against moves it dislikes); Japan's Finance Ministry intervening when the yen falls too fast.
- **PPP (purchasing power parity):** a long-run anchor only; over a one-week window it does not explain moves, which is a critique point.

---

## 8. Lessons learned (have each one ready with its evidence)

1. **No card, no trade.** PN-001 was bought on intuition: the zone report had no card behind it, and the team's EUR card (Stay in USD) said not to buy the euro at all. The chart zone looked valid, but a zone only sets the price, never the direction. It cost USD 139 (−119 plus USD 20 fees) when kn closed it under the card rule (KN-005). Fix: every trade starts from a named card (own card or the team outlook), and the app's view setting must match it before the zone is read. (Source for "intuition": kn, 7 Dec; confirmed by pn, via kn, 7 Dec.)
2. **Plans need a rule for mixed signals.** Payrolls had a weak headline but lower unemployment; it fitted no row of our plan, and we decided from the price instead.
3. **kn's lesson: buying all three EUR tickets in the shock instead of spreading them.** The written plan (05122026 forecast, prepared at 13:30 on 4 Dec) said: if payrolls were in line or mixed, buy **2 tickets that night and the last on Monday**; only a clearly weak result (jobs below 50,000 **and** unemployment at 4.3% or more) meant all 3 at once. The result was mixed (jobs −6,000, but unemployment fell to 4.0%), so it fitted neither row. kn chose the weak row from the price (EUR/USD jumped to 1.0843) and bought **all three tickets at 20:49 to 20:51**, 15 minutes after the release, at an average of 1.08411. The third ticket was also EUR 50,000 instead of the planned 35,000 (USD 21,151 more converted than the USD 250,000 minimum).
   - **What it cost:** the euro gave back the spike. Against the three fills (USD 162,616.50), the same EUR 150,000 was worth USD 162,412.50 at Friday's close (1.08275), **−USD 204**, and USD 162,315 at Monday's open (1.08210), **−USD 301.50**. Buying the last ticket on Monday as planned would have saved about USD 68 (EUR 35,000) to USD 97 (EUR 50,000) at Monday's open price.
   - **Why it happened:** the plan had no row for a mixed signal, so the decision was made in the moment, from a price spike, under time pressure before the weekend close.
   - **What it teaches (course concepts):** expectations and surprise: the first move after a release often overshoots and partly reverses. When the card expects a currency to **weaken** (the EUR card said Stay in USD), spreading a required purchase over time is the cheaper strategy on average, and the plan should be followed unless a written trigger is clearly hit. Hedging a known payment means fixing a cost calmly, not reacting to one data point.
   - **What kn would do differently:** add a mixed-result row to every event plan (default: follow the in-line row); keep the planned ticket sizes; wait at least an hour after a major release before a required purchase unless the card is invalidated.
   - Evidence: trade log `trading/trade-log/kn.csv` (KN-006 to KN-008), Transaction History screenshot `data/screenshots/kn_20261204_2051_StockTrak_transactionhistory.webp`, the plan in `trading/daily/05122026/05122026_daily_forecast.md`, the CORRECTION note on KN-008, and the 05122026 team review.
4. **Theory has limits over a week.** Payrolls moved the euro, not the yen: the rate gap still dominated. PPP explains nothing at this horizon.
5. **Activity against cost.** With buy-only rules, USD 10 fees, deal minimums and three of five cards at "stay in USD", forcing more trades would have cost money. (Optional point for the report.)
6. **Tools can be wrong.** The zone app said "Enter" on 7 Dec with a stale price; checking the live chart avoided a bad entry.
7. **An old floor becomes a new ceiling (from the EUR test, KN-009 and KN-010).** The target came from the app's resistance band at 1.0872 to 1.0888: a November low (about 22 Nov) that the euro broke below in early December. On 7 Dec the euro rose back into it and stalled. Asking why the target sat there showed how support turns into resistance: traders who bought at the old floor sell at break-even when the price returns, and that selling stalls the rise.
   - **Evidence:** KN-010 sold at 1.08712 as the price entered the band (quote 1.08744): +USD 85.00 before fees, +USD 65.00 after both; app chart `data/screenshots/kn_20261207_2013_EURUSD_appchart.webp`; walkthrough in section 4 (KN-009 and KN-010).
   - **Limit:** one touch is weak evidence, and one trade is one observation.
   - **Next time:** mark old floors and ceilings before entering, and set targets at the first one in the way.
   - **Why the experiment mattered:** it was written down before the trade, so even one trade taught something about the method, not only about the result.
   - **For the report (criterion 3, third person):** "The pre-registered EUR test showed that a broken support level acted as resistance: the trade reached its target at the lower edge of the November low's band and was closed there."
8. **Limitation: one week, so each case happened once.** Trading ran for five sessions (2 to 8 Dec), so every kind of decision was tried about once: one event entry (KN-004), one card-rule exit (PN-001 and KN-005), one post-event test (KN-009 and KN-010), one major US release (payrolls), one resistance target. A single result cannot separate a good method from luck: KN-009 reaching its target supports the drift idea and the floor-to-ceiling lesson, but it would need many repeats to show they work.
   - **How to say it:** "Our results are single observations. They illustrate the method; they do not prove it."
   - **What would fix it:** a longer window with the same rules repeated; or testing the zone and resistance rules on past data (the app can run on 100 days of FRED or Alpha Vantage prices) to see how often a band like 1.0872 to 1.0888 actually stopped a bounce.
   - **For the report (criterion 3, third person):** "The five-session window allowed each type of decision to occur only once, so the outcomes illustrate the strategy rather than test it statistically; a longer period or a historical test of the zone rules would be needed to separate method from chance."

---

## 9. Likely questions and short answers

- **"Why did you buy the yen and yuan early but spread the euro?"** Our cards expected the yen and yuan to strengthen, so waiting would make them dearer; the EUR card expected the euro to weaken, so spreading was cheaper on average.
- **"Why so few speculative trades?"** We traded only where the card and a zone agreed. Buy-only rules meant three of five currencies (EUR, GBP, AUD) had no allowed trade, and fees made extra trades costly. All transactions count to 14 (team decision), 3 speculative.
- **"What was the significant market event?"** US payrolls on 4 Dec: −6,000 against +90,000; the dollar fell, the euro rose, the yen hardly moved; we bought the last EUR reserve tickets after it.
- **"What would you do differently?"** Add a mixed-result rule to event plans; check the card setting before every trade; follow the plan for required purchases around big releases (kn: the last EUR ticket should have waited for Monday, as planned).
- **"What is a stop and why on a daily close?"** The price where the idea is proven wrong. On a daily close so that a short intraday spike does not close a good trade.
- **"How did you use ASM2?"** Each card is a member's ASM2 forecast in one page (kn's ASM2 pair was USD/CNY; each member names their own pair and the section of their ASM2 that set the view); a member without a card for a pair used the team outlook. The card decides the direction of every trade.
- **"What did you do personally?"** Your line in the table in section 1, with one trade or decision you can explain in full (why, when, the result).
- **"How did you use AI?"** Claude Code helped organise the repository, check sources, draft the daily reviews and trade notes from our own fills, and check the logs; every figure comes from the platform or a cited source, and the decisions were ours. It is named in the AI statement.

---

## 10. Final results (trading ended 12:00 ICT Tue 8 Dec)

Sources: `trading/daily/08122026/08122026_team_review.md` and `07122026_team_review.md`; leaderboard screenshot `data/screenshots/kn_20261208_1151_StockTrak_leaderboard.png` (received 11:51 ICT, no time shown, so it may sit a few minutes before the 12:00 lock; update this section if a later portfolio screenshot differs).

**The result in one line:** "We finished first of the eight teams on the leaderboard, at USD 5,002,035.50, up 0.04% after fees (leaderboard at 13:35 on 8 December), with 16 transactions, all three required purchases complete and no position sold to act on a view."

| Item | Final figure | Status |
|---|---|---|
| Portfolio value | USD 5,002,035.50 (+USD 2,035.50, +0.04%) at 13:35 ICT 8 Dec; 11:51: USD 5,001,689.15 (+0.03%). The platform keeps repricing the open yen position after 12:00, so the report quotes the 13:35 screenshot and says so | VERIFIED (leaderboard screenshots) |
| Rank | 1 of the 8 teams shown at 11:51 and 13:35 (next at 13:35: hntut2team7, +0.02%; earlier: +0.01%; the other six −0.01% to −0.06%) | VERIFIED (leaderboard) |
| Cash / positions | USD 4,222,087.57 / USD 779,947.93 (13:35) | Cash DERIVED; it equals Monday's cash after KN-010 exactly, so no trade on Tuesday |
| Transactions | 16 (11 PRIMARY, 5 SPEC: 3 opening, 2 closing); minimum 15 met | VERIFIED (`tradelog_check.py`; all 16 fills match the platform) |
| Fees | USD 160 (USD 10 per ticket, assumed: open question 17) | DERIVED |
| Required purchases | EUR reserve USD 271,151 of 250,000; CNY 1,000,000; JPY 50,000,000; none sold | VERIFIED |
| Realised speculative P&L | PN-001/KN-005 −USD 119; KN-009/KN-010 +USD 85; together −USD 34 before fees, −USD 84 after | VERIFIED (platform amounts) |
| KN-004 (JPY 7,500,000, open at the lock) | About +USD 164, +0.5R at 09:04 (JPY/USD 0.00624); stop and target not hit; valued at the 12:00 price | DERIVED; its exact 12:00 value is not recorded (no positions screenshot) |

**Why the portfolio is up while realised speculation is down (the answer to "how did you make money?"):**
- Most of the gain is on the **required purchases**, not on speculation. Buying the yen early (both the JPY lease purchase and KN-004) gained as the yen firmed against USD on BoJ hike expectations; the EUR reserve gained as the euro recovered after payrolls (worth about +USD 437 to +USD 519 on cost on 7 and 8 Dec); the yuan purchase was slightly down (about −USD 90 to −USD 222), because the PBoC braked the yuan's rise.
- Be precise: for Corporation 5 these purchases are **hedges of known payments**, not bets. Their gain means buying early cost less in USD than buying at the end would have; that is the case for hedging early when the card expects the currency to strengthen. It is not speculative skill.
- The speculative side was small and close to break-even by design: one card-rule exit (−119), one pre-registered test that worked (+85) and one event trade still open (KN-004, in profit).

**The last day (8 Dec): no trade, and why.**
- **08:15 PBoC fixing 6.7062**, slightly stronger than Monday's 6.7073 but about 427 pips weaker than the estimate (estimate from one source): still braking, CNH stayed Weakened; CNH/USD 0.14986 never reached the buy area 0.14941 to 0.14947.
- **06:50 Japan GDP −0.8%** annualised against −0.1% expected: a miss, but the BoJ hike stayed on track and the yen held, so the JPY card held; the price stayed above the add zone. KN-004 held.
- **About 10:00 China trade:** exports +30.2% (poll +30.5%), imports +41.8% (+40%), surplus USD 117.5bn (122bn): close to expectations, no surprise, so no trade.
- **10:30 RBA:** held at 4.85%, unanimous, "restrictive for a time": no hike and no tightening bias, so the AUD buy trigger was not met.
- **Say it this way:** "On the last morning every release came in close to what was priced, or did not change the driver of our card. No price reached a zone, so we did not trade just to add to the count. The lecturer asked for as many trades as the strategy supports, not trades for their own sake."

**What each member must add before the interview:** your own trades (IDs from section 4) and your contribution (sections of the report, cards, reviews) in section 1, in your own words.

# BAFI3182 notebook: knowledge relevant to ASM3 (condensed)

Condensed on 1 December 2026 from `BAFI3182_notebook.docx` (about 112,000 words, Weeks 1 to 13). Kept: Week 5 (FX theory), Weeks 6 and 7 (trading lab, trading case, P&L and event attribution), and the few Week 9 and Week 11 items ASM3 uses. Dropped: Weeks 1 to 4 and 8 and 10 to 13 and all ASM1, ASM2 and ASM4 material. Week 12 (monetary policy) was not condensed; it is RBA-focused, so use current central bank sources for the actors in this case (Fed, ECB, BoJ, PBoC). Tags from the notebook: **[Not from course materials]** (method or update added by the notebook author), **[Corrected]** (an error in course materials fixed), **[illustrative]** (hypothetical numbers, never quote as estimates). Rates quoted below are the notebook's planning rates, not platform quotes; verified market data are in `docs/ASM3_evidence_log.md`.

## 1. Quoting and execution (Weeks 4 and 5, §5.1 to §5.3, §5.7)

- **Exchange rate** = price of the first-named (base, commodity) currency in terms of the second (terms) currency. AUD/USD 0.6600 means 1 AUD costs USD 0.6600. Appreciation or depreciation refers to the base currency; if AUD/USD falls, USD/AUD rises, so the USD appreciates. Direct quote = domestic currency per unit of foreign (most countries, including Vietnam); indirect = foreign per unit of domestic (Australia, New Zealand).
- **Two-way price:** bid (price maker buys the base currency) is below the offer or ask (price maker sells the base). The market charges no commission; costs sit in the spread. Dealers are price makers; corporations and the platform's users are **price takers**: you **sell at the bid and buy at the ask**. Every position therefore starts with the spread as a loss (buy AUD 100,000 on 0.6610/0.6612: pay USD 66,120, valued at the bid USD 66,100, less the USD 10 commission, so about -USD 30 at once).
- **Pips:** the last digit of the usual quote (AUD/USD 0.0001; USD/JPY 0.01). Pip values differ by pair, so compare costs in **basis points of the mid price**: (ask - bid) / mid x 10,000.
- **Transposing a quote ("reverse and invert"):** EUR/AUD 1.3755-1.3765 becomes AUD/EUR 1/1.3765 to 1/1.3755 = 0.7265-0.7270. The new bid must still be the smaller number; forgetting to swap bid and offer is the common error.
- **Cross rates (price-taker logic):** AUD/JPY bid = AUD/USD bid x USD/JPY bid; offer = AUD/USD offer x USD/JPY offer. Through two USD-quoted pairs: EUR/AUD bid = EUR/USD bid / AUD/USD offer. Rule: work through the trades a price taker would actually make.
- **Spot** settles two business days after the deal (value date); short-dated before spot; **forward** beyond two days. Only one instrument exists in FX: a contract to exchange currencies; contracts differ only in the delay.
- **Forward rate (covered interest parity)** [Not from course materials]: F = S x (1 + i_terms x d/B_terms) / (1 + i_base x d/B_base), with B = 365 for AUD and GBP and 360 for USD, EUR and JPY. The lower-rate currency trades at a forward premium. A forward removes the interest differential; it is **not a forecast**. A forward entered without an exposure is speculation.
- **Arbitrage** (two-point and triangular) needs one bank's offer below another's bid, and a gap larger than transaction costs; such gaps close quickly. Only one direction of a triangle works.
- **Market size** [Updated, Not from course materials]: BIS Triennial Survey, April 2025: USD 9.6 trillion a day (up 28% from 2022); USD on one side of 89% of trades; UK 38% of turnover; UK, US, Singapore and Hong Kong 75% (BIS 2025). Cite current figures (see `sources/BIS-TRI_otc_fx_turnover_april2025.txt`).

## 2. Hedging, speculation, participants (§5.4, §5.5)

- **Exposure** is the risk of unfavourable exchange rate moves. **Hedging** reduces it (forward, option, futures), usually at the cost of the upside and a small spread. **Speculation** voluntarily takes risk to profit: expecting appreciation go long (buy), expecting depreciation go short (sell what you do not hold) and close out later. Corporations are price takers, may be barred from speculating by board policy, and rarely find arbitrage.
- **Central banks** bank for the government and intervene to influence the currency: "smoothing" (keep moves orderly) and "testing" (force the market to re-evaluate). A **clean float** has no intervention; a **dirty float** has intervention (most floaters).
- **Application to Case 3:** a firm with a known future payment in foreign currency is short that currency. Buying now fixes the USD cost (hedging); waiting for a better rate is a speculative stance on the pair even though the purchase is required. No payment dates are given, so argue and record the choice.

## 3. Exchange rate systems and the managed CNY (§5.8)

- Gold standard, Bretton Woods (pegged to USD, USD to gold), floating from 1971 to 1973. Problems of fixed rates at a non-equilibrium level: reserve depletion, monetary instability, vulnerability to speculative attack (rate set too high, speculators short the currency and force a devaluation; example 1997 baht crisis).
- **CNY** [Clarified]: the course notes describe the yuan as fixed and periodically adjusted, true until July 2005. Since then it is a **managed float** with reference to a basket, a daily trading band around a central parity (the daily "fix"), per the IMF account (Das 2019). The determinants explain the pressure on the yuan; the fix, the band and official action decide how much of it reaches the rate. For each movement, say whether it came through spot inside the band or through the fix.

## 4. Determination of exchange rates (§5.9, §5.10)

Demand for a currency comes from exports and capital inflow; supply from imports and capital outflow. Equilibrium where they meet; analyse any change by asking which curve shifts. For USD pairs the mirror image holds (demand for USD = supply of the other currency).

| Determinant | Mechanism | Direction and caveat |
|---|---|---|
| 1. Relative inflation and PPP | Higher domestic inflation cuts export demand and raises imports | Currency depreciates (relative PPP: %change in S ≈ domestic inflation - foreign inflation) [Not from course materials]. A long-run anchor only; non-traded goods and income differences (Balassa-Samuelson) mean an "undervaluation" is not a forecast |
| 2. Commodity prices | Higher world prices raise export receipts and demand | Commodity currencies (AUD) appreciate; buyers cannot switch suppliers when prices are world-wide |
| 3. Relative growth | Faster growth raises imports (supply of currency up) but can attract capital inflow | Net effect uncertain |
| 4. Relative interest rates | Higher rates attract capital, so the currency appreciates | Only if the **real** rate is higher; high nominal rates usually reflect inflation, which depreciates the currency. Links to the **carry trade** (borrow low-yield, invest high-yield) |
| 5. International speculation and investment | Capital flows to strong economies and out of weak ones | Strong USD tends to hurt non-US economies |
| 6. Expectations | Self-fulfilling: expected fall means selling now | Reinforcing when aligned with other determinants |
| 7. Official intervention | Central bank buying or selling, smoothing and testing | Under a managed regime it caps or slows moves |

When two determinants point the same way the pressure compounds; when they conflict, direction depends on relative size. Exercise answers worth keeping: RBA cut while the Fed holds, AUD depreciates; 20% rise in iron ore, AUD appreciates; higher domestic inflation, depreciation. Writing models: a "mechanical" statement ("The Fed raised rates and USD/JPY rose") becomes "fluent" by naming the real-rate gap, the other central bank's stance, the carry-trade effect and the official ceiling (intervention near 145 to 152 in 2022), and by checking figures against data.

## 5. The trading lab (Week 6)

**Objectives:** (1) execute the scenario (primary); (2) speculate for profit (secondary). All transactions go through the platform.

**Market view (prepare before trading).** Per pair: direction over the window; two or three dominant determinants; dated catalysts; entry, target and stop; size within the limits and the share of the account at risk. Use charts at most for timing after a written fundamental view (FAQ Q5).

**Platform workflow.** Portfolio Simulation, then Make a Trade (Cash Spots or Forex), choose the currency, the action and the number of units, then Review Order. Actions: **Buy** (long), **Sell** (close or reduce a long), **Short** (sell what you do not hold, to profit from a fall), **Cover** (buy back a short). The Confirm Order screen has a **Trade Notes** box ("You must explain why you made the decision HERE"); then Place Order. Evidence pages under My Portfolio: Portfolio Summary, Transaction History, Order History, Trading Notes. On the Trade Notes page and the Transaction History page, **Export To Excel**: the two mandatory attachments. Example quote: AUD/USD 0.66186/0.66198, buying 1,000 AUD costs USD 661.98 estimated plus USD 10.

**Deal limits and fees.** Per transaction (case governs): CNY 100,000 to 500,000; GBP 10,000 to 50,000; JPY 5m to 15m; EUR 10,000 to 50,000; AUD 10,000 to 100,000; other currencies no limit. USD 10 commission per transaction (deck). A USD 10 fee is 100 pips on 1,000 AUD, 10 pips on the AUD 10,000 minimum, 1 pip on the AUD 100,000 maximum; a round trip on 100,000 AUD with a 2-pip spread costs about USD 40 (breakeven about 4 pips). Small frequent trades lose money even with a correct view.

**Fee as basis points of the deal (illustrative rates):**

| Deal | USD value | USD 10 fee | Round trip |
|---|---|---|---|
| CNY 100,000 (min) | 14,925 | 6.70 bp | 13.40 bp |
| CNY 500,000 (max) | 74,627 | 1.34 bp | 2.68 bp |
| JPY 5,000,000 (min) | 31,368 | 3.19 bp | 6.38 bp |
| JPY 15,000,000 (max) | 94,103 | 1.06 bp | 2.13 bp |
| EUR 10,000 (min) | 10,970 | 9.12 bp | 18.23 bp |
| EUR 50,000 (max) | 54,850 | 1.82 bp | 3.65 bp |

**Trade notes (what the marker needs).** Five parts: (1) purpose (PRIMARY or SPEC, with a running count); (2) view and driver; (3) trigger (data, news or level, dated, with the consensus used and its source); (4) exit plan (target and stop); (5) risk (size in dollars and as a share of the account, arithmetic shown). Weak: "Buy USD/JPY, think it will go up." Strong: long USD/JPY, JPY 15m at 149.85 ask, view and driver named, target 151.20, stop 148.90, risk about USD 639 = 0.013% of USD 5 million. Write each note at the time of the trade.

## 6. Case 3 worked through (§6.8) [illustrative rates: USD/JPY 159.4, EUR/USD 1.097, USD/CNY 6.70]

| Requirement | Foreign amount | USD at mid | Fewest deals | Example split |
|---|---|---|---|---|
| CNY reserve (5% of USD 5m) | CNY 1,675,000 | 250,000 | 4 | 3 x 500,000 + 175,000 |
| JPY supplier | JPY 50,000,000 | 313,676 | 4 | 3 x 15,000,000 + 5,000,000 |
| EUR lease | EUR 100,000 | 109,700 | 2 | 2 x 50,000 |
| Total | | 673,376 (13.5% of the account) | **10** | at least USD 100 of fees |

- With the deck's maxima (CNY 200,000, JPY 20m) the same requirements need 14 deals, so the case's limits matter. Four CNY deals cover any USD/CNY rate from 6.0 to 8.0.
- **Total USD cost** of a leg = sum of (units x price paid) + USD 10 x number of deals, where price paid is the maker's side (selling USD for JPY is done at the maker's USD/JPY bid). Four drivers of cost: (1) fewest, largest deals (fixed fee weighs three times as much on a minimum JPY deal as on a maximum one); (2) **direct USD legs** (a third currency adds a second spread and fee; USD is on one side of 89% of trades); (3) **timing**, the largest lever: 1% on USD/JPY moves the JPY leg's USD cost by about USD 3,137, and 1% across all three legs about USD 6,734, against USD 100 of fees; (4) no over-buying.
- **Tranching (Example 6.5):** four JPY deals are four decision points, spreading timing risk. Meese and Rogoff (1983) supports not betting on waiting for a better rate at short horizons; the notebook's sample tranche run (15m at 159.10, 15m at 158.62, 15m at 159.35, 5m at 158.90) costs about USD 314,485 including fees. A defensible routine: write the view first (direction, dated catalysts, the level at which you stop waiting), buy some tranches early, hold others for a stated level, tag each PRIMARY with its rate and reason, and record whether the timing was hedging or speculation.
- **Secondary task:** each order in the Transaction History is probably a transaction, so a round trip counts as two (15 orders is about 8 round trips); if only opening orders count, 15 positions (up to 30 orders). Fifteen speculative orders cost at least USD 150 in fees; with the primary deals at least USD 250 (0.005% of the account). A 1% favourable move on the largest JPY deal earns about USD 941 (0.019% of the account), so expect a return of a few basis points to a few tens of basis points. CNY is managed, so its moves are small; JPY and EUR carry more event risk. Speculation is not restricted to the primary currencies.
- **Keeping the two tasks apart:** if the platform marks the account to market, yen and euro bought for the primary task remain positions until the window ends (a 1% fall in USD/JPY would cut the account by about USD 3,137 on JPY 50m). Report two blocks: scenario holdings (cost of acquisition, fees, mark-to-market) and speculation.
- Context noted at the time (refresh before use): BoJ at 1.25% with a December hike widely expected after the window; USD/JPY near 160, the zone where Japan's authorities intervened earlier in 2026; PBoC fixings weaker than model estimates (see `docs/ASM3_research_return.md` for the verified updates).

## 7. Managing positions, performance and event attribution (Week 7)

- **Open position:** unrealised P&L marked at the bid if long the base currency, the ask if short. Closing realises it. Averaging down on a loser raises risk. **Stops and targets** make maximum loss a decision. Reduce size or close before high-impact events if the view does not depend on them (scheduled releases can gap through stops). Record every strategy change and its reason: a change driven by new data shows consistent reasoning; a change after a loss with no new information looks emotional (FAQ Q6, Q10).
- **P&L** [Not from course materials]: long = (exit bid - entry ask) x base amount - costs; short = (entry bid - exit ask) x base amount - costs. Convert every P&L to USD before adding. **Portfolio return** R_p = (V_end - V_start) / V_start, with V the account value (cash plus open positions at market) in USD; the account starts at USD 5 million after the reset. Example 7.1's five hypothetical trades net USD 1,849.73, a return of 0.037% on USD 5 million: returns this small are normal, so the report should discuss process and attribution, not the headline return. A tiny move does not cover costs.
- **Risk-adjusted performance** (Week 11, read ahead): HPY = (F - B + I) / B (no income term here); Sharpe index = (R_p - R_f) / σ_p using the standard deviation of daily account returns; coefficient of variation = σ_p / R_p; Jensen's alpha = (R_p - R_f) - β_p (R_m - R_f). Compare against a benchmark (for example holding USD, or a simple carry strategy) and note whether one position drove the result (concentration, not diversified skill).
- **Event attribution chain (§7.3):** (1) the event: what happened, when, what was expected (consensus against actual); (2) the transmission: which determinant it hit and through which curve; (3) the market reaction: size and direction in your pairs, with times and prices; (4) your decisions: positions before, actions after, why (trade notes); (5) the outcome and lesson: P&L effect, what you would do differently (position size before events, over-reliance on one driver). Judge the event by its **surprise** (actual minus consensus), not its size (Kuttner 2001: small responses to anticipated, large to unanticipated; US Treasury yields, not FX).
- Illustration (Example 7.2): US CPI 0.2 percentage points above consensus lifts the 2-year yield about 10 bp; USD/JPY rises about 1 yen, AUD/USD falls about 50 pips via the relative-interest-rate determinant.
- **Lessons-learned evidence:** transaction costs punish over-trading (Barber and Odean 2000; cost total as a share of gross P&L); holding losers longer than winners (Shefrin and Statman 1985; compare average holding periods in the export). Evaluate, do not summarise: note that their evidence is equities and a three-week simulation gives only a handful of trades, so a pattern is worth noting but not proven.
- **Fluent versus mechanical models** for the report: Executive Summary, mechanical: "The team earned 2.1%. Our best trade was USD/JPY. Performance was satisfactory." Fluent: the return driven by a global shift in US policy expectations (hawkish FOMC), passing through national policy gaps (BoJ near zero) to the pair, with a loss in a commodity currency showing the team under-weighted how fast a global shock reaches a smaller open economy; ties each result to the ASM2 view. (Illustrative; use your own exports.)

## 8. Week 9 and Week 11 items ASM3 uses (read ahead)

- **Forwards (Week 9, §9.3):** an OTC agreement to buy or sell an amount at a future date at a pre-agreed price; removes downside and upside; flexible but hard to unwind; intermediaries quote two-way prices (hedger sells at the bid, buys at the offer). The course screenshots show only spot dealing on the platform, so a forward is a comparison for a payment with a future date, not an option here. An FRA locks an interest rate (the notes' USD 100,000 settlement example is overstated tenfold; USD 10,000 is right).
- **Options (Week 9):** a call or put gives protection and keeps the upside for a premium; contrast with the forward, which gives up both.
- **Performance measures (Week 11, §11.11):** formulas in section 7 above. Example: Fund A (12%, σ 18%, β 1.2) beats Fund B (10%, σ 10%, β 0.8) on raw return but loses on Sharpe (0.444 against 0.600), alpha and Treynor: raw returns alone mislead.

## 9. How ASM3 uses each week (summary)

- **Core:** Week 5 determinants, quoting and §5.5 (exposure, hedging versus speculation), §5.8 (managed CNY and the fix); Week 6 §6.5 (limits), §6.8 (primary task worked through); Week 7 §7.2 (P&L, return, two blocks) and §7.3 (event chain). Week 4 two-way pricing is supporting (the lecturer said it links to the assignment).
- **Read ahead:** Week 9 forwards and hedging; Week 11 Sharpe and HPY with a hold-USD benchmark; Week 12 central bank actors (the BoJ and PBoC legs).
- **Supporting:** Week 8 technical and fundamental analysis and systematic risk (several USD pairs share one factor); the FAQ says technicals only for timing after a written fundamental view.
- **Beyond the course:** see section 11 of `BAFI3182_assignment_expectations.md` (sources, what each connects to, how to evaluate it).

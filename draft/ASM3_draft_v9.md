# FX Market Analysis and Trading Strategies: Corporation 5 trading report

**DRAFT v9 (refine cycle 3 fixes: event finding restated, waiting rule credited, lessons in the ES, KN-004 upside sized, sources named; v8 = v7 plus Figure 2.1 from 15-minute TradingView bars and the corrections they require: the yen rose at the release; the team bought after the euro's spike, not at the high; v7 = v6 plus the speed of the currency market's reaction merged into lessons 1 and 2; v6 = v5 plus Appendix A, the trade register; v5 = v4 plus Markdown image previews; v4 = refine cycle 2 fixes: market pricing and asymmetric payoff, risk scale, minimum tickets and second euro comparator, zone test, USD benchmark, theory evaluations). NOT FOR SUBMISSION**

Team: [TEAM FACTS NEEDED: team name (Han01_Team5?), members and student IDs, campus, lecturer]. Word count: [to be stated on the cover page after trimming; counted both ways until the lecturer answers open question 2].

## Glossary

[UPDATE NOTE: add or remove terms in each later version so that this list matches the final text; keep both lists alphabetical; delete this note before submission.]

| Term | Meaning in this report |
|---|---|
| Asymmetric payoff | A position whose possible gain is much larger than its possible loss, because the event that would produce the gain is not priced |
| Average true range (ATR) | The average daily price range over recent sessions; used to set how far a stop sits from the entry |
| Basis point | One hundredth of a percentage point (0.01%) |
| Carry trade | Borrowing in a low-interest currency to hold a higher-interest currency |
| Central parity (fixing) | The yuan reference rate the People's Bank of China sets each morning; onshore trading may move only 2% either side of it |
| Consensus forecast | The median economist forecast of a data release, published before the release |
| Countercyclical factor | An adjustment the People's Bank of China can add to the fixing to lean against market pressure |
| Deal limit | The minimum and maximum size of one transaction set by the case |
| Drift | The slower movement of a currency in the days after a release, as markets continue to respond to the news |
| Fibonacci retracement and extension | Price levels at fixed ratios (23.6%, 38.2%, 50%, 61.8%, 78.6%; 161.8%) of a previous price swing, used to mark entry zones and targets |
| Indicative data | Prices shown by a chart provider from a data feed, not the prices at which the platform fills orders |
| Managed float | An exchange rate that moves with the market inside limits set by the central bank |
| Market estimate (of the fixing) | The yuan fixing that banks and analysts expect from the previous close and market moves, reported in the press before the actual fixing |
| Non-farm payrolls | The monthly change in US employment outside farming, the headline figure of the US employment report |
| Paper loss or gain | The change in value of a position that has not been sold |
| Pip | The smallest usual price step of a currency pair (0.0001 for EUR/USD and the yuan fixing) |
| Random walk | A forecast that tomorrow's exchange rate equals today's |
| Reward-to-risk ratio | The distance from entry to target divided by the distance from entry to stop |
| Selective hedging | Timing or sizing a hedge according to a market view |
| Stop | The price at which a losing position is sold |
| Support and resistance | Price levels where past falls (support) or rises (resistance) have stopped |
| Surprise | The actual value of a release minus its consensus forecast |
| Trade ID | The member's initials and a sequence number; KN-004 is the fourth trade logged by member KN |
| View card | A one-page dated statement of the macroeconomic driver, the expected direction and the trade rule for one currency |
| Zone | A price range marked by technical analysis for buying or selling |
| Zone app | The team's tool that calculates zones, stops and reward-to-risk ratios from past daily prices; it makes no forecast |

## Abbreviations

| Abbreviation | Full form |
|---|---|
| AI | Artificial intelligence |
| ATR | Average true range |
| AUD | Australian dollar |
| BLS | US Bureau of Labor Statistics |
| BoJ | Bank of Japan |
| CFETS | China Foreign Exchange Trade System |
| CME | CME Group (Chicago Mercantile Exchange) |
| CNH | Offshore Chinese yuan (traded outside mainland China; the platform's yuan) |
| CNY | Onshore Chinese yuan (renminbi) |
| ECB | European Central Bank |
| EMA | Exponential moving average |
| EUR | Euro |
| FA | Fundamental analysis |
| Fed | US Federal Reserve |
| FOMC | Federal Open Market Committee |
| FX | Foreign exchange |
| GBP | British pound |
| ICE | Intercontinental Exchange (source of TradingView's indicative FX data) |
| ICT | Indochina Time (UTC+7) |
| ISM | Institute for Supply Management |
| JPY | Japanese yen |
| MoF | Ministry of Finance (Japan) |
| PBoC | People's Bank of China |
| PPP | Purchasing power parity |
| TA | Technical analysis |
| USD | US dollar |
| UTC | Coordinated Universal Time (ICT = UTC + 7) |

## Executive Summary

From the platform reset at 08:00 ICT on 2 December to the close of trading at 12:00 ICT on 8 December 2026, the team's account rose from USD 5,000,000 to USD 5,002,035.50, a return of 0.04%, and ranked first of the eight teams shown on the platform leaderboard (leaderboard at 13:35 ICT, 8 December 2026; Appendix B). The account paid USD 160 in fees on 16 transactions (USD 10 per ticket, assumed), above the case's minimum of 15. Corporation 5's three requirements were met by 4 December: EUR 250,000 for the reserve, CNY 1,000,000 for the Chinese supplier and JPY 50,000,000 for the Japanese lease. Buying the yen early was worth about USD 2,150 against the 8 December price, and the speculative positions that were opened and closed lost USD 34 before fees. The strategy used fundamental analysis to forecast each currency's direction and technical analysis to set entry zones, stops and targets in that direction only. The result is explained by the interaction of global, national and local forces. The global force was a stronger US dollar: the Federal Reserve's broad dollar index rose 2.4% between 30 October and 4 December as markets priced further Fed rate rises (Board of Governors of the Federal Reserve System 2026a; CME Group 2026). Three national responses changed how that force reached each currency. Japan had bought yen in April, May, July and August 2026 to resist a weaker yen, and the Bank of Japan stated that it would continue to raise its policy rate (Ministry of Finance Japan 2026; Ueda 2026). The People's Bank of China let the daily yuan fixing strengthen only slowly (China Foreign Exchange Trade System 2026) and kept it weaker than market estimates reported in the press, which slowed the yuan's rise. The European Central Bank's deposit rate of 2.50% stayed well below the Fed's target range of 3.75% to 4.00% (European Central Bank 2026; Board of Governors of the Federal Reserve System 2026b). The team weighed these national policies above the global dollar trend for the yen and the yuan, and that judgement set the local decision for Corporation 5: buy the yen and the yuan early, spread the euro purchase across the window, and otherwise stay in US dollars. The analysed event, the US employment report of 4 December, showed that a surprise reaches a currency within minutes through the expected policy path, and that national policy decides how much of the move lasts: the euro and the yen each rose about 0.3% to 0.4% within 15 minutes, and only the yen kept most of its gain. Three lessons follow: a release plan needs a row for mixed results, and required purchases belong before a release or in the next session; the market prices a release faster than a trader can react to its headline; and a position without a forecast should not be opened. The gain came from timing the required purchases on the team's forecasts, a view that paid on the yen and cost a little on the yuan, rather than from the separate speculative positions.

## 1 Trading Strategy

### 1.1 Currency pairs and expectations

The strategy answered one question: how should Corporation 5 buy the currencies it needs, and where should it take a view, when it has five trading sessions and can only buy and sell against the US dollar? The case fixed three pairs. The euro reserve, the yuan payment and the yen lease required EUR/USD, USD/CNH and USD/JPY. The platform quotes the offshore yuan (CNH), which stood in for the case's CNY. The team also prepared forecasts for GBP/USD and AUD/USD, because these currencies were tradable and could have offered speculative opportunities, but the forecasts gave no reason to buy either currency.

The team's starting expectations were set in its outlook of 2 December and updated in a written forecast each morning (team records). For the yuan, the outlook expected a modestly stronger currency over the window, driven by exporters converting dollars before the year end and by a fixing that the PBoC was letting drift lower, which means a stronger yuan. For the yen, it expected a small gain, because Japan's Ministry of Finance had bought yen four times in 2026 and warned against further weakness near 160 yen per dollar (Ministry of Finance Japan 2026; team records), and the Bank of Japan was expected to raise its rate, which would reduce the appeal of borrowing in yen to buy higher-yielding currencies (the carry trade). For the euro, the outlook expected the currency to be flat to weaker: both central banks were expected to raise rates, but the Fed from a higher level and sooner, which kept the rate gap in the dollar's favour. For the pound and the Australian dollar, it expected the US dollar to stay firm. These expectations built on Assessment 2 through the view cards. A card restated a member's Assessment 2 conclusion on one page, and the daily forecasts tested it against the window's data instead of repeating the analysis. The yuan card is the clearest case: it carried the author's Assessment 2 forecast of a slow fall in USD/CNY, with a three-month central value of 6.64, because the PBoC was letting the fixing strengthen while holding it weaker than market estimates (team records). The window confirmed the direction but not the pace. The fixing strengthened by 126 pips between 9 November and 8 December, but by only 17 pips within the window (China Foreign Exchange Trade System 2026), and the early yuan purchase cost USD 222 more than buying at the end of the window (Table 1.1). The other members' Assessment 2 forecasts covered GBP/USD and USD/JPY but were not recorded as cards, so the window's yen and pound views came from the team outlook of 2 December; the euro and Australian dollar views came from the outlook alone, because no member forecast those pairs in Assessment 2.

### 1.2 How a trade was made: five stages

Each speculative trade was designed to pass through the five stages in Figure 1.1, and Section 1.4 reports where trades departed from them. Fundamental analysis (FA) made the forecast, and technical analysis (TA) then identified the most reasonable entry zone, stop and target in the forecast direction. By design, TA never chose the direction; PN-001, the one trade in which it effectively did, lost USD 119 (Section 2.3).

**Figure 1.1** The team's trading process: fundamental analysis sets the direction, technical analysis sets the price levels [Insert `output/tools/figures/fig1_1_process.png`]

![](../output/tools/figures/fig1_1_process.png)

*Source: team trading plan and trade logs (team records).*

In the first stage, the morning forecast reviewed each currency's macroeconomic drivers against dated sources: central bank decisions and statements, interest-rate expectations, data releases and official intervention. It stated whether the currency was expected to rise or fall against the US dollar during the window. In the second stage, a member recorded that forecast for one currency on a view card, a one-page dated statement of the driver, the expected direction and the trade rule. A purchase was allowed only when the card expected the currency to strengthen against the US dollar, because the platform allowed buying and selling but not short selling. A changed forecast produced a new dated card, never an edit.

In the third stage, TA marked the prices at which to act on the card. Fibonacci retracements and support and resistance levels gave the entry zone, the average true range (ATR) set the stop, and a Fibonacci extension or the next resistance level gave the target. An exponential moving average (EMA) served as a trend filter. The team's zone app calculated these levels from Federal Reserve and Alpha Vantage daily data, and the member redrew them on the live TradingView chart. Figure 1.2 shows the chart for the speculative yen purchase KN-004 twelve minutes before the order: the yen card expected the yen to strengthen, and the 38.2% and 50% retracement levels became the trade's two targets.

**Figure 1.2** TA set the targets for the yen purchase KN-004 (JPY/USD, daily bars, TradingView, 09:12 ICT 3 December 2026) [Insert `output/tools/figures/fig1_2_kn004_zone.png`]

![](../output/tools/figures/fig1_2_kn004_zone.png)

*Source: member's TradingView chart (screenshot, team records); fill and targets from the trade log.*

In the fourth stage, three checks applied the risk rules. A trade needed a reward-to-risk ratio of at least 1.5, the loss on any one view was capped at USD 10,000, and no order was placed in the 30 minutes before a major release or in the 15 minutes after it. The zone app supplied the levels and gave no forecast. Claude, an AI assistant (Anthropic 2026), re-tested the card against dated sources each morning and after each release, applied the rules to the app's levels and drafted the trade note; it never placed an order or supplied a price. The member read the StockTrak quote, which decides the fill, and placed every order. In the fifth stage, each order received a trade note on the platform and a row in the member's trade log, identified by the member's initials and a sequence number (KN-004 is the fourth trade logged by member KN; Appendix A lists every transaction by its ID), and open positions were reviewed after each major release.

### 1.3 From theory to trading rules

The strategy applied three course theories and turned each into a rule. Each theory helped in one part of the window and failed in another.

The first theory was interest-rate differentials and the carry trade. A currency with a higher expected interest rate should attract capital, so the expected rise in the Fed's rate favoured the US dollar over the euro and the yen. The theory supported the decision to stay out of speculative euro positions. It also warned against a large yen position, because the yen remained the lower-yielding currency even if the Bank of Japan raised its rate. The team therefore held its speculative yen purchase, KN-004, to JPY 7,500,000, half of the deal limit. The theory failed to predict the yen's resilience: the yen gained over the window although a Fed rise stayed fully priced, because Japan's intervention threat and the Bank of Japan's stated intention to keep raising rates offset the rate gap. On the day of the payrolls release the theory did work: the yen rose as US yields fell (Section 2.2).

The second theory was the managed float. China's central bank sets a daily central parity (the fixing), and onshore yuan trading may move only 2% above or below it (People's Bank of China 2014). Since 2015 the fixing has been based on the previous day's close, adjusted for supply and demand and for moves in major currencies (People's Bank of China 2015). Jermann, Wei and Yue (2022) show that the fixing follows two pillars, the previous close and a basket of currencies, and that a "countercyclical factor" added in 2017 to dampen depreciation pressure lets the PBoC lean against the market. Their regressions on daily data from December 2015 to December 2020 explain about three quarters of the daily change in the fixing (adjusted R² 0.77), which makes the study strong evidence of how the fixing is set. Its limits are that the sample ends in 2020 and that the size of the countercyclical factor is not published. In the trading window the fixing sat 400 to 500 pips weaker than market estimates reported in the press (team records). This report reads the gap as the same mechanism used against appreciation: the PBoC was holding back the yuan's rise rather than reversing it. The paper documents the factor only against depreciation, so this reading is the report's inference. The theory supported two readings. The direction of the managed rate pointed to a stronger yuan, which justified buying the required CNH early. The PBoC's control of the pace meant there was no reason to hurry, because it could slow the rise at any fixing. The team acted on the first reading and used the second only to rule out speculating above its buy zone. The second reading proved right within the window: the fixing moved by only 17 pips, and the early purchase cost USD 222 (Section 1.1).

The third theory was expectations and surprise. Exchange rates should move on the part of a release that markets did not expect, not on the release itself. The team applied this as a rule that no position was opened in the 30 minutes before a major release or in the 15 minutes after it, and that a position was reviewed only after the result had been compared with the dated consensus. Applying the theory also required knowing what prices already assumed when a position was opened. When KN-004 was bought on 3 December, a Fed rise on 9 December was about 99% priced that day (CME Group 2026), and press reports put the probability of a Bank of Japan rise in December at 59% to 93% (trade log, team records). Neither decision could move the yen much if it happened as expected. Intervention by Japan's Ministry of Finance was not priced, although the ministry had bought yen four times in 2026, so the position's payoff was asymmetric: at most a small loss, limited by the stop, if nothing happened, and a gain of about USD 614 at the second target, 1.8 times the risk, and more if Japan intervened (trade log). The strategy took speculative views only on risks of this kind. The theory helped in two ways: the waiting rule kept the team out of the minutes around releases, which avoided buying the euro at its spike on 4 December, and the pricing check gave KN-004 its basis. It failed in one: the team's release plan assumed that one number, the payroll headline, would carry the surprise, and the US employment report of 4 December was mixed (Section 2.1).

These theories gave direction, but none of them gives a reliable forecast over five sessions. Ca' Zorzi and Rubaszek (2020) find that a model based on purchasing power parity (PPP) beats a random-walk forecast for ten advanced-economy currencies against the US dollar, including the euro and the yen, using monthly data from 1975 to 2017. Their calibrated model, however, expects only one tenth of the adjustment towards PPP within six months, so over a week the predicted move is close to zero. Eichenbaum, Johannsen and Rebelo (2021) reach the same conclusion from a different direction: in inflation-targeting countries the real exchange rate predicts the nominal rate at horizons longer than two years, while the shorter horizons are left to an earlier literature that finds little predictability, and under China's quasi-fixed regime the adjustment comes through inflation, not the exchange rate. Both studies are peer-reviewed and use long samples, but neither tests horizons as short as the trading window. Together they mean that the team's directional views were best treated as hypotheses to be tested with small positions, not as forecasts that justified large ones.

The team therefore built its risk management on the rules of Section 1.2 rather than on forecast confidence, and a view that a currency would weaken meant staying in US dollars, never selling a required purchase. The scale of these rules matters. The USD 10,000 cap on any one view equals 0.2% of the USD 5,000,000 account. KN-004, the largest speculative position, used 0.93% of the account, and its stop (a daily close below JPY/USD 0.006173, about 162 yen per dollar) put USD 338 at risk, less than 0.01% of the account (trade log, team records). At that scale a wrong view could not threaten the corporation's capital, but a right view could earn little: KN-004 was up USD 164 at the close (Section 2.3). The sizes match views treated as hypotheses rather than forecasts. These rules are the yardstick against which Section 2 judges each decision.

### 1.4 The process in practice

The trade logs show that TA was used more to set exits and to refuse entries than to trigger them. Of the five speculative orders, only PN-001 entered inside a TA zone, and it had no view card. KN-004 and KN-009 were entries timed on events and recorded as exceptions to the zone rule, but their targets came from TA: Fibonacci levels for KN-004 and the resistance zone at 1.0872 to 1.0888 for KN-009, where KN-010 closed it. KN-005 sold at the market because the exit zone was about 2% away. Of the required purchases, only the first two euro tickets were bought inside a zone, because the rule for required purchases did not wait for one (trade logs, team records). TA therefore worked as designed in setting targets, while the forecasts and the events, not the zones, decided when most positions opened. This weakens the claim that the zones improved entry prices, and Section 2.3 tests it against the fills.

The checks also worked as filters. On 7 December the member's check refused the app's yuan entry at 10:25 ICT, because it rested on a stale price and the live price was already at its stop, and the yen and euro checks at 15:42 and 16:07 ICT found no valid zone, so no order was placed (team records). All 16 platform fills reconcile with the members' trade logs. The checks also recorded human departures from the rules rather than hiding them. PN-001 was bought without a view card and was later closed under the card rule as KN-005, and KN-009 was placed at EUR 50,000 against the EUR 10,000 registered in advance. The cost of the process was speed. The checks refused three entries on 7 December and, together with small position sizes, kept losses small, but they also slowed entries, so fewer speculative positions were opened. A second limit is that Claude's news checks often relied on secondary reports, so official sources had to confirm them before they were used.

### 1.5 The primary task: buying the required currencies at the lowest cost

The primary task was a hedging problem with a timing choice. Corporation 5 knew the amounts it needed, so buying them removed the currency risk on those payments. The open question was when to buy. Buying a currency early locks in today's price; waiting is a bet that the price will improve, which is a forecast. Adam, Fernando and Salas (2017) call this practice selective hedging, meaning that managers build their market views into a hedging programme. In a ten-year sample of North American gold-mining firms they find that selective hedging is no more common among firms believed to have an information advantage, and more common among financially constrained firms. The study is peer-reviewed and directly addresses the timing question, but it concerns commodity hedging, not currency payments, so it supports the principle rather than the size of any effect for Corporation 5.

The team therefore let the view cards decide the timing, and treated that timing as a view to be judged. It bought the yen and the yuan early, on 2 December, because their cards expected both currencies to strengthen, and a stronger currency raises the US dollar cost of a later purchase. It spread the euro purchase between 2 and 4 December, because its card expected the euro to weaken, which would make later purchases cheaper. Table 1.1 shows the result.

**Table 1.1** Required purchases: cost and value on 8 December 2026

| Currency | Tickets (dates, ICT) | Amount | Cost (USD) | Fees (USD) | Value at 09:04 ICT, 8 Dec (USD) | Change before fees (USD) |
|---|---|---|---|---|---|---|
| EUR (reserve) | 5 (2 to 4 Dec) | 250,000 | 271,151.00 | 50 | 271,670.00 | +519.00 |
| CNH (supplier) | 2 (2 Dec) | 1,000,000 | 150,082.00 | 20 | 149,860.00 | −222.00 |
| JPY (lease) | 4 (2 Dec) | 50,000,000 | 309,849.75 | 40 | 312,000.00 | +2,150.25 |
| Total | 11 | | 731,082.75 | 110 | 733,530.00 | +2,447.25 |

Source: StockTrak transaction history (team records), computed with `output/tools/report_tables.py`; values at the StockTrak quotes of 09:03 to 09:04 ICT on 8 December (EUR/USD 1.08668, CNH/USD 0.14986, JPY/USD 0.00624). The yen value carries a rounding margin of about USD 250 because the platform shows the JPY/USD rate to five decimal places. Fees assume USD 10 per ticket.

Table 1.1 measures cost against the obvious alternative: buying everything at the end of the window. On that measure, early buying lowered the cost of the yen by about USD 2,150 and of the euro reserve by about USD 519, and raised the cost of the yuan by about USD 222. The net saving of about USD 2,447 before fees, or USD 2,337 after USD 110 of fees, is the main source of the account's gain. The yen result confirms that the yen card was right in direction. The yuan result shows the PBoC's brake at work: the yuan was expected to strengthen, but the fixing held it close to the purchase level, so the early purchase cost a little. The euro result came despite a wrong card: the euro was expected to weaken but rose, so every purchase made before the end of the window still beat the end price, although the last three tickets were bought just after the US employment report (Section 2.3). A second comparator tests the decision to spread the euro itself. Buying the whole reserve at the first fill on 2 December (EUR/USD 1.08542) would have cost USD 271,355.00 against the USD 271,151.00 paid, so spreading saved USD 204.00 (computed from the transaction history). The measure has limits. It compares with one end-of-window price, uses a quote rounded to five decimals for the yen, and cannot show what the payments would cost on their actual due dates, which the case does not give. The local constraints, those set for Corporation 5 itself, also shaped cost. The case's deal limits (EUR 10,000 to 50,000, CNY 100,000 to 500,000 and JPY 5,000,000 to 15,000,000 per ticket) forced the requirements into 11 tickets, which cost USD 110 in fees if the USD 10 charge applies. Eleven is the minimum the limits allow (5 for EUR 250,000, 2 for CNY 1,000,000 and 4 for JPY 50,000,000), so the fees could not have been lower. The single shared account meant that members posted each order in the team chat before placing it, so that orders did not conflict (team records). The minimum euro reserve was USD 250,000; the team converted USD 271,151, about USD 21,151 more than required, because the last ticket was EUR 50,000 instead of the planned EUR 35,000. The larger ticket added no fee, because five tickets were needed either way, but it raised the amount exposed to the euro's move; the euro rose, so the extra purchase happened to lower the cost rather than raise it.

### 1.6 Adjustments during the window

The strategy changed three times, and each change followed new information rather than a loss. First, on 4 December the team brought forward the remaining euro reserve purchases after the US employment report, because the weak payrolls figure raised the risk that the euro would rise further (Section 2). Second, on 7 December the yuan card was marked as weakened after the fixing came in about 410 pips weaker than the market estimate, as reported in the press (team records), so the team added no speculative yuan. Third, on 7 December at 16:05 ICT the euro card was revised to a short-lived view that the euro would strengthen, after a second day of dollar weakness. This led to a test trade registered in advance, KN-009 and KN-010. One rule was also dropped: on 7 December the team removed its time stop at 11:45 ICT on 8 December, because the time stop was the team's own rule and open positions would be valued at the close rather than forced to close (decisions log, 7 December; team records).

Section 1 therefore answers its opening question: Corporation 5 should buy the yen and the yuan early, spread the euro, take small views only on risks the market had not priced, and otherwise hold US dollars. These rules and adjustments are the standard against which the next section judges the team's decisions around the window's main event.

## 2 Trading Performance Evaluation

### 2.1 The event: the US employment report of 4 December 2026

The event analysed is the US employment report for November, released at 8:30 a.m. Eastern time on Friday 4 December 2026, which was 20:30 ICT. It was chosen because it was the window's main scheduled US release, it had a consensus forecast dated before the release, and the team made decisions both before and after it. Total non-farm payrolls fell by 6,000 (Bureau of Labor Statistics 2026). The consensus had expected a rise of about 90,000 (as recorded in the team's forecast of 4 December from FXStreet; Reuters reported the same median), within a range of about 80,000 to 92,000 across surveys [Citation Needed: Reuters report of 4 December, retrieval R1]. The headline therefore missed by about 96,000 jobs and was negative where a gain was expected. The rest of the report was mixed. The unemployment rate was 4.0%, below the 4.1% expected, average hourly earnings rose 0.2% against an expected 0.3%, and payrolls for September and October were revised down by a combined 78,000 (Bureau of Labor Statistics 2026). The fall in unemployment came with a smaller labour force (down 178,000) and a participation rate of 61.8%, which suggests that fewer people were looking for work rather than that more people found it (Bureau of Labor Statistics 2026). Three of the four main measures were therefore weak and one was strong. The team's plan for the release, written that morning, had rows for a strong, an in-line and a weak result, each keyed to the headline, but no row for a mixed one (team records, 4 December forecast).

### 2.2 How the surprise reached the currencies

The surprise moved the currencies through expectations of Fed policy, and it changed those expectations only a little. Before the release the market already expected the Fed to raise its rate on 9 December; the minutes of the October meeting record that market pricing assigned high probabilities to a rise by the year end and two more by the summer of 2027 (Board of Governors of the Federal Reserve System 2026b). Fed funds futures implied a 100% probability of a rise of at least 25 basis points on 1 December and still did so on 7 and 8 December (CME Group 2026). What changed between 1 and 7 December, a window that contains the release and the ISM report of 3 December, was the chance of a larger move: the probability of a 50 basis point rise fell from 10.4% to 6.4%. Expectations for 2027 also eased slightly. The probability-weighted expected policy rate for the March 2027 meeting fell by about 1.5 basis points between 1 and 7 December, after rising by about 28 basis points between 6 November and 1 December (computed from CME Group 2026). Treasury yields moved further: the two-year yield fell 7 basis points, from 4.86% to 4.79%, between the closes of 3 and 4 December (US Department of the Treasury 2026). By 8 December most of the small fall in the expected path had reversed (CME Group 2026). The release therefore trimmed the most aggressive outcomes for Fed policy rather than changing the expected path.

The currencies reacted at once, and then differently from one another. Levels below come from the platform's quotes where it recorded them, and the timing within the evening from TradingView's 15-minute bars, a different price feed. On the platform EUR/USD rose from about 1.0800 before the release (an approximate level) to 1.08434 at 20:45 ICT (Figure 2.1), a gain of about 0.4%, and closed the session at 1.08275, about 0.25% above its level before the release (team records). The euro's 15-minute bars show that the whole rise came in the release bar itself, which reached about 1.0860 before falling back (TradingView 15-minute bars, ICE indicative data, team records). The yen moved the same way: JPY/USD rose from about 0.006208 (USD/JPY 161.1) before the release to about 0.006226 (USD/JPY 160.6) in the same bar, a gain of about 0.3%, and the platform's close of 160.72 left the yen about 0.2% stronger than before the release (Figure 2.1). The yuan was held by the fixing, which changed by only two pips between 3 and 4 December (6.7052 to 6.7050; China Foreign Exchange Trade System 2026).

**Figure 2.1** Both the euro and the yen jumped at the 20:30 ICT release; the euro gave back part of its gain and the yen kept most of it (EUR/USD and JPY/USD, 15-minute bars, 4 December 2026) [Insert `output/tools/figures/fig2_1_payrolls_15m.png`]

![](../output/tools/figures/fig2_1_payrolls_15m.png)

*Source: TradingView 15-minute bars, ICE indicative data, chart axis in UTC (snapshots by member KN, 22:06 to 22:07 ICT 8 December 2026, team records); fills from the StockTrak transaction history; KN-004 entry from the trade log.*

Both currencies rose at the release, but only the yen kept most of its gain. The euro had fallen for seven sessions as the Fed's expected path rose [Citation Needed: Reuters report of 4 December, retrieval R1], so a release that trimmed that path gave it room to recover, yet more than a third of its rise had reversed by the close. The yen's rise fits the rate-gap channel of the carry trade: the two-year US yield fell 7 basis points that day, which narrowed the US-Japan rate gap. Two national forces that the release did not change are consistent with the yen holding its gain: the threat of further intervention near 160, after Japan bought about JPY 15.4 trillion of yen between 30 July and 3 August 2026 (Ministry of Finance Japan 2026), which limited the yen's downside, and the Bank of Japan's stated intention to keep raising its rate (Ueda 2026). The bars show what happened, not why, so this explanation is the report's inference. Other events could also have moved the currencies in the same days. The ISM services index for November, released on 3 December, beat expectations (55.8 against about 54.5), which favoured the dollar, and Japan's finance minister held a call with the US Treasury Secretary on 3 December (team records, 4 December forecast) [Citation Needed: ISM release and MoF readout, retrievals R3 and R4]. Both came a day before the release. Both moves began in the 20:30 ICT bar, so the rise of both currencies within 15 minutes is attributed to the release. What happened to them afterwards cannot be attributed so cleanly, because the intervention threat and the BoJ's path were present before, during and after the release.

Stavrakeva and Tang (2026) support this reading. Using data on nine advanced-economy currencies against the US dollar from 2001 to 2020, they find that surprises in macroeconomic releases explain 65% of the variation in quarterly exchange rates and 73% for EUR/USD, and that much of the effect comes through the response to past news, not only on the day. Their evidence is strong, because it covers twenty years and uses surveyed expectations, but it is measured at monthly and quarterly frequencies, so it supports the direction of the euro's response and its continuation over the following days rather than the size of the move within one evening. The euro's second day of strength on 7 December is consistent with their finding that currencies continue to respond to news after the release.

The three currencies therefore show the interlinkage the strategy was built on. The global force, the Fed's expected path, reached the euro and the yen within minutes. National policy then shaped what lasted: the yen, supported by Japan's intervention threat and the BoJ's stated path, kept most of its gain, while the euro gave back more than a third of its rise, and the PBoC's fixing kept the yuan almost still. The local decision for Corporation 5 followed from that ranking: the euro purchases were the ones exposed to the release, while the yen and yuan, bought early, were not.

### 2.3 The team's decisions and their effect in US dollars

The release drove two decisions: completing the euro reserve that evening and holding the speculative yen position KN-004. Table 2.1 lists them with the later euro test, an after-effect of the event, and PN-001, a position closed before the release that serves as a comparison.

**Table 2.1** Decisions around the event and speculative results (before fees)

| ID | Timing | Date and time (ICT) | Trade | Rate | Result (USD) |
|---|---|---|---|---|---|
| KN-006 to KN-008 | After the release | 4 Dec, 20:49 to 20:51 | Buy EUR 150,000 (required reserve) | 1.08411, 1.08418, 1.08404 | −204.00 at the 4 Dec close (1.08275) |
| PN-001 / KN-005 | Before the release | 3 Dec, 07:42 / 20:54 | Buy, then sell EUR 50,000 | 1.08376 / 1.08138 | −119.00 |
| KN-009 / KN-010 | Two sessions after | 7 Dec, 17:21 / 19:28 | Buy, then sell EUR 50,000 (test registered in advance) | 1.08542 / 1.08712 | +85.00 |
| KN-004 | Held through the release | 3 Dec, 09:24; open at the close | Buy JPY 7,500,000 | 0.0062181 | +164.32 at 09:04 ICT, 8 Dec (open) |

Source: StockTrak transaction history and positions screens (team records), computed with `output/tools/report_tables.py`.

The event produced one costly decision, one decision that followed the rules, and one gain that came later. The costly decision was buying the last three reserve tickets 19 to 21 minutes after the release, after the euro's spike to about 1.0860 had already partly reversed, but near the top of the range in which the euro then traded for the rest of the evening (Figure 2.1). By the close the euro had fallen back to 1.08275, so the three tickets showed a paper loss of USD 204.00 against the closing price. The rules allowed the purchase, because it came after the 15-minute wait, but the plan had no row for a mixed result, and the team chose the weak-result row from the euro's price rather than from the full report (team records, 5 December review). Buying two tickets that evening and the last on Monday, as the in-line row set out, would have avoided buying all three in the minutes after the spike. The loss is small, about 0.13% of the USD 162,616.50 paid for the three tickets, and it is a paper loss on a required holding that was never sold.

The decision that followed the rules was holding KN-004. The release strengthened the yen and moved the position from a small paper loss (about USD 76 at 0.006208 before the release) to a small gain (about USD 30 at 0.006222 after it, at TradingView prices; Figure 2.1), the yen card's conditions still held, and the stop (a daily close above 162 yen per dollar) was not reached. By 09:04 ICT on 8 December the position was up USD 164.32, about half of the USD 338 at risk to its stop. The later gain came from the euro test. After a second day of dollar weakness, the team revised its euro card and registered a small test in advance, then bought and sold EUR 50,000 for a gain of USD 85.00. The test broke two of the team's rules: it was placed at EUR 50,000 against the EUR 10,000 registered, and its reward-to-risk ratio was 0.87 against the minimum of 1.5, because no valid zone existed (trade log). The gain does not excuse either breach.

The speculative positions that were closed lost USD 34 in total before fees. The loss came entirely from PN-001, bought on 3 December without a view card, which was closed under the card rule for a loss of USD 119.00. The euro test, made with a card but outside two rules, gained USD 85.00. The same fills test the zones (Section 1.4). The only speculative entry made inside a zone, PN-001, lost USD 119.00, while the two entries made as exceptions to the zone rule gained (KN-004, USD 164.32 open; KN-009, USD 85.00). Three trades cannot show that the zones worsened entries, but they give no support to the claim that the zones improved them; the zones' measurable contribution was the exit levels, such as the resistance zone at which KN-010 closed.

The parts reconcile with the reported result. Cash at the close was USD 4,222,087.57: the starting USD 5,000,000 less USD 731,082.75 of required purchases, USD 46,635.68 for KN-004, USD 160 of fees and the USD 34 speculative loss. The holdings were valued at USD 779,947.93 in the 13:35 ICT screenshot, which gives USD 5,002,035.50 (team records). The holdings were worth USD 780,330.00 at the 09:04 ICT quotes used in Tables 1.1 and 2.1, so USD 382.07 of the gain shown in those tables was lost to repricing between 09:04 and 13:35. The result therefore depends on the valuation time, which is why the report states it. Against the simplest benchmark, holding the whole USD 5,000,000 in cash for no return, the account gained USD 2,035.50 (0.04%). It also ranked first of the eight teams shown on the platform leaderboard (Appendix B), but both margins are small against the size of the account.

### 2.4 Lessons learned

The first lesson is that a release needs a plan for a mixed result, and a required purchase should not be completed in the first minutes after a release. The team's plan was written before the release and was followed, but it keyed every row to the headline number. Gürkaynak, Kısacıkoğlu and Wright (2020) show why that is not enough: a US employment report contains payrolls, unemployment, earnings and about 40 pages of other data, and when the unsurveyed parts are modelled as a single hidden factor, news explains nearly all the movement in US yields in the minutes around releases. The study is published in a leading journal and uses high-frequency data, but it covers interest rates only, not currencies, so its application to EUR/USD is this report's inference. The fix for Corporation 5 is a plan row for mixed results, and a rule that required purchases are completed before a major release or spread over the next session, never placed in the first minutes after it.

The second lesson is that a surprise reaches a currency within minutes through the expected policy path, and that national policy decides how much of the move lasts. The payrolls miss was large, but it removed only the tail of the Fed's expected path; even so, the euro rose about 0.4% and the yen about 0.3% within 15 minutes; by the close the euro had given back more than a third of its rise, while the yen kept most of its gain. Andersen et al. (2003), using five-minute data from 1992 to 1998, find that exchange rates jump quickly on announcement surprises and that bad news moves them more than good news. The quick rise of both currencies after a weak report fits that pattern. The study is foundational but old and predates the euro, so it is used here for the mechanism, not for the size of the effect. The speed matters for execution. The euro's rise had happened within the 15 minutes the team's rule required it to wait, so every order placed after the wait bought after the move, and more than a third of the rise had reversed by the close. The rule still did part of its job: buying the three tickets at the spike's high of about 1.0860 would have cost about USD 284 more than the actual fills (computed from the fills and Figure 2.1). The currency market therefore priced the release faster than a trader could react to its headline. A view could still pay in the slower drift over the following days, which Stavrakeva and Tang (2026) document and which the euro test KN-009 captured. The action that follows is to check the change in the futures-implied path, which the FedWatch tool shows within minutes, before acting on a headline surprise, and to size any reaction to that change rather than to the headline. The limit of the lesson is that it rests on one release in one window.

The third lesson is "no forecast, no trade". The one position opened without a view card lost USD 119, while the test registered in advance with a card two sessions after the release gained USD 85. Two trades illustrate the rule rather than test it. The checks that enforced this rule also slowed the team's entries, so the team traded less than the lecturer's request for "as many transactions as possible" implied (lecturer's announcement on Canvas, 2 December 2026). The team met the minimum of 15 transactions with 16, but 11 of them were made to meet the corporation's requirements and only three opened a short-term view.

These lessons answer the report's questions, which the conclusion sets out in order.

## 3 Conclusion

The team's trading-week forecasts, which built on Assessment 2 through the view cards, shaped every decision except PN-001: they set which currencies to buy early, which to spread and where to stay in US dollars, and the rules built on them kept speculative risk small. The required purchases were completed by 4 December, and early buying lowered their cost by about USD 2,447 before fees against the 8 December price. The US employment report of 4 December showed that a surprise reaches a currency within minutes through the expected policy path and that national policy decides how much of the move lasts: a large miss that changed little in that path produced quick rises of about 0.3% to 0.4% in the euro and the yen, of which only the yen's largely lasted; it also showed that the team's release plan needed a row for mixed results. The account's 0.04% return came from timing the corporation's required purchases on those forecasts, which is selective hedging and therefore itself a view, not from the speculative positions, which lost USD 34 before fees. Speculative views were taken only where the market had not priced a risk, and were sized so that a wrong view could not threaten the corporation's capital. The global dollar trend reached the euro directly, while national policy in Japan and China decided how much of it the yen kept and how far it reached the yuan, and that ranking set Corporation 5's local choice of what to buy early. These conclusions cannot be generalised far: five sessions gave one observation of each type of decision, so the results illustrate the strategy rather than test it.

## References

Adam TR, Fernando CS and Salas JM (2017) 'Why do firms engage in selective hedging? Evidence from the gold mining industry', *Journal of Banking and Finance*, 77:269–282, doi:10.1016/j.jbankfin.2015.05.006.

Andersen TG, Bollerslev T, Diebold FX and Vega C (2003) 'Micro effects of macro announcements: real-time price discovery in foreign exchange', *American Economic Review*, 93(1):38–62, doi:10.1257/000282803321455151 [confirm on the AER page; JSTOR stable 3132161].

Anthropic (2026) *Claude Code* [generative AI tool], Anthropic, accessed 8 December 2026. https://claude.ai/code [confirm the form against RMIT Easy Cite]

Board of Governors of the Federal Reserve System (2026a) *H.10 foreign exchange rates: nominal broad dollar index*, Data Download Program, Board of Governors of the Federal Reserve System website, accessed 8 December 2026, https://www.federalreserve.gov/releases/h10/

Board of Governors of the Federal Reserve System (2026b) *Minutes of the Federal Open Market Committee, October 27–28, 2026*, Board of Governors of the Federal Reserve System website, accessed 8 December 2026. https://www.federalreserve.gov/monetarypolicy/files/fomcminutes20261028.pdf

Bureau of Labor Statistics (2026) *The employment situation: November 2026*, news release USDL-26-1747, US Department of Labor, accessed 8 December 2026. https://www.dol.gov/newsroom/economicdata/empsit_12042026.pdf

Ca' Zorzi M and Rubaszek M (2020) 'Exchange rate forecasting on a napkin', *Journal of International Money and Finance*, 104:102168, doi:10.1016/j.jimonfin.2020.102168.

China Foreign Exchange Trade System (2026) *Central parity historical data*, China Foreign Exchange Trade System website, accessed 8 December 2026. https://www.chinamoney.com.cn/english/

CME Group (2026) *CME FedWatch tool*, CME Group website, accessed 8 December 2026. https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html

European Central Bank (2026) *Account of the monetary policy meeting of 28–29 October 2026*, European Central Bank website, accessed 8 December 2026. https://www.ecb.europa.eu/press/accounts/2026/html/ecb.mg261126~ccf28c8071.en.html [author to confirm the 2.50% deposit rate on the page]

Eichenbaum MS, Johannsen BK and Rebelo ST (2021) 'Monetary policy and the predictability of nominal exchange rates', *Review of Economic Studies*, 88(1):192–228, doi:10.1093/restud/rdaa024.

Gürkaynak RS, Kısacıkoğlu B and Wright JH (2020) 'Missing events in event studies: identifying the effects of partially measured news surprises', *American Economic Review*, 110(12):3871–3912, doi:10.1257/aer.20181470.

Jermann UJ, Wei B and Yue VZ (2022) 'The two-pillar policy for the RMB', *Journal of Finance*, 77(6):3093–3140, doi:10.1111/jofi.13178.

Ministry of Finance Japan (2026) *Foreign exchange intervention operations*, Ministry of Finance Japan website, accessed 8 December 2026. https://www.mof.go.jp/english/policy/international_policy/reference/feio/

People's Bank of China (2014) *Notice of the People's Bank of China on trading prices in interbank foreign exchange market and banks' exchange rate quotations*, People's Bank of China website, accessed 8 December 2026. https://www.pbc.gov.cn/english/130721/2025080815062373819/index.html

People's Bank of China (2015) *The PBC announcement on improving quotation of the central parity of RMB against US dollar*, People's Bank of China website, accessed 8 December 2026. https://www.pbc.gov.cn/english/130721/2025080815064585842/index.html

Stavrakeva V and Tang J (2026) 'A fundamental connection: exchange rates and macroeconomic expectations', *Review of Economics and Statistics*, 108(5):1332–1348, doi:10.1162/rest_a_01520.

Ueda K (2026) *Japan's economy and monetary policy* [speech], Bank of Japan, Nagoya, 30 November, accessed 8 December 2026. [URL NEEDED: boj.or.jp speech page]

US Department of the Treasury (2026) *Daily Treasury par yield curve rates*, US Department of the Treasury website, accessed 8 December 2026. https://home.treasury.gov/resource-center/data-chart-center/interest-rates

## Appendix A: Trade register

**Table A.1** All 16 transactions by trade ID, in time order

| ID | Date and time (ICT) | Purpose | Trade and rate | Forecast and reason | TA levels | Outcome (USD, before fees) |
|---|---|---|---|---|---|---|
| KN-001 | 2 Dec, 10:17 | Required: euro reserve, ticket 1 of 5 | Buy EUR 50,000 at EUR/USD 1.08542 | Team outlook expected a flat to weaker euro, so the reserve was bought in parts | Inside the buy zone 1.08245 to 1.10855 (Fibonacci 61.8%, EMA20) | Held as reserve |
| KN-002 | 2 Dec, 10:18 | Required: euro reserve, ticket 2 of 5 | Buy EUR 50,000 at 1.08527 | As KN-001 | Inside the same buy zone | Held as reserve |
| NN-001 | 2 Dec, 16:45 | Required: supplier payment, ticket 1 of 2 | Buy CNH 500,000 at CNH/USD 0.15008 (USD/CNH 6.6631) | Card nn-USDCNY-v1 expected a stronger yuan (managed appreciation, year-end exporter conversion), so buy early | None (required purchase); fill below the buy zone 6.67275 to 6.68805 | Held for payment |
| TT-001 to TT-004 | 2 Dec, 18:46 to 18:49 | Required: lease, tickets 1 to 4 of 4 | Buy JPY 15,000,000 three times and JPY 5,000,000 once at JPY/USD 0.00620 (USD/JPY about 161.3 to 161.4) | Team outlook expected a stronger yen; intervention risk high | None (required purchase) | Held for payment |
| KN-003 | 2 Dec, 19:25 | Required: supplier payment, ticket 2 of 2 | Buy CNH 500,000 at 0.15009 | Card KN-USDCNY-v1 expected a stronger yuan (exporter conversion; PBoC letting the fixing drift lower) | None (required purchase) | Held for payment |
| PN-001 | 3 Dec, 07:42 | Speculative | Buy EUR 50,000 at 1.08376 | No view card: the zone app's "EUR gets stronger" option, against the team outlook's "stay in USD" | Inside the buy zone 1.08245 to 1.10855; stop 1.0779; target 1.1123 | Closed by KN-005: −119.00 |
| KN-004 | 3 Dec, 09:24 | Speculative | Buy JPY 7,500,000 at JPY/USD 0.0062181 (half the deal limit) | Team outlook: intervention threat above 160 and an expected BoJ rise; intervention not priced (asymmetric payoff); event entry, an exception to the zone rule | No valid zone; stop a daily close below 0.006173 (about 162 yen per dollar); targets 0.006275 and 0.006300 (Fibonacci 38.2% and 50%) | Open at the close: +164.32 at 09:04 ICT, 8 Dec |
| KN-005 | 3 Dec, 20:54 | Speculative exit | Sell EUR 50,000 at 1.08138 | Card rule: the team outlook expected a weaker euro, so speculative euro held was sold | Exit zone 1.10297 to 1.11223 about 2% away, so sold at the market price | Closes PN-001: −119.00 |
| KN-006 | 4 Dec, 20:49 | Required: euro reserve, ticket 3 of 5 | Buy EUR 50,000 at 1.08411 | Payrolls −6,000 against +90,000 expected; the plan's weak-result row: buy the remaining reserve before the euro gets dearer | None (required purchase) | Held as reserve; −68.00 at the 4 Dec close |
| KN-007 | 4 Dec, 20:50 | Required: euro reserve, ticket 4 of 5 | Buy EUR 50,000 at 1.08418 | As KN-006 | None (required purchase) | Held as reserve; −71.50 at the 4 Dec close |
| KN-008 | 4 Dec, 20:51 | Required: euro reserve, ticket 5 of 5 | Buy EUR 50,000 at 1.08404 | As KN-006 | None (required purchase) | Held as reserve; −64.50 at the 4 Dec close |
| KN-009 | 7 Dec, 17:21 | Speculative test | Buy EUR 50,000 at 1.08542 (EUR 10,000 registered in advance) | Card KN-EURUSD-v2 (7 Dec, 16:05): a second day of dollar weakness after the payrolls report; test registered in advance | No valid zone (reward-to-risk 0.87); stop 1.0834; target 1.0872 (resistance 1.0872 to 1.0888) | Closed by KN-010 |
| KN-010 | 7 Dec, 19:28 | Speculative exit | Sell EUR 50,000 at 1.08712 | Exit registered in advance at the target | At the resistance zone, just under 1.0872 | Closes KN-009: +85.00 |

*Source: members' trade logs and StockTrak transaction history (team records). Times converted from New York time (+12 hours). IDs are the member's initials and a sequence number. Required purchases are held to the corporation's payment dates and were not sold; the losses shown for KN-006 to KN-008 are paper losses against the 4 December close of 1.08275 (total −204.00, Table 2.1).*

## Appendix B: Platform leaderboard

**Figure B.1** StockTrak leaderboard at 13:35 ICT, 8 December 2026: the team (Han01_Team5) ranked first of the eight teams shown [Insert `output/tools/figures/figB_1_leaderboard.png`]

![](../output/tools/figures/figB_1_leaderboard.png)

*Source: StockTrak rankings page (screenshot by member KN, 13:35 ICT 8 December 2026, team records), cropped to the ranking table. The platform kept revaluing open positions after trading ended at 12:00 ICT, so the values and the order depend on the time of the screenshot.*

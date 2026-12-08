# ASM3 research return, run 2 (8 December 2026)

Prepared 8 December 2026 (searches run 13:20 to about 15:30 ICT) for BAFI3182 Assessment 3, branch `report-build`. Save as `docs/ASM3_research_return_run2.md`.

**How to read this return**

- This is a research return, not report prose. Every finding is tagged with a source key `[KEY]`; the key is defined in "Sources evaluated" below.
- Time zones: ET = US Eastern (UTC-5 in December); GMT/UTC; JST = Japan (UTC+9); ICT = Vietnam (UTC+7). The payroll release was 08:30 ET = 13:30 GMT = 20:30 ICT, Friday 4 December 2026.
- **Read status.** Official releases marked "fetched" were opened (as a stored or live copy) and the figures taken from them. Journal articles were located and their bibliographic details confirmed, but in this run only the abstract or publisher summary was read. Each is marked **ABSTRACT ONLY**. Under the report-instructions rules (R32, R35) none of them may be evaluated or cited for a specific finding until the full text has been read; the open PDFs are listed at the end for download.
- Rank scheme (as the brief sets it): 1 = peer-reviewed journal or academic book; 2 = official statistics and central banks; 3 = IMF, BIS, OECD (central-bank and NBER working papers are shown as "3, WP" because they are not peer-reviewed); 4 = quality press (Reuters, Bloomberg, WSJ, Dow Jones). Market-news sites below quality press (Newsquawk, investingLive, FXStreet, Babypips, StockAnalysis) are marked **4-**: used only to locate or triangulate, never as sole support.
- Sources already held and listed in `sources/_index.md` (Cheung et al. 2019, BIS Bulletin 90, Daniel, Hodrick and Lu 2017, FED-H10, ECB-ACC and others) were not re-researched.

---

## 1. S2.Q1 (M). The BLS Employment Situation, November 2026

**Status: answered from the primary source; consensus triangulated; two small conflicts reported.**

### 1.1 What BLS reported (release USDL-26-1747, 08:30 ET Friday 4 December 2026) [BLS-EMP-NOV26]

| Measure | November 2026 | Prior | BLS table | Note |
|---|---|---|---|---|
| Total nonfarm payrolls, monthly change | -6,000 ("essentially unchanged") | Average +67,000 a month over the prior 12 months | Table B-1; Summary table B | Seasonally adjusted |
| Unemployment rate | 4.0% | 4.1% in October | Table A-1; Summary table A | Down 0.1 percentage point |
| Average hourly earnings, all private employees | USD 38.10 | USD 38.02 in October | Table B-3 | +8 cents, +0.2% m/m; +3.0% y/y |
| Average hourly earnings, production and nonsupervisory | USD 32.86 | n/a | Table B-8 | +8 cents, +0.2% m/m |
| Revision, September 2026 | +3,000 (from +60,000) | | Summary table B | -57,000 |
| Revision, October 2026 | +144,000 (from +165,000) | | Summary table B | -21,000 |
| Combined revision, September and October | -78,000 | | | |

Note on September: the September figure was first published as +29,000 in the September release [BLS-EMP-SEP26], raised to +60,000 in the October release, and cut to +3,000 now. The +60,000 to +3,000 step is the one that counts for this release.

Details reported by the press and still to be checked against BLS tables (see "Claims not verified"): private payrolls +6,000 and government -12,000 [FOX-NOV26, AP via BIZPAC]; civilian labour force down 178,000 and participation rate 61.8% (down 0.1 point) [CNBC via DIGG, IBT]. The press reading is that the unemployment rate fell because people left the labour force rather than because employment rose [NBC-NOV26, CNBC via DIGG]. If confirmed in Table A-1, this is the key fact that makes the release "mixed" in direction but soft in substance.

### 1.2 Consensus forecast (sources dated before 13:30 GMT on 4 December)

| Source (date) | Payrolls | Unemployment | Average hourly earnings |
|---|---|---|---|
| Axios preview, 30 Nov [AXIOS-PREV] | about +80,000 | 4.1% (hold) | n/a |
| ABC News, 3 Dec 12:14 ET [ABC-PREV] | +86,000 | n/a | n/a |
| Newsquawk preview, 4 Dec, before release [NQ-PREV] (4-) | +92,000 | n/a | n/a |
| Morningstar preview (date to confirm; before release) [MSTAR-PREV] | +90,000 | n/a | n/a |
| Reuters poll, reported in Reuters wire 4 Dec 17:15 ET [RTRS-FX-1204] | +90,000 | n/a | n/a |
| FactSet survey via AP/Boston Globe 4 Dec, before release [AP-PREV] | +90,000 | n/a | +3.0% y/y |
| Pound Sterling Live, 4 Dec 13:57 GMT [PSL-NFP] (4-) | +90,000 | 4.1% | +0.3% m/m; 3.0% y/y |

**Finding.** The Reuters poll median of +90,000 is the best single consensus figure; the range across surveys was +80,000 to +92,000 (Dow Jones/ABC +86,000). The headline surprise was therefore about -96,000 jobs against the Reuters median, a miss in sign as well as size. Unemployment beat consensus (4.0% against 4.1%); wages missed slightly on the month (+0.2% against +0.3%) and matched on the year (3.0%) [BLS-EMP-NOV26; PSL-NFP]. Three of the four measures were soft and one was strong, which is the "mixed release" the report analyses.

**Conflict to report.** One adviser note says September and October were revised "47K lower" [GREENLEAF], which conflicts with BLS (-78,000). Use the BLS figure. LSEG's +86,000 in one Fox Business passage appears to refer to private payrolls, not total [FOX-NOV26]; do not use it as the headline consensus.

### 1.3 Team records checked

Team records (payrolls about -6,000; consensus about +90,000; unemployment 4.0%; revisions about -78,000) all match BLS and the Reuters poll. No correction needed.

---

## 2. S2.Q4 (M). How exchange rates react to macroeconomic announcement surprises

**Status: located; ABSTRACT ONLY for every study. Pending full-text reading before any claim is cited.** No study was found that tests a release whose headline and unemployment rate point in opposite directions; the closest evidence is on non-headline content and on time variation (2.3).

### 2.1 Size and speed (foundational, age exception: base knowledge)

- **Andersen, Bollerslev, Diebold and Vega (2003)** [ABDV03], AER 93(1):38-62. Six years of real-time USD quotes against DEM, GBP, JPY, CHF and EUR with survey expectations. Abstract: announcement surprises produce jumps in the conditional mean of exchange rates, so high-frequency FX dynamics are linked to fundamentals; responses show timing and **sign effects, with bad news having a larger impact than good news**. Directly answers "speed" and "asymmetry" for EUR/USD and USD/JPY; data are 1992 to 1998, so it is theory, not current evidence. Open NBER version available.
- **Evans and Lyons (2008)** [EVANS08], JFE 88(1):26-50. Abstract: macro news accounts for more than 30% of daily price variance once indirect effects through order flow are counted; about two-thirds of the news effect on DM/USD passes through order flow, which is inconsistent with news being impounded in price instantly. Relevant to "drift": part of the adjustment happens through trading after the release, not in the first minute. DM/USD only; older than ten years (base knowledge).

### 2.2 Drift and the role of past news (within ten years)

- **Stavrakeva and Tang (2024, in press)** [STAV24], Review of Economics and Statistics, doi:10.1162/rest_a_01520. Abstract and author repository: macroeconomic news explains most monthly and quarterly exchange-rate variation, up to 91% of quarterly variation; the main channel is exchange rates **responding to past news**, which the authors say is inconsistent with uncovered interest parity under full-information rational expectations. Boston Fed summary of the working version: news explains 84% of quarterly variation in US recessions against 65% in normal times. This is the strongest recent evidence that a single release's effect can continue after the release day (drift). Limits: monthly and quarterly frequency, not intraday; volume and pages still to be confirmed.
- **Gerdrup, Hallerud and Maffei-Faccioli (2026)** [NB-MEMO26], Norges Bank Staff Memo 5/2026 (rank 3, WP; not peer-reviewed). Builds market-based CPI and policy surprise measures from daily windows for EURNOK and **USDEUR**. Current and on the right pair, but a staff memo; use only as support.

### 2.3 Asymmetry, state dependence and "mixed" releases

- **Gürkaynak, Kısacıkoğlu and Wright (2020)** [GKW20], AER 110(12):3871-3912. Abstract: macro releases are multi-dimensional; asset-price jumps reflect the headline surprise **and latent non-headline details** (for which no survey exists); one latent factor explains essentially all yield-curve variance in event windows. This is the best peer-reviewed support for the claim that a payroll release cannot be read from the headline alone: the unemployment rate, revisions and wages move prices too. Limit: the main results are for the yield curve; whether the paper reports FX must be checked in the full text.
- **Fatum, Hutchison and Wu (2012)** [FATUM12], Journal of the Japanese and International Economies 26(4):542-560, doi:10.1016/j.jjie.2012.08.004. Five-minute **JPY/USD**, 1999 to 2006 (Japan at zero rates). Tests whether responses differ by source country, business-cycle state, and good versus bad news. Older than ten years; useful for the yen leg only as base knowledge.
- **Laakkonen and Lanne (2009)** [LAAK09], Studies in Nonlinear Dynamics and Econometrics 14(1), doi:10.2202/1558-3708.1637. EUR/USD high-frequency **volatility**: news raises volatility more in good times than in bad times (abstract). About volatility, not direction; older than ten years.
- **Goldberg and Grisse (2013)** [GOLD13], Federal Reserve Bank of New York Staff Report 626 (rank 3, WP). 2000 to 2011 high-frequency data: responses of yields and exchange rates to payroll surprises **vary over time** with risk conditions and the policy rate; yields rise less on good news when risk is elevated (abstract). Supports "state dependence"; journal publication not found.

### 2.4 What this means for the question (for the report author to judge after reading)

- Expected size and speed: a payroll surprise moves EUR/USD and USD/JPY within minutes [ABDV03]; the observed EUR/USD move of +46 pips in the minutes after 13:30 GMT [PSL-NFP] is consistent with this.
- Expected asymmetry: bad US news should have a larger effect than good news [ABDV03]; the 4 December release was net bad (headline and wages) with one good component (unemployment).
- Mixed release: no study tests opposite-signed headline and unemployment directly. GKW20 is the defensible bridge: non-headline content carries its own price effect. State plainly in the report that direct evidence on opposite-signed components was not found.
- Counter-evidence to report: Evans and Lyons (2008) and Stavrakeva and Tang (2024) imply that part of the adjustment is gradual, so a same-day move understates the full effect; Goldberg and Grisse (2013) show effects are not stable across regimes, so any rule of thumb from older samples may not hold in December 2026.

---

## 3. S1.Q2 (M). Exchange-rate models against a random walk at short horizons

**Status: two newer peer-reviewed studies found; both ABSTRACT ONLY.** Already held: Cheung, Chinn, Garcia Pascual and Zhang (2019) [CHEUNG19].

| Key | Study | Horizon | Finding (abstract) | Confirms or challenges CHEUNG19 at days to weeks? |
|---|---|---|---|---|
| CAZORZI20 | Ca' Zorzi and Rubaszek (2020), JIMF 104 | Medium term (months to years) | A calibrated half-life PPP model (real rate reverts to its mean, half the gap closing in about three years, relative prices held fixed) beats the random walk; estimating the speed of reversion does worse | **Confirms** that structural models fail at short horizons; PPP helps only at longer horizons, and only when calibrated |
| EICHEN21 | Eichenbaum, Johannsen and Rebelo (2021), REStud 88(1):192-228 | More than two years | In inflation-targeting countries the real exchange rate predicts nominal exchange-rate changes at horizons longer than two years, in and out of sample; predictability rises with horizon | **Confirms** no short-horizon edge; predictability depends on the monetary regime (not managed currencies such as CNY) |
| MENKHOFF16 | Menkhoff, Sarno, Schmeling and Schrimpf (2016), JF 71(2):601-634 | Short (days to weeks) | Customer order flow from a large dealer is highly informative about future exchange rates and has economic value | **Challenges** the random-walk result at short horizons, but only for information a retail trader does not see |
| STAV24 | Stavrakeva and Tang (2024) | Monthly, quarterly | News explains most variation, partly via past news | Challenges the "disconnect" view; explanatory (in sample), not a forecasting test |

**Finding for the report.** Recent peer-reviewed work supports Cheung et al. (2019) at days to weeks: interest-differential, PPP and monetary models do not reliably beat a random walk at short horizons, and the models that do win work at horizons of years (CAZORZI20, EICHEN21). The documented short-horizon exceptions rely on private order-flow information (MENKHOFF16), which the team did not have on StockTrak. This supports treating a one-week directional view as a forecast with low expected accuracy. Age note: MENKHOFF16 is ten years old (2016), at the ceiling; no newer order-flow study was located in this run.

---

## 4. S2.Q3 (M). Why the dollar fell against the euro but not the yen

**Status: partly answered. Dated market facts found (rank 4 and 4-); primary CME FedWatch history not retrievable (pending).**

### 4.1 Fed pricing before and after the release

- Fed funds target range 3.75% to 4.00% since the 25 bp hike of 16 September 2026; held on 28 October 2026 by a 10-2 vote, with Cook and Hammack preferring a 25 bp hike [FOMC-OCT26; FOMC-SEP26]. FOMC meeting 8 to 9 December; decision 14:00 ET 9 December (02:00 ICT 10 December) [PSL-NFP].
- Before the release: CME FedWatch put a December hike near 98% on 27 November (as reported by 24/7 Wall St, cited in [KALSHI-4WM], 4-); MUFG said markets priced about three 25 bp hikes by June 2027 with December fully priced; Corpay said about 3.5 hikes by September 2027 [PSL-NFP].
- After the release: Reuters reported that CME FedWatch still showed a hike of at least 25 bp "completely priced in" for December and that expectations for more hikes in 2027 cooled slightly [RTRS-FX-1204]. Annex Wealth's Jacobsen said the report should remove the case for a 50 bp hike [RTRS-FX-1204]. A prediction market (Kalshi) showed 97% for a 25 bp hike at 14:00 UTC 4 December [KALSHI-4WM] (4-; not futures).
- Rates: the US 2-year yield fell 8 bp to 4.781% and the 10-year fell 8 bp to 4.995% after the release [FOREXLIVE-1204] (4-; confirm with Treasury daily yield curve).

**Reading (inference, to be tested in the report):** because the December hike was already fully priced, the surprise could only work through the 2027 path. A lower expected US path narrowed the dollar's rate advantage over the euro, consistent with EUR/USD rising.

### 4.2 Exchange-rate moves on 4 December

| Pair | Move | Source |
|---|---|---|
| EUR/USD | 1.0809 to 1.0855 in the minutes after 13:30 GMT | [PSL-NFP] (4-) |
| EUR/USD | 1.0834 at 17:15 ET, +0.16% on day; -0.8% on week; snapped a seven-day losing streak | [RTRS-FX-1204] |
| EUR/USD | NY session open 1.0806, high 1.0859, low 1.0800, close 1.0826/29 | [RTRS-JP-1204] |
| USD/JPY | 160.64 at 17:15 ET, -0.14%; still above 160 | [RTRS-FX-1204] |
| USD/JPY | NY session open 161.05, high 161.08, low 160.40, close 160.70/71 | [RTRS-JP-1204] |
| Dollar index (ICE DXY) | 104.86, -0.22%; earlier hit a 21-month high; sixth straight weekly gain | [RTRS-FX-1204] |

The team's platform figures (EUR/USD about 1.0800 to 1.0843; USD/JPY about 160.4 to 160.6) are inside these ranges. The yen did gain briefly (the dollar fell against every major within 15 minutes, per [BABYPIPS-WK], 4-) and then gave the gain back.

### 4.3 Yen-specific drivers in the same days

- **3 December, 23:00 JST (21:00 ICT):** Finance Minister Katayama held a virtual meeting with US Treasury Secretary Bessent [MOF-0312]. She said they agreed on close coordination and vigilance over FX; the US readout said they discussed the yen outlook and currency developments [EDGE-0312; RTRS-FX-1204]. Newsquawk judged the readouts to contain little new FX signal [NQ-CALL] (4-).
- Earlier that week USD/JPY broke above 160 on Tuesday 1 December (highest since the late-July joint intervention), closed 160.83, and Katayama repeated that Japan would take "decisive" action [PSL-YEN] (4-).
- **Intervention record in 2026 (official):** MoF bought yen for USD on 30 July (JPY 7,975.6 bn), 31 July (JPY 5,552.3 bn) and 3 August (JPY 1,871.4 bn), JPY 15,399.3 bn in July to September [MOF-FXI-3Q26]; the 31 July operation was conducted jointly with the US Treasury [MOF-STMT-0308]. A 30 April 2026 operation of JPY 6,278.7 bn was reported from MoF data [JIJI-0807] (confirm on the MoF 2Q page).
- **BoJ:** policy rate 1.25%; Governor Ueda's 30 November speech in Nagoya was read as signalling a hike to 1.50% at the 17 to 18 December meeting [DJ-UEDA]; a Reuters poll found 86% of economists expected the hike [IL-POLL] (4-, reporting Reuters). Reuters reported on 4 December that BoJ officials see price pressure intensifying in 2027, which could mean more hikes than markets expect [RTRS-FX-1204].
- **Timing of intervention:** analysts expected Tokyo to wait until after the 9 December Fed decision [SCMP-YEN] (headline only read; paywalled body).

**Reading (inference, competing explanations to weigh):** (1) the yen's own drivers were already priced before 13:30 GMT (BoJ hike expected, intervention threat), so USD/JPY had less room to fall on a US-only surprise; (2) if both the Fed (9 December) and the BoJ (18 December) hike by 25 bp the US-Japan rate gap is unchanged, so the release did little to the carry motive [BABYPIPS-1204; FXS-160] (both 4-, analysis only); (3) with intervention expected only after the Fed, the 160 "line" may have acted as a soft floor rather than a ceiling on the day. None of these is established by a rank 1 or 2 source; the report must present them as interpretation.

---

## 5. S2.Q2 (M). Other drivers, 3 to 7 December 2026

**Status: partly answered. ISM, US-Japan call and PBoC fixings to 4 December found; PBoC fixings for 7 and 8 December not found.**

| Date and time | Event | Fact | Source |
|---|---|---|---|
| Thu 3 Dec, 10:00 ET | ISM Services PMI, November | 55.8 (October 54.5; consensus 54.5); New Orders 61.9 (highest since December 2021); Employment 48.9 (contraction); Business Activity 59.4 | [ISM-SVC-NOV26]; consensus [TSTREET-ISM] (4-) |
| Thu 3 Dec | Dollar index | Rose to 105.10, highest since March 2025 | [PSL-NFP] (4-) |
| Thu 3 Dec, 23:00 JST | Katayama-Bessent virtual meeting | See 4.3 | [MOF-0312] |
| Mon 30 Nov | ECB, Lagarde ECON hearing | Euro-area HICP 4.0% in October (3.8% September); core 2.6%; "meeting-by-meeting", no pre-commitment; next staff projections 17 December | [ECB-LAG-1130] |
| 1 to 4 Dec | PBoC central parity (see table below) | Fixings set 400 to 500 pips weaker (higher USD/CNY) than the Reuters model estimate every day | [NQ-PBOC], [FXS-PBOC-1204] |
| Fri 4 Dec, 13:30 GMT | Canada jobs, same minute as US payrolls | +24,000; CAD the week's best performer | [BABYPIPS-WK] (4-) |

**PBoC USD/CNY central parity (onshore fixing, published 09:15 Beijing time = 08:15 ICT)**

| Date (see note) | Fixing | Model estimate | Gap (pips) | Gap direction |
|---|---|---|---|---|
| Mon 30 Nov | 6.7080 | 6.6601 | 479 | Weaker yuan than modelled |
| Tue 1 Dec | 6.7069 | 6.6574 | 495 | Weaker; still the strongest fixing since 11 July 2022 [IL-PBOC-0112] |
| Wed 2 Dec | 6.7079 | 6.6670 | 409 | Weaker |
| Thu 3 Dec | 6.7052 | 6.6606 | 446 | Weaker |
| Fri 4 Dec | 6.7050 | 6.6575 | 475 | Weaker; confirmed dated by FXStreet 4 Dec [FXS-PBOC-1204] |
| Mon 7 Dec | not found | | | Pending: CFETS |
| Tue 8 Dec | not found | | | Pending: CFETS |

Note: the dates for 30 November to 3 December are inferred from the "previous fixing" chain in Newsquawk headlines; only 4 December carries an explicit date. Confirm all against CFETS before use. On 4 December the ±2% band around 6.7050 ran from about 6.5709 to 6.8391.

**Reading.** The PBoC was leaning against **yuan appreciation** throughout the week: fixings edged stronger but far less than models implied, and stayed just above 6.70 [IL-PBOC-0412] (4-). For the CNY 1,000,000 supplier payment this matters: the trend was a stronger yuan (higher USD cost of CNY), slowed but not stopped by the fixing.

---

## 6. ES.Q1 and ES.Q2 (M). Broad dollar and policy, late October to early December 2026

**Status: broad dollar answered to 27 November; early-December value pending (H.10 release).**

### 6.1 Federal Reserve nominal broad dollar index (FRED DTWEXBGS, Jan 2006 = 100) [FRED-DTWEXBGS]

| Date | Value |
|---|---|
| 1 Oct 2026 | 121.7882 |
| 6 Oct 2026 (low of the window) | 120.8976 |
| 30 Oct 2026 | 121.6656 |
| 13 Nov 2026 | 122.6503 |
| 20 Nov 2026 | 123.5978 |
| 25 Nov 2026 (high of the window) | 124.1034 |
| 27 Nov 2026 (last value available on 7 Dec) | 123.9881 |

Change 30 October to 27 November: +1.91% (123.9881 / 121.6656 - 1, computed here). Almost all the rise came after 6 November (the strong October payrolls release). Values for 30 November to 4 December were not yet published when fetched; the next H.10 weekly release should add them. Press triangulation: the ICE dollar index (a different, euro-heavy index) reached 105.10 on 3 December and was up nearly 7% in 2026 [PSL-NFP; RTRS-FX-1204].

### 6.2 Policy actions and signals in the window

| Institution | Action or signal | Date | Source |
|---|---|---|---|
| Fed | Held 3.75% to 4.00% (10-2; two dissents for a hike) | 28 Oct | [FOMC-OCT26] |
| Fed | Previous move: +25 bp to 3.75% to 4.00% | 16 Sep | [FOMC-SEP26] |
| Fed | December hike fully priced; decision 9 Dec | 27 Nov to 4 Dec | [RTRS-FX-1204] |
| ECB | Rates held at the October meeting after +25 bp in June and September (deposit rate 2.00% to 2.50%, per Schnabel 30 Sep) | Oct; speech 30 Nov | [ECB-LAG-1130]; [ECB-SCHN-0930] |
| ECB | HICP 4.0% October; core 2.6%; data-dependent | 30 Nov | [ECB-LAG-1130] |
| BoJ | Policy rate 1.25% (raised September); Ueda signals December hike | 30 Nov | [DJ-UEDA] |
| Japan MoF | Record interventions July-August; Q3 data published 9 Nov; Katayama-Bessent call 3 Dec | 9 Nov; 3 Dec | [MOF-FXI-3Q26]; [MOF-0312] |
| PBoC | Fixings consistently weaker than model estimates; PBoC says it will keep the yuan "basically stable at a reasonable equilibrium level" | late Nov to 4 Dec | [NQ-PBOC] (4-); official statement pending |

Held already: ECB account of 28-29 October [ECB-ACC], FED-H10 to 20 November.

---

## 7. S1.Q3 (M). The PBoC fixing, the ±2% band, and the CNH-CNY link

**Status: official description found (2014 PBoC announcement); one peer-reviewed and one BIS study located (ABSTRACT ONLY).**

- **Official rule** [PBOC-2014]: from 17 March 2014 the interbank spot price of RMB against USD may move within ±2% of the central parity published each day by CFETS (widened from ±1%). Age exception: this is the rule in force; record "current consolidated rule". A current PBoC or CFETS page restating the rule should be fetched (pending: CFETS English site).
- **The counter-cyclical factor and the two-pillar rule** [JWY22]: Jermann, Wei and Yue (2022), JF 77(6):3093-3140. Abstract: the fixing follows a "two-pillar" policy balancing the previous close (market pillar) and stability against a currency basket (basket pillar); the paper extends the rule to include the discretionary counter-cyclical factor introduced in May 2017. Peer-reviewed and directly on point for "how analysts read the gap between the fixing and model estimates": the model estimate is the two-pillar prediction, and the gap is read as the discretionary factor.
- **CNH-CNY link** [FUNKE15]: Funke, Shu, Cheng and Eraslan (2015; authors to confirm on the PDF), BIS Working Paper 492 (rank 3). GARCH models of the onshore-offshore pricing differential; finds roles for fundamentals, global factors and internationalisation policy (abstract). Ten years old (2015), and a working paper; published journal version reportedly in JIMF (to be confirmed on retrieval).
- **Fixing and CNH** [CHEUNG17]: Cheung, Hui and Tsang (2017), BOFIT Discussion Paper 7/2017 (rank 3, WP): after the August 2015 reform, the deviation of the offshore rate (CNH) from the central parity and the US dollar index were the two significant determinants of the fixing (abstract).
- **Newer lead** [BAHAJ26]: Bahaj and Reis (January 2026), "The anatomy of a peg: lessons from China's parallel currencies", LSE working paper; CNH turnover about CNY 2 trillion a day by 2023 (abstract). Very current but not peer-reviewed.

**Reading for the report.** The weaker-than-model fixings of 30 November to 4 December (section 5) are the counter-cyclical factor at work in the appreciation direction: the PBoC slowed the yuan's rise rather than reversed it. Because the band is ±2% around the fixing, onshore CNY could still trade well below 6.70, and the offshore CNH that StockTrak uses is not bound by the band but is pulled toward onshore prices by arbitrage. State the CNH point as mechanism from FUNKE15 and JWY22 once read; do not cite news sites for it.

---

## 8. S1.Q5 (M). When early hedging lowers cost, and when timing becomes speculation

**Status: located; ABSTRACT ONLY. Peer-reviewed evidence is mostly from commodity hedgers; FX-specific evidence is thinner and weaker-ranked.**

- **Adam, Fernando and Salas (2017)** [ADAM17], Journal of Banking and Finance 77:269-282. Gold mining firms over ten years: selective hedging (adjusting hedge size or timing to a market view) is **not** more common in firms with an information advantage; it is more common in financially constrained firms, consistent with asset substitution rather than value creation (abstract). Counter-evidence to "timing adds value".
- **Brown, Crabb and Haushalter (2006)** [BROWN06], Journal of Business 79(6):2925-2949 (details from the publisher PDF header; confirm). Gold producers: economic gains from selective hedging are small, with no evidence of better operating or financial performance (abstract and front page). Older than ten years; base evidence.
- **Hecht and Lampenius (2023)** [HECHT23], Journal of Risk and Financial Management 16(8):359, doi:10.3390/jrfm16080359 (open access, MDPI). Firm-level FX exposure before and after hedging; risk-increasing FX positions are linked to prior benchmark losses, risk-reducing ones are not (abstract). FX-specific and recent; weaker journal.
- **Stulz (1996)** "Rethinking risk management" (cited inside ADAM17): selective hedging adds value only if the firm has a genuine information advantage and the financial strength to bear the timing risk. Not fetched in this run; add to retrieval list (age exception: base theory).

**Reading for the report.** For a known payment (CNY 1,000,000; JPY 50,000,000), buying the currency at once locks the cost and removes exposure; waiting for a "better" rate is a directional forecast, which section 3 shows has little expected edge at a one-week horizon, and which the hedging literature finds firms rarely exploit profitably (ADAM17, BROWN06). Early hedging "lowers cost" only in expectation if the forward premium or carry favours it, or if the firm holds information the market lacks. Counter-evidence to include: survey evidence that many firms do hedge selectively (cited in ADAM17), so the practice is common even if its value is doubtful.

---

## 9. S1.Q4 (S). Yen funding currency and intervention near round numbers

**Status: official 2026 data answered; peer-reviewed evidence on the 2022 and 2024 episodes not found (only working papers). Held already: BIS-B90, DANIEL17.**

- **Official record, 2026:** see 4.3 [MOF-FXI-3Q26; MOF-STMT-0308]. The 31 July 2026 joint US-Japan operation was the first coordinated yen-buying since 1998, per Dow Jones [DJ-FXI] (rank 4).
- **2022 and 2024 episodes:** amounts and dates should be taken from the MoF quarterly tables (pending; URLs in the retrieval list). A Reuters item notes the July 2024 intervention came with the yen near a 38-year low of about 161.96 [GULF-RTRS] (rank 4).
- **Research:** Fatum, Yamamoto and Chen (2023) [FATUM23], Hitotsubashi HIAS working paper: the large, infrequent 2022 BoJ interventions generated **trend** effects beyond the short term, a result the authors say is new (abstract; rank 3, WP; check for a journal version). No peer-reviewed study of the 2024 or 2026 episodes was found.
- **Round-number levels:** no peer-reviewed study testing whether intervention clusters at round numbers (160) was found. Press repeatedly describes 160 as a "line in the sand" [ROIC-1203] (4-); treat as market belief, not evidence.

---

## 10. S2.Q5 (S). More frequent trading and returns after costs

**Status: located.**

- **Barber and Odean (2000)** [BARBER00], JF 55(2):773-806. 66,465 US households, 1991 to 1996: the most active traders earned 11.4% a year against 17.9% for the market; overconfidence explains excessive trading (abstract). Age exception: base evidence; equities, not FX.
- **Hayley and Marsh (2016)** [HAYLEY16], JIMF 64:16-38. Retail FX traders on a leading platform: no evidence they learn to trade better; even very experienced traders consistently lose money (abstract). FX-specific; at the ten-year ceiling.
- **Heimer and Simsek (2019)** [HEIMER19], JFE 132(3):1-21, doi:10.1016/j.jfineco.2018.10.017. 2010 US leverage cap in retail FX reduced trading volume by 23% and cut high-leverage traders' losses by 40%, without changing brokers' relative bid-ask prices (abstract). Recent, FX-specific, causal design.
- **Counter-evidence:** Bonaparte and Cooper (2010), NBER working paper "Rationalizing trading frequency and returns" argue that the Barber and Odean pattern can be consistent with rational adjustment-cost models [BONAP10] (WP; not peer-reviewed; check for a journal version).

Note for the report: StockTrak is a simulation; the direct-cost channel applies only if the platform charges commissions or spreads. Confirm the platform's cost settings from the team's exports.

---

## 11. ES.Q4 (S). Transmission of US monetary policy to other currencies, and the yuan

**Status: located; ABSTRACT ONLY.**

- **Miranda-Agrippino and Rey (2020)** [MAR20], REStud 87(6):2754-2776, doi:10.1093/restud/rdaa019. US monetary tightening lowers a global risky-asset factor, deleverages global intermediaries and tightens foreign financial conditions; countries with floating exchange rates face similar financial spillovers (abstract). Open accepted version (CC-BY) on LBS repository.
- **Asia and China** [OER-SNEEZE]: Open Economies Review article (doi:10.1007/s11079-022-09695-1; authors and volume to be confirmed; ADB working paper version "When the United States and the People's Republic of China sneeze"). Monthly panel VAR, 2000 to 2020, 11 Asian economies, US shocks from Bu, Rogers and Wu (2021): a US tightening depreciates emerging Asian real exchange rates only marginally; advanced Asia shows no significant response; PRC shocks matter more for emerging Asian exchange rates (fetched text, front matter missing).
- **Managed currency:** no peer-reviewed study was found that isolates US policy transmission to the CNY level under the fixing regime. JWY22 (section 7) gives the mechanism: the basket pillar dampens the bilateral USD/CNY response to a broad dollar move. State this as a gap in the evidence.

---

## Sources evaluated

Accessed 8 December 2026 unless stated. "Stored copy" means the fetch tool returned a cached copy with the retrieval time shown.

| Key | Author or organisation, year, title | Journal or publisher; volume(issue):pages or table | URL or DOI | Rank | Access | Strengths and limits for this use |
|---|---|---|---|---|---|---|
| BLS-EMP-NOV26 | US Bureau of Labor Statistics (2026) *The Employment Situation: November 2026* (USDL-26-1747) | BLS; Summary tables A, B; Tables A-1, B-1, B-3, B-8 | https://www.bls.gov/news.release/archives/empsit_12042026.htm ; PDF https://www.dol.gov/newsroom/economicdata/empsit_12042026.pdf | 2 | Open (fetched, stored copy 7 Dec 12:02 UTC) | Primary source for every figure; preliminary data subject to revision on 8 January 2027 |
| BLS-EMP-SEP26 | BLS (2026) *The Employment Situation: September 2026* | BLS | https://www.bls.gov/news.release/pdf/empsit.pdf (archived) | 2 | Open (search extract) | Only used for the first September estimate (+29,000) |
| AXIOS-PREV | Axios (30 Nov 2026) November jobs preview | Axios | https://www.axios.com/2026/11/30/november-jobs-economic-data-preview | 4 | Open (snippet) | Dated before release; gives ~80,000; lower than other surveys |
| ABC-PREV | Zahn M (3 Dec 2026) 'Jobs report to provide snapshot of hiring as Fed weighs interest rate hike' | ABC News | https://abc7chicago.com/story/jobs-report-provide-snapshot-hiring-fed-weighs-interest-rate-hike/20113244/ | 4 | Open (snippet) | Dated 3 Dec 12:14; 86,000 |
| MSTAR-PREV | Morningstar (2026) 'November jobs report expected to show slower, steady hiring' | Morningstar | https://www.morningstar.com/economy/november-jobs-report-expected-show-slower-steady-hiring | 4 | Open (snippet) | 90,000; publication date not confirmed |
| NQ-PREV | Newsquawk (4 Dec 2026) 'PREVIEW: US November 2026 jobs data' | Newsquawk | https://www.newsquawk.com/headlines/preview-us-november-2026-jobs-data-is-due-on-4th-december-at-1330gmt0830est | 4- | Open (snippet) | 92,000; locator only |
| AP-PREV | Associated Press via Boston Globe (4 Dec 2026) | Boston Globe | https://www.bostonglobe.com/2026/12/04/business/jobs-report/ | 4 | Open (snippet) | FactSet 90,000; wages 3.0% y/y |
| RTRS-FX-1204 | Mikolajczak C (4 Dec 2026) 'Dollar drops after jobs report but still up for the week', Reuters | Kitco (Reuters wire), 17:15 ET | https://www.kitco.com/news/off-the-wire/2026-12-04/dollar-drops-after-jobs-report-still-week | 4 | Open (fetched, stored copy 8 Dec 00:25 UTC) | Best dated source for FX closes and post-release Fed pricing; no CNH data; no probability figures |
| RTRS-JP-1204 | Reuters Japan via Newsweek Japan (5 Dec 2026) NY market summary | Newsweek Japan | https://www.newsweekjapan.jp/articles/-/342340 | 4 | Open (snippet) | NY session OHLC for EUR/USD and USD/JPY; Japanese-language |
| PSL-NFP | Howes G (4 Dec 2026) US dollar, nonfarm payrolls | Pound Sterling Live, 13:57 GMT | https://www.poundsterlinglive.com/usd/23997-us-dollar-nonfarm-payrolls-november-pound-to-dollar-euro-fed | 4- | Open (fetched) | Minute-level EUR/USD move and consensus detail; also contains a conflicting 50 bp reference |
| PSL-YEN | Pound Sterling Live (3 Dec 2026) yen and intervention warnings | Pound Sterling Live | https://www.poundsterlinglive.com/yen/23990-japanese-yen-forecast-katayama-bessent-intervention-warnings-dollar-to-yen | 4- | Open (snippet) | USD/JPY above 160 on 1 Dec |
| FOX-NOV26 | Fox Business (4 Dec 2026) 'US economy unexpectedly shed 6,000 jobs in November' | Fox Business | https://foxbusiness.com/economy/us-jobs-report-november-2026 | 4 | Open (snippet) | Private and government split; ambiguous LSEG figure |
| NBC-NOV26 | NBC/AP (4 Dec 2026) 'U.S. hiring stalled in November' | NBC Miami | https://www.nbcmiami.com/news/national-international/jobs-report-november-2026-hiring-unemployment-rate/3896116/ | 4 | Open (snippet) | Unemployment fell as people left labour force |
| GREENLEAF | Greenleaf Trust (4 Dec 2026) November jobs note | Greenleaf Trust | https://greenleaftrust.com/news/november-jobs-job-growth-stalls-unemployment-falls/ | 4- | Open | Conflicting revision figure; do not use |
| KALSHI-4WM | FourWeekMBA (4 Dec 2026) Kalshi December Fed odds | FourWeekMBA | https://fourweekmba.com/ai-kalshi-puts-a-25bp-fed-hike-at-97-after-weak-jobs-data/ | 4- | Open (snippet) | Prediction market, not futures; relays 98% FedWatch figure for 27 Nov |
| FOREXLIVE-1204 | investingLive/ForexLive (4 Dec 2026) USD after jobs report | investingLive | https://investinglive.com/technical-analysis/the-usd-moves-lower-after-the-weaker-jobs-report-but-down-enough-to-hurt-the-greenbacks-bullish-bias/ | 4- | Open (snippet) | 2-year and 10-year yield moves; confirm with US Treasury |
| BABYPIPS-WK | Babypips (4 Dec 2026) weekly FX recap | Babypips | https://www.babypips.com/analysis/forex-weekly-recap-us-payrolls-canada-jobs-major-currencies-november-30-december-4-2026 | 4- | Open (snippet) | 15-minute cross-currency reaction; Canada jobs |
| BABYPIPS-1204 | Babypips (4 Dec 2026) Japan, US send warning as USD/JPY nears 160 | Babypips | https://www.babypips.com/news/headline-japan-us-send-warning-usd-jpy-nears-160-2026-12-04 | 4- | Open (snippet) | Rate-gap argument only |
| FXS-160 | FXStreet (13 Nov 2026) 'The Japanese yen's 160 line just got its third test of the year' | FXStreet | https://www.fxstreet.com/analysis/the-japanese-yens-160-line-just-got-its-third-test-of-the-year-202611131713 | 4- | Open (snippet) | Carry arithmetic; analysis only |
| FOMC-OCT26 | Board of Governors of the Federal Reserve System (2026) FOMC statement, 28 October 2026 | Federal Reserve | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm | 2 | Open (snippet) | Target range, vote, dissents |
| FOMC-SEP26 | Federal Reserve (2026) FOMC statement, 16 September 2026 | Federal Reserve | https://federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm | 2 | Open (snippet) | Last hike |
| FRED-DTWEXBGS | Board of Governors of the Federal Reserve System (2026) Nominal Broad U.S. Dollar Index (DTWEXBGS) | FRED, Federal Reserve Bank of St. Louis | https://fred.stlouisfed.org/series/DTWEXBGS | 2 | Open (fetched, stored copy 7 Dec 08:14 UTC) | Daily, trade-weighted, 26 currencies; ends 27 Nov at fetch |
| MOF-0312 | Ministry of Finance Japan (2026) Virtual meeting with US Treasury Secretary Bessent, 3 December | MoF | https://www.mof.go.jp/english/policy/international_policy/convention/bilateral_meetings_between_finance_ministers/20261203171450.html | 2 | Open (snippet) | Time of call; readout content via press |
| MOF-FXI-3Q26 | Ministry of Finance Japan (2026) *Foreign Exchange Intervention Operations (July-September 2026)*, 9 November | MoF | https://www.mof.go.jp/english/policy/international_policy/reference/feio/quarter/2026_3Qe.html | 2 | Open (snippet) | Daily amounts; no intervention rates |
| MOF-STMT-0308 | Katayama S (3 Aug 2026) Statement by the Minister of Finance | MoF | https://www.mof.go.jp/english/public_relations/statement/others/20260803073000.html | 2 | Open (snippet) | Confirms joint operation with US Treasury |
| JIJI-0807 | Jiji Press via Adnkronos (7 Aug 2026) April 30 intervention | Adnkronos | https://english.adnkronos.com/2026/08/07/japan-bought-record-6-27-t-yen-in-april-30-intervention-2/ | 4 | Open (snippet) | Confirm on MoF 2Q page |
| DJ-FXI | Fujikawa M (9 Nov 2026) 'Japan spent record $50 billion in single day to bolster yen', Dow Jones | Morningstar (Dow Jones) | https://www.morningstar.com/news/dow-jones/202611081345/japan-spent-record-50-billion-in-single-day-to-bolster-yen | 4 | Open (snippet) | First joint operation since 1998 |
| DJ-UEDA | Fujikawa M (30 Nov 2026) 'BOJ governor signals possible December rate hike', Dow Jones | Morningstar (Dow Jones) | https://www.morningstar.com/news/dow-jones/20261130223/boj-governor-signals-possible-december-rate-hike-update | 4 | Open (snippet) | BoJ rate 1.25%, meeting 17-18 Dec; BoJ speech text itself pending |
| IL-POLL | investingLive (Dec 2026) Reuters poll on BoJ | investingLive | https://investinglive.com/central-banks/boj-tipped-to-hike-to-1-50-in-december-its-first-three-hike-year-in-37-years/ | 4- | Open (snippet) | 86% of economists expect hike |
| EDGE-0312 | Reuters via The Edge Malaysia (3 Dec 2026) Katayama-Bessent | The Edge | https://theedgemalaysia.com/node/828436 | 4 | Open (snippet) | Readouts and context |
| NQ-CALL | Newsquawk (3 Dec 2026) snap analysis of call | Newsquawk | https://www.newsquawk.com/headlines/snap-analysis-us-treasury-secretary-and-japanese-finance-ministers-call | 4- | Open (snippet) | Interpretation only |
| ROIC-1203 | roic.ai (3 Dec 2026) Bessent-Katayama call | roic.ai | https://www.roic.ai/news/bessent-reaffirms-us-japan-alliance-in-call-with-katayama-as-yen-slides-past-160-12-03-2026 | 4- | Open (snippet) | Only source for 161.5 high and 160.23/163.86 intervention levels; unverified |
| SCMP-YEN | South China Morning Post (Dec 2026) 'Why Japan may wait before stepping in as yen weakens beyond key level' | SCMP | https://scmp.com/economy/global-economy/article/3376550/why-japan-may-wait-stepping-yen-weakens-beyond-key-level | 4 | Paywalled (headline only) | Intervention timing view |
| GULF-RTRS | Reuters via Gulf Times (Jan 2026) Katayama and Bessent on weak yen | Gulf Times | https://www.gulf-times.com/article/718513/business/japan-finance-minister-says-us-treasurys-bessent-shares-concerns-about-weak-yen | 4 | Open (snippet) | July 2024 reference level |
| ISM-SVC-NOV26 | Institute for Supply Management (3 Dec 2026) *November 2026 ISM Services PMI Report* | ISM | https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/services/november/ | 2 (primary survey) | Open (snippet) | Primary; private body, not official statistics |
| TSTREET-ISM | Versace C (3 Dec 2026) TheStreet Pro | TheStreet | https://pro.thestreet.com/portfolio/isms-november-service-pmi-data-sets-fed-rate-hike-tone | 4- | Open (snippet) | Consensus 54.5 |
| ECB-LAG-1130 | Lagarde C (30 Nov 2026) Hearing of the ECON Committee, European Parliament | ECB | https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.da.html | 2 | Open (fetched, stored copy 3 Dec) | HICP and stance; no rate levels or euro comment |
| ECB-SCHN-0930 | Schnabel I (30 Sep 2026) 'Monetary policy in a world of overlapping shocks' | ECB | https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp260930_1~7c6c120482.sv.html | 2 | Open (snippet) | Deposit rate path 2.0% to 2.5% |
| NQ-PBOC | Newsquawk (30 Nov to 4 Dec 2026) PBoC midpoint headlines | Newsquawk | e.g. https://www.newsquawk.com/headlines/pboc-sets-usdcny-midpoint-at-67050-vs-exp-66575-prev-67052 | 4- | Open | Fixing and estimate pairs; dates inferred |
| FXS-PBOC-1204 | FXStreet via TradingKey (4 Dec 2026) 'PBOC sets USD/CNY reference rate at 6.7050' | TradingKey | https://www.tradingkey.com/news/forex/262334350-fxstr | 4- | Open | Only explicitly dated fixing |
| IL-PBOC-0112 / IL-PBOC-0412 | investingLive (1 and 4 Dec 2026) PBoC fixing notes | investingLive | https://investinglive.com/forex/the-yuan-s-quiet-march-higher-continues-as-pboc-sets-strongest-fixing-since-july-2022/ ; https://investinglive.com/forex/pboc-sets-yuan-fixing-at-6-7050-but-the-line-in-the-sand-remains/ | 4- | Open | "Strongest since July 2022"; 6.70 threshold |
| PBOC-2014 | People's Bank of China (2014) Announcement on expanding the floating band of RMB trading prices against the US dollar | Gov.cn (PBoC announcement [2014] No. 5) | https://english.www.gov.cn/archive/ministrydocument/201403/07/content_WS5d15a76fc6d03ce67878fda3.html | 2 | Open (snippet) | Rule in force; old but current |
| ABDV03 | Andersen TG, Bollerslev T, Diebold FX and Vega C (2003) 'Micro effects of macro announcements: real-time price discovery in foreign exchange' | *American Economic Review*, 93(1):38-62 | doi:10.1257/000282803321455151 | 1 | Paywalled; open NBER w8959 | ABSTRACT ONLY. Foundational; 1992-98 data; includes EUR and JPY |
| EVANS08 | Evans MDD and Lyons RK (2008) 'How is macro news transmitted to exchange rates?' | *Journal of Financial Economics*, 88(1):26-50 | doi:10.1016/j.jfineco.2007.06.001 | 1 | Paywalled; open NBER w9433 | ABSTRACT ONLY. DM/USD; order-flow channel; base knowledge |
| STAV24 | Stavrakeva V and Tang J (2024) 'A fundamental connection: exchange rates and macroeconomic expectations' | *Review of Economics and Statistics*, in press (volume and pages to be confirmed) | doi:10.1162/rest_a_01520 | 1 | Accepted version open (LBS) | ABSTRACT ONLY. Monthly/quarterly; many currencies vs USD; past-news channel |
| GKW20 | Gürkaynak RS, Kısacıkoğlu B and Wright JH (2020) 'Missing events in event studies: identifying the effects of partially measured news surprises' | *American Economic Review*, 110(12):3871-3912 | doi:10.1257/aer.20181470 | 1 | Paywalled; open NBER w25016 | ABSTRACT ONLY. 1992-2018; yield curve focus; FX coverage to check |
| FATUM12 | Fatum R, Hutchison M and Wu T (2012) 'Asymmetries and state dependence: the impact of macro surprises on intraday exchange rates' | *Journal of the Japanese and International Economies*, 26(4):542-560 | doi:10.1016/j.jjie.2012.08.004 | 1 | Paywalled; open Dallas Fed WP 49 | ABSTRACT ONLY. JPY/USD 1999-2006 at zero rates |
| LAAK09 | Laakkonen H and Lanne M (2009) 'Asymmetric news effects on exchange rate volatility: good vs. bad news in good vs. bad times' | *Studies in Nonlinear Dynamics and Econometrics*, 14(1), article 5 | doi:10.2202/1558-3708.1637 | 1 | Paywalled; open MPRA 8296 | ABSTRACT ONLY. EUR/USD volatility, not direction |
| GOLD13 | Goldberg LS and Grisse C (2013) *Time variation in asset price responses to macro announcements*, Staff Report 626 | Federal Reserve Bank of New York | https://www.newyorkfed.org/research/staff_reports/sr626.pdf | 3, WP | Open | ABSTRACT ONLY. 2000-2011; journal version not found |
| NB-MEMO26 | Gerdrup K, Hallerud K and Maffei-Faccioli N (2026) *Macroeconomic news and exchange rate dynamics*, Staff Memo 5/2026 | Norges Bank | https://www.norges-bank.no/contentassets/1da9f16a950d4dba9e5b1f32865cacd5/staff-memo-5-2026-macroeconomic-news.pdf | 3, WP | Open | ABSTRACT ONLY. Current; USDEUR included |
| CAZORZI20 | Ca' Zorzi M and Rubaszek M (2020) 'Exchange rate forecasting on a napkin' | *Journal of International Money and Finance*, 104, article 102168 (number to be confirmed) | doi to be confirmed on retrieval | 1 | Paywalled; open ECB WP 2151 | ABSTRACT ONLY. Advanced floaters; medium horizon |
| EICHEN21 | Eichenbaum M, Johannsen BK and Rebelo S (2021) 'Monetary policy and the predictability of nominal exchange rates' | *Review of Economic Studies*, 88(1):192-228 | doi:10.1093/restud/rdaa024 | 1 | Paywalled; open NBER w23158 | ABSTRACT ONLY. Inflation targeters; >2-year horizon |
| MENKHOFF16 | Menkhoff L, Sarno L, Schmeling M and Schrimpf A (2016) 'Information flows in foreign exchange markets: dissecting customer currency trades' | *Journal of Finance*, 71(2):601-634 | doi:10.1111/jofi.12378 | 1 | Accepted version open (City/Cambridge) | ABSTRACT ONLY. Dealer order flow; at ten-year ceiling |
| JWY22 | Jermann UJ, Wei B and Yue VZ (2022) 'The two-pillar policy for the RMB' | *Journal of Finance*, 77(6):3093-3140 | doi:10.1111/jofi.13178 | 1 | Paywalled; open Atlanta Fed WP 2019-08 | ABSTRACT ONLY. Fixing rule and counter-cyclical factor |
| FUNKE15 | Funke M, Shu C, Cheng X and Eraslan S (2015) [author names from memory; confirm on the PDF] *Assessing the CNH-CNY pricing differential: role of fundamentals, contagion and policy*, BIS Working Paper 492 | BIS | https://www.bis.org/publ/work492.pdf | 3, WP | Open | ABSTRACT ONLY. 2015; beyond five-year window |
| CHEUNG17 | Cheung YW, Hui CH and Tsang A (2017) *The renminbi central parity: an empirical investigation*, BOFIT Discussion Paper 7/2017 | Bank of Finland | https://publications.bof.fi/bitstream/10024/48570/1/dp0717.pdf | 3, WP | Open | ABSTRACT ONLY. 2015-16 reform period |
| BAHAJ26 | Bahaj S and Reis R (2026) *The anatomy of a peg: lessons from China's parallel currencies* | LSE working paper | https://personal.lse.ac.uk/reisr/papers/99-anatomypeg.pdf | 3, WP | Open | ABSTRACT ONLY. Current; CNH market size |
| ADAM17 | Adam TR, Fernando CS and Salas JM (2017) 'Why do firms engage in selective hedging? Evidence from the gold mining industry' | *Journal of Banking and Finance*, 77:269-282 | doi to be confirmed on retrieval | 1 | Paywalled; open SFB 649 WP | ABSTRACT ONLY. Gold, not FX |
| BROWN06 | Brown GW, Crabb PR and Haushalter D (2006) 'Are firms successful at selective hedging?' | *Journal of Business*, 79(6):2925-2949 (to be confirmed) | to be confirmed | 1 | Open copy on CORE | ABSTRACT ONLY. Gold; base evidence |
| HECHT23 | Hecht A and Lampenius N (2023) 'How do firms manage their foreign exchange exposure?' | *Journal of Risk and Financial Management*, 16(8):359 | doi:10.3390/jrfm16080359 | 1 | Open | ABSTRACT ONLY. FX-specific; MDPI journal |
| BARBER00 | Barber BM and Odean T (2000) 'Trading is hazardous to your wealth: the common stock investment performance of individual investors' | *Journal of Finance*, 55(2):773-806 | doi:10.1111/0022-1082.00226 | 1 | Open author copy | ABSTRACT ONLY. Equities 1991-96; base evidence |
| HAYLEY16 | Hayley S and Marsh IW (2016) 'What do retail FX traders learn?' | *Journal of International Money and Finance*, 64:16-38 | doi:10.1016/j.jimonfin.2016.02.001 | 1 | Accepted version open | ABSTRACT ONLY. FX retail platform |
| HEIMER19 | Heimer R and Simsek A (2019) 'Should retail investors' leverage be limited?' | *Journal of Financial Economics*, 132(3):1-21 | doi:10.1016/j.jfineco.2018.10.017 | 1 | Accepted version open (MIT) | ABSTRACT ONLY. US retail FX 2010 leverage cap |
| BONAP10 | Bonaparte Y and Cooper R (2010) *Rationalizing trading frequency and returns*, NBER Working Paper 16022 | NBER | https://www.nber.org/papers/w16022.pdf | 3, WP | Open | Counter-evidence; not peer-reviewed |
| MAR20 | Miranda-Agrippino S and Rey H (2020) 'U.S. monetary policy and the global financial cycle' | *Review of Economic Studies*, 87(6):2754-2776 | doi:10.1093/restud/rdaa019 | 1 | Accepted version open (CC-BY) | ABSTRACT ONLY. Monthly since 1980; global factor |
| OER-SNEEZE | [Authors to be confirmed] (2022 or 2023) on US and PRC monetary spillovers in Asia | *Open Economies Review* (volume to be confirmed) | doi:10.1007/s11079-022-09695-1 | 1 | Open text fetched without front matter | Results section read; 2000-2020; 11 Asian economies |
| FATUM23 | Fatum R, Yamamoto Y and Chen B (2023) *The trend effect of foreign exchange intervention*, HIAS-E-132 | Hitotsubashi Institute for Advanced Study | https://ies.keio.ac.jp/upload/20231024econo_Yamamoto_WP.pdf | 3, WP | Open | ABSTRACT ONLY. 2022 and 2010-11 interventions |

---

## Reference list (RMIT Harvard, alphabetised)

Press and market-news items marked 4- are not listed here: they are locators only and should not be cited in the report. Add any you do cite in the same webpage format.

Adam TR, Fernando CS and Salas JM (2017) 'Why do firms engage in selective hedging? Evidence from the gold mining industry', *Journal of Banking and Finance*, 77:269-282, [doi to be confirmed on retrieval].

Andersen TG, Bollerslev T, Diebold FX and Vega C (2003) 'Micro effects of macro announcements: real-time price discovery in foreign exchange', *American Economic Review*, 93(1):38-62, doi:10.1257/000282803321455151

Bahaj S and Reis R (2026) *The anatomy of a peg: lessons from China's parallel currencies* [working paper], London School of Economics, accessed 8 December 2026. https://personal.lse.ac.uk/reisr/papers/99-anatomypeg.pdf

Barber BM and Odean T (2000) 'Trading is hazardous to your wealth: the common stock investment performance of individual investors', *Journal of Finance*, 55(2):773-806, doi:10.1111/0022-1082.00226

Board of Governors of the Federal Reserve System (2026a) *Federal Reserve issues FOMC statement* [media release], Federal Reserve, 16 September, accessed 8 December 2026. https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm

Board of Governors of the Federal Reserve System (2026b) *Federal Reserve issues FOMC statement* [media release], Federal Reserve, 28 October, accessed 8 December 2026. https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm

Board of Governors of the Federal Reserve System (2026c) *Nominal broad U.S. dollar index (DTWEXBGS)* [data set], FRED, Federal Reserve Bank of St. Louis, accessed 8 December 2026. https://fred.stlouisfed.org/series/DTWEXBGS

Bonaparte Y and Cooper R (2010) *Rationalizing trading frequency and returns*, NBER Working Paper 16022, National Bureau of Economic Research, accessed 8 December 2026. https://www.nber.org/papers/w16022

Brown GW, Crabb PR and Haushalter D (2006) 'Are firms successful at selective hedging?', *Journal of Business*, 79(6):2925-2949, [details to be confirmed on retrieval].

Bureau of Labor Statistics (2026) *The Employment Situation: November 2026* (USDL-26-1747), US Department of Labor, accessed 8 December 2026. https://www.bls.gov/news.release/archives/empsit_12042026.htm

Ca' Zorzi M and Rubaszek M (2020) 'Exchange rate forecasting on a napkin', *Journal of International Money and Finance*, 104, [article number and doi to be confirmed on retrieval].

Cheung YW, Hui CH and Tsang A (2017) *The renminbi central parity: an empirical investigation*, BOFIT Discussion Paper 7/2017, Bank of Finland Institute for Emerging Economies, accessed 8 December 2026. https://publications.bof.fi/bitstream/10024/48570/1/dp0717.pdf

Eichenbaum M, Johannsen BK and Rebelo S (2021) 'Monetary policy and the predictability of nominal exchange rates', *Review of Economic Studies*, 88(1):192-228, doi:10.1093/restud/rdaa024

Evans MDD and Lyons RK (2008) 'How is macro news transmitted to exchange rates?', *Journal of Financial Economics*, 88(1):26-50, doi:10.1016/j.jfineco.2007.06.001

Fatum R, Hutchison M and Wu T (2012) 'Asymmetries and state dependence: the impact of macro surprises on intraday exchange rates', *Journal of the Japanese and International Economies*, 26(4):542-560, doi:10.1016/j.jjie.2012.08.004

Fatum R, Yamamoto Y and Chen B (2023) *The trend effect of foreign exchange intervention*, HIAS-E-132, Hitotsubashi Institute for Advanced Study, accessed 8 December 2026. https://ies.keio.ac.jp/upload/20231024econo_Yamamoto_WP.pdf

Funke M, Shu C, Cheng X and Eraslan S [authors to be confirmed] (2015) *Assessing the CNH-CNY pricing differential: role of fundamentals, contagion and policy*, BIS Working Paper 492, Bank for International Settlements, accessed 8 December 2026. https://www.bis.org/publ/work492.pdf

Gerdrup K, Hallerud K and Maffei-Faccioli N (2026) *Macroeconomic news and exchange rate dynamics*, Staff Memo 5/2026, Norges Bank, accessed 8 December 2026. https://www.norges-bank.no/contentassets/1da9f16a950d4dba9e5b1f32865cacd5/staff-memo-5-2026-macroeconomic-news.pdf

Goldberg LS and Grisse C (2013) *Time variation in asset price responses to macro announcements*, Staff Report 626, Federal Reserve Bank of New York, accessed 8 December 2026. https://www.newyorkfed.org/research/staff_reports/sr626.pdf

Gürkaynak RS, Kısacıkoğlu B and Wright JH (2020) 'Missing events in event studies: identifying the effects of partially measured news surprises', *American Economic Review*, 110(12):3871-3912, doi:10.1257/aer.20181470

Hayley S and Marsh IW (2016) 'What do retail FX traders learn?', *Journal of International Money and Finance*, 64:16-38, doi:10.1016/j.jimonfin.2016.02.001

Hecht A and Lampenius N (2023) 'How do firms manage their foreign exchange exposure?', *Journal of Risk and Financial Management*, 16(8):359, doi:10.3390/jrfm16080359

Heimer R and Simsek A (2019) 'Should retail investors' leverage be limited?', *Journal of Financial Economics*, 132(3):1-21, doi:10.1016/j.jfineco.2018.10.017

Institute for Supply Management (2026) *November 2026 ISM Services PMI Report*, ISM, accessed 8 December 2026. https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/services/november/

Jermann UJ, Wei B and Yue VZ (2022) 'The two-pillar policy for the RMB', *Journal of Finance*, 77(6):3093-3140, doi:10.1111/jofi.13178

Lagarde C (2026) *Hearing of the Committee on Economic and Monetary Affairs of the European Parliament* [speech], European Central Bank, 30 November, accessed 8 December 2026. https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.da.html

Laakkonen H and Lanne M (2009) 'Asymmetric news effects on exchange rate volatility: good vs. bad news in good vs. bad times', *Studies in Nonlinear Dynamics and Econometrics*, 14(1), doi:10.2202/1558-3708.1637

Menkhoff L, Sarno L, Schmeling M and Schrimpf A (2016) 'Information flows in foreign exchange markets: dissecting customer currency trades', *Journal of Finance*, 71(2):601-634, doi:10.1111/jofi.12378

Mikolajczak C (2026) 'Dollar drops after jobs report but still up for the week', *Reuters*, via Kitco, 4 December, accessed 8 December 2026. https://www.kitco.com/news/off-the-wire/2026-12-04/dollar-drops-after-jobs-report-still-week

Ministry of Finance Japan (2026a) *Foreign exchange intervention operations (July-September 2026)*, MoF, 9 November, accessed 8 December 2026. https://www.mof.go.jp/english/policy/international_policy/reference/feio/quarter/2026_3Qe.html

Ministry of Finance Japan (2026b) *Statement by Ms. KATAYAMA Satsuki, Minister of Finance, Japan*, MoF, 3 August, accessed 8 December 2026. https://www.mof.go.jp/english/public_relations/statement/others/20260803073000.html

Ministry of Finance Japan (2026c) *Virtual meeting between Minister Katayama and U.S. Treasury Secretary Bessent*, MoF, 3 December, accessed 8 December 2026. https://www.mof.go.jp/english/policy/international_policy/convention/bilateral_meetings_between_finance_ministers/20261203171450.html

Miranda-Agrippino S and Rey H (2020) 'U.S. monetary policy and the global financial cycle', *Review of Economic Studies*, 87(6):2754-2776, doi:10.1093/restud/rdaa019

People's Bank of China (2014) *Announcement of the People's Bank of China on expanding the floating band of the trading prices of RMB against US dollar in the inter-bank spot foreign exchange market*, Gov.cn, accessed 8 December 2026. https://english.www.gov.cn/archive/ministrydocument/201403/07/content_WS5d15a76fc6d03ce67878fda3.html

Schnabel I (2026) *Monetary policy in a world of overlapping shocks* [speech], European Central Bank, 30 September, accessed 8 December 2026. https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp260930_1~7c6c120482.sv.html

Stavrakeva V and Tang J (2024) 'A fundamental connection: exchange rates and macroeconomic expectations', *Review of Economics and Statistics*, in press, doi:10.1162/rest_a_01520

[OER-SNEEZE: author, year and title to be confirmed on retrieval] *Open Economies Review*, doi:10.1007/s11079-022-09695-1

---

## Retrieval list (paywalled or locked; ordered by question priority)

Each item: do not replace with the open working-paper version for a cited claim unless the journal version cannot be obtained (then record the swap). Working-paper URLs in the next list may be read first to decide whether the item is worth retrieving.

| # | Question | Citation | DOI or URL | What it should contribute | Status |
|---|---|---|---|---|---|
| R1 | S2.Q1 | CME Group FedWatch (or QuikStrike) history: December 2026 FOMC probabilities and 2027 path, close 3 Dec and close 4 Dec | https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html | Primary market-implied pricing before and after the release (replaces 4- relays) | Pending retrieval |
| R2 | S2.Q4 | Andersen et al. (2003), AER 93(1):38-62 | doi:10.1257/000282803321455151 | Speed and sign asymmetry for EUR and JPY | Pending retrieval |
| R3 | S2.Q4 | Gürkaynak, Kısacıkoğlu and Wright (2020), AER 110(12):3871-3912 | doi:10.1257/aer.20181470 | Non-headline content of releases (mixed release); check FX results | Pending retrieval |
| R4 | S2.Q4 | Stavrakeva and Tang (2024), REStat | doi:10.1162/rest_a_01520 | Drift via past news; confirm volume and pages | Pending retrieval (accepted version open) |
| R5 | S2.Q4 | Fatum, Hutchison and Wu (2012), JJIE 26(4):542-560 | doi:10.1016/j.jjie.2012.08.004 | Asymmetry in JPY/USD | Pending retrieval |
| R6 | S2.Q4 | Evans and Lyons (2008), JFE 88(1):26-50 | doi:10.1016/j.jfineco.2007.06.001 | Gradual transmission via order flow | Pending retrieval |
| R7 | S2.Q4 | Laakkonen and Lanne (2009), SNDE 14(1) | doi:10.2202/1558-3708.1637 | Good vs bad news, EUR/USD volatility | Pending retrieval |
| R8 | S1.Q2 | Ca' Zorzi and Rubaszek (2020), JIMF 104 | via ScienceDirect (doi to confirm) | PPP vs random walk, horizons | Pending retrieval |
| R9 | S1.Q2 | Eichenbaum, Johannsen and Rebelo (2021), REStud 88(1):192-228 | doi:10.1093/restud/rdaa024 | Horizon and regime dependence | Pending retrieval |
| R10 | S1.Q2 | Menkhoff et al. (2016), JF 71(2):601-634 | doi:10.1111/jofi.12378 | Short-horizon exception (order flow) | Pending retrieval (accepted version open) |
| R11 | S2.Q3 | SCMP (Dec 2026) 'Why Japan may wait before stepping in as yen weakens beyond key level' | https://scmp.com/economy/global-economy/article/3376550/why-japan-may-wait-stepping-yen-weakens-beyond-key-level | Intervention timing view, dated | Pending retrieval |
| R12 | S2.Q3 | Bank of Japan, Ueda speech, Nagoya, 30 November 2026 (text) | https://www.boj.or.jp/en/ (Speeches) | Primary wording of the December hike signal | Pending retrieval (not located) |
| R13 | S2.Q2 | CFETS USD/CNY central parity, 3 to 8 December 2026 | https://www.chinamoney.com.cn/english/ | Official fixings, including 7 and 8 Dec | Pending retrieval |
| R14 | S2.Q2 | US Treasury daily par yield curve, 3 and 4 Dec 2026 | https://home.treasury.gov/resource-center/data-chart-center/interest-rates | Confirms 2-year and 10-year moves | Pending retrieval |
| R15 | ES.Q1 | Federal Reserve H.10 weekly release dated 7 December 2026 | https://www.federalreserve.gov/releases/h10/ | Broad dollar for 30 Nov to 4 Dec | Pending retrieval |
| R16 | S1.Q3 | Jermann, Wei and Yue (2022), JF 77(6):3093-3140 | doi:10.1111/jofi.13178 | Fixing rule and counter-cyclical factor | Pending retrieval |
| R17 | S1.Q3 | Funke et al. journal version (reportedly JIMF 2015) | to be confirmed | CNH-CNY differential, peer-reviewed | Pending retrieval |
| R18 | S1.Q5 | Adam, Fernando and Salas (2017), JBF 77:269-282 | via ScienceDirect | Selective hedging evidence | Pending retrieval |
| R19 | S1.Q5 | Stulz RM (1996) 'Rethinking risk management', *Journal of Applied Corporate Finance* (details to confirm) | to be confirmed | Base theory of selective hedging | Pending retrieval |
| R20 | S1.Q4 | MoF quarterly intervention tables for 2022 Q3-Q4 and 2024 Q2-Q3; 2026 Q2 | https://www.mof.go.jp/english/policy/international_policy/reference/feio/ | Official dates and amounts | Pending retrieval |
| R21 | ES.Q4 | Open Economies Review article (front matter) | doi:10.1007/s11079-022-09695-1 | Authors, year, volume, pages | Pending retrieval |

---

## Open PDFs worth downloading (save to `sources/`)

| Save as | Direct URL | For |
|---|---|---|
| BLS-EMP-NOV26_empsit_12042026.pdf | https://www.dol.gov/newsroom/economicdata/empsit_12042026.pdf | S2.Q1 tables |
| FOMC-OCT26_minutes.pdf | https://www.federalreserve.gov/monetarypolicy/files/fomcminutes20261028.pdf | ES.Q2 |
| ABDV03_nber_w8959.pdf | https://www.nber.org/system/files/working_papers/w8959/w8959.pdf | S2.Q4 |
| EVANS08_nber_w9433.pdf | https://www.nber.org/papers/w9433.pdf | S2.Q4 |
| GKW20_nber_w25016.pdf | http://www.nber.org/papers/w25016.pdf | S2.Q4 |
| STAV24_accepted.pdf | https://lbsresearch.london.edu/id/eprint/3970/1/A_Fundamental_Connection_Exchange_Rates_and_Macroeconomic_Expectations.pdf | S2.Q4, S1.Q2 |
| FATUM12_dallasfed_wp49.pdf | https://www.dallasfed.org/-/media/documents/research/international/wpapers/2010/0049.pdf | S2.Q4 |
| LAAK09_mpra8296.pdf | https://mpra.ub.uni-muenchen.de/8296/1/MPRA_paper_8296.pdf | S2.Q4 |
| GOLD13_nyfed_sr626.pdf | https://www.newyorkfed.org/research/staff_reports/sr626.pdf | S2.Q4 |
| NB-MEMO26.pdf | https://www.norges-bank.no/contentassets/1da9f16a950d4dba9e5b1f32865cacd5/staff-memo-5-2026-macroeconomic-news.pdf | S2.Q4 |
| CAZORZI20_ecb_wp2151.pdf | https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2151.en.pdf | S1.Q2 |
| EICHEN21_nber_w23158.pdf | https://www.nber.org/papers/w23158.pdf | S1.Q2 |
| MENKHOFF16_accepted.pdf | https://core.ac.uk/download/286027911.pdf | S1.Q2 |
| JWY22_nber_conf.pdf | https://conference.nber.org/conf_papers/f125274/f125274.pdf | S1.Q3 |
| FUNKE15_bis_wp492.pdf | https://www.bis.org/publ/work492.pdf | S1.Q3 |
| CHEUNG17_bofit.pdf | https://publications.bof.fi/bitstream/10024/48570/1/dp0717.pdf | S1.Q3 |
| BAHAJ26_lse.pdf | https://personal.lse.ac.uk/reisr/papers/99-anatomypeg.pdf | S1.Q3 |
| ADAM17_wp.pdf | https://www.wiwi.hu-berlin.de/en/Professorships/bwl/finance/Archiv/workingpapers/why-do-firms-engage-in-selective-hedging.pdf | S1.Q5 |
| BROWN06_core.pdf | https://core.ac.uk/download/482072983.pdf | S1.Q5 |
| HECHT23_jrfm.pdf | https://digitalcollection.zhaw.ch/bitstream/11475/29702/3/2023_Hecht-Lampenius_Foreign-exchange-exposure-management_jrfm.pdf | S1.Q5 |
| FATUM23_hias.pdf | https://ies.keio.ac.jp/upload/20231024econo_Yamamoto_WP.pdf | S1.Q4 |
| BARBER00_author.pdf | https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/Individual_Investor_Performance_Final.pdf | S2.Q5 |
| HAYLEY16_accepted.pdf | https://openaccess.city.ac.uk/id/eprint/15691/1/Learning.pdf | S2.Q5 |
| HEIMER19_accepted.pdf | https://dspace.mit.edu/bitstream/1721.1/134174/2/w24176.pdf | S2.Q5 |
| BONAP10_nber_w16022.pdf | https://www.nber.org/papers/w16022.pdf | S2.Q5 |
| MAR20_nber_w21722.pdf | https://www.nber.org/system/files/working_papers/w21722/w21722.pdf | ES.Q4 |

---

## Claims not verified

1. PBoC fixings for Monday 7 and Tuesday 8 December 2026: not found. The dates assigned to the 30 November to 3 December fixings are inferred from the "previous fixing" chain; only 4 December is explicitly dated.
2. A South China Morning Post item gives a fixing of 6.7146 (Monday) against 6.7138 (Friday) with CNH through 6.65; its date is unknown and it does not fit the 4 December fixing of 6.7050. Do not use until dated.
3. CME FedWatch probabilities for the December FOMC immediately before and after 13:30 GMT on 4 December: only relayed figures (98% on 27 November; "completely priced in" after) are available. One low-quality site reports 95.6% for 25 bp and 4.4% for 50 bp on 5 December; unverified.
4. Civilian labour force -178,000, participation rate 61.8% and unemployed -200,000: press figures; confirm in BLS Table A-1 and Summary table A.
5. US 2-year yield -8 bp to 4.781% and 10-year -8 bp to 4.995% on 4 December: market-news site only.
6. USD/JPY high of about 161.5 on 2 December and 2026 intervention levels of 160.23 (April) and 163.86 (July): single low-quality source; MoF does not publish rates.
7. Market-implied probability of about 80% for a BoJ hike on 18 December: single low-quality source.
8. The ECB's December meeting date (projections are due 17 December; the meeting date itself was not confirmed).
9. Kiplinger and Morningstar preview dates (both give 90,000).
10. Whether GKW20 reports FX results, and the final volume and pages of STAV24 and article number of CAZORZI20.
11. Every journal finding above is from the abstract only and must be checked against the full text before it is cited or evaluated in the report.

---

## Verification pass, Priority A (8 December 2026, Claude Code, from the author's uploads in `sources/fetch_pA/`)

| Claim in this return | Primary check | Result |
|---|---|---|
| Payrolls −6,000; unemployment 4.0%; AHE +0.2% m/m, +3.0% y/y, USD 38.10; revisions −57,000 and −21,000 (−78,000) | BLS-EMP-NOV26 | **Confirmed** |
| Labour force −178,000; participation 61.8%; private payrolls +6,000 | BLS-EMP-NOV26, Summary tables A and B | **Confirmed** (claims-not-verified item 4 resolved) |
| US 2-year −8 bp to 4.781%, 10-year −8 bp to 4.995% on 4 Dec | TREAS-YC | **Corrected:** official closes 2-year 4.86 → 4.79, 10-year 5.08 → 5.01, both **−7 bp** |
| PBoC fixings 30 Nov to 4 Dec (dates inferred) | CFETS-FIX | **Confirmed**, dates now explicit; adds 7 Dec 6.7073 and 8 Dec 6.7062 |
| Broad dollar +1.91% 30 Oct to 27 Nov; early-December value pending | FED-H10B | **Extended:** 124.5892 on 4 Dec, +2.40% from 30 Oct; high 124.6154 on 3 Dec; −0.02% on 4 Dec |
| Fed held 3.75% to 4.00% on 28 Oct, 10-2, Cook and Hammack for a hike | FOMC-OCT26 | **Confirmed**; adds market pricing of a December hike and two more by summer 2027 |
| Ueda (30 Nov) signalled a hike at the 17 to 18 Dec meeting | BOJ-UEDA26 | **Not supported by the text:** rate "around 1.25 percent"; the Bank "will continue to raise"; decisions "at each MPM, including the next meeting". December is not named. Keep "signal of a December hike" as REPORTED (press reading) |
| MoF intervention 2026: 30 Apr 6,278.7 bn; 30 Jul 7,975.6; 31 Jul 5,552.3; 3 Aug 1,871.4; Q3 15,399.3 | MOF-FXI | **Confirmed**; adds 4 May 780.2 and 6 May 4,675.9 (Q2 11,734.9 bn) |
| ECB December meeting date not confirmed | ECB-CAL | **Resolved:** 16 to 17 December 2026, press conference 17 December |
| ±2% band and fixing method (S1.Q3) | PBOC-2014, PBOC-2015 | **Confirmed** from official text; the band is onshore only. The counter-cyclical factor still needs JWY22 |

| Dec FOMC fully priced before and after; 98% on 27 Nov (relayed) | CME-FW (as of 8 Dec 05:40 CT) | **Confirmed and sharpened:** any hike 100% on 1, 7 and 8 Dec; +50 bp probability 10.4% (1 Dec) → 6.4% (7 Dec) → 5.1% (8 Dec); 6 Nov: 23.7% hold. The release worked on the size of the hike and the later path, not on whether the Fed hikes |

| The release cooled 2027 hike expectations "slightly" (Reuters) | CME-FW, Jan and Mar 2027 tabs (E47) | **Confirmed, and small:** expected rate −1 bp (Jan) and −1.5 bp (Mar) from 1 to 7 Dec, by trimming the hawkish tail; the window's large repricing (+20 to +28 bp) came from 6 Nov to 1 Dec. Implication for the report: the surprise moved the priced path only a little, which matches the small EUR move (about +0.4%) and the flat yen; the 2-year yield fell more (−7 bp) than the front-end futures path |

Still open after this pass: A4 found as a CSV (done), A7 done; consensus figures remain press-sourced (rank 4, labelled); all journal findings remain ABSTRACT ONLY until Priority C is read.

---

## Verification pass, Priority B (8 December 2026, Claude Code, full text of the author's uploads in `sources/priority_B/` and `sources/C3_STAV24_accepted.pdf`)

The "ABSTRACT ONLY" flag is lifted for these seven papers. Extracts are in `sources/` (keys below).

| Key | Abstract-based claim in this return | Full-text result |
|---|---|---|
| CAZORZI20 | PPP beats the random walk only at longer horizons | **Confirmed.** Monthly 1975-2017, includes EUR and JPY; calibrated PPP model beats the random walk; only a tenth of the adjustment in six months, a fifth in a year. Article number 102168 confirmed |
| EICHEN21 | Predictability only beyond two years, regime-dependent | **Confirmed.** Beats the random walk at horizons above two years; results "distinct from" the short-horizon literature (up to one year); under China's quasi-fixed regime the real rate adjusts through inflation, not the nominal rate |
| ABDV03 | Quick jumps; bad news larger than good | **Confirmed.** Five-minute data 1992-98; payrolls among the announcements; age exception stands |
| GKW20 | Non-headline content moves prices; check FX coverage | **Confirmed for yields only. The paper has no exchange-rate results.** Full title: "Missing events in event studies: identifying the effects of partially measured news surprises" |
| JWY22 | Fixing rule and counter-cyclical factor | **Confirmed.** Two pillars (previous close and basket), 2015-2020, adjusted R2 0.77; counter-cyclical factor from May 2017 against depreciation; CNH adds little beyond the pillars |
| ADAM17 | Timing a hedge is speculation with little evidence of value | **Confirmed, with nuance:** no link between selective hedging and an information advantage; it is more common in financially constrained firms (asset substitution). Gold miners, not FX |
| STAV26 (was STAV24) | Drift via response to past news | **Confirmed. Citation corrected:** published 2026, Review of Economics and Statistics 108(5), pp. 1332-1348. News explains 65% of quarterly FX variation (91% in US recessions; 73% for EUR/USD); 2001-2020, nine currencies including EUR and JPY |

**Shortlist for the counted text (plan section 6 allows at most five research sources):**
1. STAV26: S2.Q4, why the euro moved and kept moving (lesson 2); also qualifies the random-walk critique.
2. CAZORZI20: S1.Q2, a five-session forecast cannot rest on PPP or rate models.
3. JWY22: S1.Q3, the fixing as a managed brake (CNH bought early, not speculated).
4. ADAM17: S1.Q5, early buying of a known payment is a market view inside a hedge.
5. GKW20: lesson 1, a release is multidimensional, so a plan keyed to the headline failed (stated as an inference for FX).
Reserve: ABDV03 (speed and sign of the reaction; age exception), EICHEN21 (horizon above two years; China regime).

**Priority C:** with the five above in hand, C downloads are now optional. Still worth having: C7 (Norges Bank 2026, current EUR/USD news evidence) if lesson 2 needs a recent FX-specific source.


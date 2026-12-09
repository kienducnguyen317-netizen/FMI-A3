# ASM3 research return

Access status key: **open**; **retrieved** (full text supplied by the author and read); **extract** (verified from an abstract or search extract only; re-check before citing); **extract read** (a WebFetch extract of the page was read by Claude on 1 December 2026 and saved in `sources/`; still not a verbatim copy, so the author opens the original before citing). **Via assistant** means a delegated search agent opened the page; the author has not seen it. Under the source rules in `report-instructions`, nothing is cited or evaluated until read in full, so every row below is a lead until the author or cite-audit opens the source. Figures are tagged REPORTED in `docs/ASM3_evidence_log.md` for the same reason.

Source ranks: **A** official primary (central bank, statistics office, BIS); **B** peer-reviewed research; **C** professional analysis; **D** quality press or aggregator, a pointer only; **E** auto-generated or low-quality page, never used for facts.

## Change log
| Date | Version | Change |
|---|---|---|
| 1 December 2026 | v1 | First research run (extended research, about 11:00 ICT) against `docs/ASM3_research_map.md`. Scope: facts to 1 December 2026; nothing from inside the trading window. No source read in full by the author. |
| 1 December 2026 | v1.1 | Verification pass 1: ten sources re-fetched and saved as extracts in `sources/` (see "Verification pass 1" below). Corrects the H.10 values, the Daniel, Hodrick and Lu initials, the BIS CNY vintage and the Cheung currency set; flags two claims as unverified. |

**Data-quality warning.** Several 2026 web pages are auto-generated and contradict official releases (one gave the BoJ rate as 0.25% against an official 1.25%; one gave Japan's CPI as 2.4% against an official 2.3%; one news service's automated commentary reads the PBoC fixing in the wrong direction). Use official or named-institution figures only. Cite figures, not that commentary.

## Status of each research question after run 1
| ID | Status | What is missing |
|---|---|---|
| ES.Q1 | Answered (context to 30 Nov; official series end 23 Nov) | 30 Nov levels are rank D |
| ES.Q2 | Partly | Australian CPI not retrieved; UK CPI conflict (3.5% per MPC, 3.6% on the BoE page) |
| ES.Q3 | Partly | No IMF or OECD view; bank views via press; only Westpac read in its own document |
| ES.Q4 | Partly | Two current cases rest on press; no case on execution costs |
| ES.Q5 | Pending retrieval | No transmission paper opened |
| S1.Q1 | Answered (context, not prediction) | Australian inflation |
| S1.Q2 | Answered (one paper, extract) | Page-level table detail not opened |
| S1.Q3 | Answered (two sources) | Single-trade, ten-day setting is far noisier than the studies |
| S1.Q4 | Partly | No official PBoC or CFETS text on band or counter-cyclical factor |
| S1.Q5 | Internal | ASM2 reports (team) |
| S1.Q6 | Answered | BIS currency shares for EUR and JPY unchecked against the tables |
| S1.Q7 | Partly | No tranching or execution study; fee arithmetic and inference only |
| S1.Q8 | Internal | Platform quotes and fee rule (Q17) |
| S2.Q1 | Partly | FOMC, ECB, BoJ, NBS dates and times not confirmed from official calendars |
| S2.Q2 to S2.Q5, S2.Q9 | Not yet answerable | Window has not started; needs exports and the chosen event |
| S2.Q6 | Pending retrieval | No surprise-effect study opened |
| S2.Q7 | Pending retrieval | No behavioural source opened |
| S2.Q8 | Answered | Guidance partly through secondary quotes |
| S3.Q1 | Open | Platform rules |
| X.Q1 | Unverified | Conventions are base knowledge only; check platform specifications |
| X.Q4 | Unanswered | RMIT Easy Cite guide not opened |

## Verified findings (all REPORTED until opened by the author)

### ES.Q1: global factors, 1 September to about 30 November 2026
| Pair or index | 1 Sep (unverified, E02) | 20 Nov (Fed H.10, verified in extract) | About 30 Nov (press, rank D) | Change 1 Sep to 20 Nov | USD direction |
|---|---|---|---|---|---|
| DXY | 99.57 | n/a | 104.08 to 104.44 | +4.5% to +4.9% to about 30 Nov | Stronger |
| EUR/USD | 1.1593 | 1.0981 | 1.0886 to 1.0901 | about -5.3% | Stronger |
| AUD/USD | 0.7161 | 0.6639 | about 0.6648 | about -7.3% | Stronger |
| GBP/USD | about 1.353 | 1.3104 | n/a | about -3.1% | Stronger |
| USD/JPY | 160.03 | 158.76 | 159.44 | about -0.8% | Flat |
| USD/CNY | 6.7202 | 6.6770 | 6.6523 | about -0.6% | Slightly weaker |

Correction (verification pass 1): the run reported "23 Nov" values (EUR/USD 1.0894, AUD/USD 0.6621, GBP/USD 1.3023, USD/JPY 159.28, USD/CNY 6.6643). The fetched H.10 weekly table ends on 20 November, and those values are not in it; their source is unknown. The 20 November column above is from the fetched table (`sources/FED-H10_weekly_release_2026-11-23.txt`). The 1 September values and the press levels are still unverified.

- Fed broad trade-weighted dollar index: monthly average 119.2152 (September), 121.4781 (October), 123.9881 on 27 November 2026 (G.5/H.10). Consistent with the DXY rise; different basket.
- FOMC raised the target range by 25 bp to 3.75 to 4.00% on 16 September; held on 28 October by 10 to 2 (Hammack and Cook dissented for a hike). A 25 bp hike on 9 December is priced as near-certain (CME FedWatch via a Reuters relay, rank D).
- US CPI 3.7% y/y in September (BLS Table 4). October CPI +0.4% m/m SA, core +0.3% (released 10 November). BLS cannot publish an October 12-month change because October 2025 data were not collected. October payrolls +165,000; unemployment 4.1%.
- Common shock cited by the BoE and the RBA: a Middle East conflict pushing up energy prices.
- Reading: EUR, AUD and GBP fit "US rates up, USD up"; USD/JPY and USD/CNY do not. The November dollar rise also coincided with French fiscal stress and a technology sell-off, so not all of it is attributable to US policy.

### ES.Q2: national policy and inflation (as of 1 December 2026)
| Economy | Policy rate (last decision) | Latest inflation (release) |
|---|---|---|
| United States | 3.75 to 4.00% (held 28 Oct; +25 bp 16 Sep) | CPI 3.7% y/y Sep; Oct +0.4% m/m |
| Euro area | Deposit rate 2.50% (held 29 Oct; +25 bp effective 16 Sep) | HICP 3.8% y/y Sep (ECB account, read); 4.0% Oct per the run is unverified; November flash due 1 Dec |
| Japan | About 1.25% (held 30 Oct, 8 to 1; hikes 16 Jun and 18 Sep) | CPI 2.3% y/y Oct (20 Nov); ex-fresh food 2.2% |
| China | Overnight reverse repo 1.25% from 2 Nov; 1-year LPR 3.00% (unchanged 20 Nov) | CPI 0.7% y/y Oct (9 Nov); PPI +5.7% |
| United Kingdom | 4.00% (raised 5 Nov, 8 to 1) | CPI 3.5% Sep per MPC; BoE page shows 3.6% (unresolved) |
| Australia | 4.85% (raised 3 Nov, 6 to 3) | Not retrieved |

- ECB account (26 November): the Council was split on whether tightening so far is sufficient (some members said not; others said tighter financial conditions are already dampening demand); no pre-commitment, and the December meeting is the point to reassess. Term-premia-adjusted market pricing pointed to a peak deposit rate near 3%.
- PBoC: from 2 November daily overnight reverse repos at 1.25%, 15 bp below the old 7-day anchor; read by analysts as a de facto easing.
- BoJ: held 30 October (Takata dissented for 1.5%); guidance, as quoted by secondary sources, is to keep raising rates.
- BoE: "not on a pre-set path" (read in the extract). RBA: inflation "broadly based" (read); the dropped tightening bias is attributed to the 3 November statement by WATC.
- US-over-others rate spreads described by J.P. Morgan as the widest since the 1980s (via a press relay, rank D).

### ES.Q3: dated institutional views
| Institution (market-maker) | Date | View | Horizon | Access |
|---|---|---|---|---|
| Goldman Sachs | 25 Nov | EUR/USD 1.08 / 1.10 / 1.15 | 3 / 6 / 12 months | Press relay (D) |
| J.P. Morgan | 26 Nov | EUR/USD 1.05; bullish USD on yield advantage | About 12 months | Press relay (D) |
| Deutsche Bank | 25 Nov | USD/JPY 145; EUR/USD 1.15 (dip to 1.08 first) | End-2027 | Press relay (D) |
| Commerzbank | 27 Nov | EUR/USD 1.12 end-2026; 1.08 end-2027 | 1 and 13 months | Press relay (D) |
| Westpac | Nov | AUD/USD 0.70 Dec 2026; 0.71 mid to end 2027 | 1 to 24 months | Own PDF (C) |
| ECB Governing Council (policy-maker) | 26 Nov | No FX forecast | To mid-2027 | Official (A) |

- Disagreement: the 12-month EUR/USD range is 1.05 to 1.15 among banks that all expect ECB hikes; the dispute is how much US yield advantage and euro-area fiscal risk matter.
- Stale forecasts: Commerzbank's end-2026 1.12 and Westpac's December 0.70 already sit 3 to 6% from spot. Use as evidence that forecasts date quickly.
- All are market-makers (interested views); none covers a horizon of days.

### ES.Q4: local factors outweighing the US-driven chain
1. **CNY (September to November 2026).** USD/CNY fell about 0.8% while the dollar index rose about 4.5 to 4.9%. The 27 November fixing of 6.7075 was the strongest since July 2022, yet fixings were set 0.034 to 0.047 weaker than sell-side model estimates (for example 6.7075 against 6.6604 expected on 27 Nov), consistent with authorities slowing appreciation. Exporter conversion is the press explanation (rank D). Cite the numbers, not the automated commentary.
2. **JPY (September to November 2026).** USD/JPY held near 159 to 160 while US rates rose; press describes 160 as the intervention line; the BoJ's own hikes narrowed the gap.
3. **August 2024 yen carry unwind (BIS Bulletin No. 90).** A weak US labour release (2 August) set it off; leveraged yen-funded positions amplified it. The BIS puts positions at "a rough middle ballpark of ¥40 trillion ($250 billion)" and says the figure is likely biased down by data gaps. Carry the hedge with the number.
4. Execution costs outweighing the macro chain: no source found (pending).

### S1: strategy evidence
- **Rates and inflation (context, not a forecast).** Ten-day interest accruals are small: AUD versus JPY 3.60 points a year is about 0.10%; USD versus JPY about 0.07%; GBP versus EUR about 0.04%. AUD/USD's three-month fall of about 7.5% is about 0.12% per trading day, so price moves dominate. Whether the platform credits interest is unknown.
- **Theory against a random walk (Cheung et al. 2019, JIMF 95:332-362, rank B, extract read; covers CAD, GBP, JPY, CHF and EUR against the USD only, so it says nothing directly about AUD or CNY).** Eight model families (UIP, relative PPP, sticky-price monetary, Taylor-rule, yield-curve, behavioural equilibrium) against a driftless random walk at one quarter to five years: "no model consistently outperforms a random walk", short horizons hardest; some models do better on direction of change; PPP and error-correction models do best at long horizons. The shortest horizon (one quarter) is longer than the trading window, so results at days are inferred to be weaker. Meese and Rogoff (1983) is base knowledge only.
- **Carry (Daniel, Hodrick and Lu 2017, Critical Finance Review 6(2):211-262, rank B, extract read to Section 7).** Dollar-neutral G10 carry has positive average returns but is highly negatively skewed and exposed to considerable downside risk; the dollar component is central (about 60% of the equal-weighted premium, per the authors). The earlier claim of drawdowns above 10% for some trades is UNVERIFIED: the drawdown section was cut off in the extract. BIS Bulletin No. 90: small steady returns in calm markets, sharp losses when volatility spikes; yen-funded trades hit hardest in August 2024.
- **CNY management.** The PBoC publishes a daily USD/CNY midpoint at about 09:15 Beijing time (about 08:15 ICT); spot may trade within 2% of it (secondary report; official rule text not opened). The first fixing after the platform reset is about 15 minutes after it. Counter-cyclical factor: no official text retrieved.
- **Dealer-market liquidity (BIS Triennial Survey 2025, April 2025 data, rank A, partial).** Global OTC FX turnover averaged USD 9.6 trillion a day (up 28% from USD 7.5 trillion in 2022); USD on one side of 89.2% of trades; spot 31%, outright forwards 19%; USD/CNY turnover up 59% and CNY on one side of 8.5% of trades in the preliminary release (the run's 8.8% is from a later BIS vintage not seen here); AUD the seventh most traded currency, AUD/USD the sixth most traded pair (RBA). Notional turnover is not a spread, and April 2025 was unusually volatile.
- **Tranching.** No study opened. Two labelled inferences: near-random-walk prices mean splitting does not lower the expected average cost, only its dispersion; and each ticket carries a fixed fee (USD 10 assumed). At 20 November rates the limits force at least 10 primary tickets (JPY 4, EUR 2, CNY 4), about USD 100 in fees.
- **Fee as a share of ticket value (USD 10 fee, 20 Nov H.10 rates; DERIVED).**

| Currency | Minimum ticket (USD value) | Fee share | Maximum ticket (USD value) | Fee share |
|---|---|---|---|---|
| AUD | 10,000 (6,639) | 0.15% | 100,000 (66,390) | 0.015% |
| EUR | 10,000 (10,981) | 0.09% | 50,000 (54,905) | 0.018% |
| GBP | 10,000 (13,104) | 0.08% | 50,000 (65,520) | 0.015% |
| CNY | 100,000 (14,977) | 0.07% | 500,000 (74,884) | 0.013% |
| JPY | 5,000,000 (31,494) | 0.03% | 15,000,000 (94,482) | 0.011% |

The minimum primary ticket counts are unchanged at 20 November rates: JPY 50,000,000 needs 4 tickets (3.33 at the JPY 15m maximum); EUR 100,000 needs 2; the CNY reserve of USD 250,000 (about CNY 1,669,000) needs 4 (3.34 at the CNY 500,000 maximum), so 10 in all and about USD 100 of fees. Recompute at the platform's own quotes.

### S2: event groundwork
Times in ICT (UTC+7). US Eastern is 12 hours behind; Sydney is 4 hours ahead.

| Date (ICT) | Event | ICT | Confirmation |
|---|---|---|---|
| Daily from Wed 2 Dec | PBoC USD/CNY central parity | about 08:15 | Wire timestamps; CFETS calendar not opened |
| Fri 4 Dec | US Employment Situation (November) | 20:30 | BLS schedule (extract) |
| Tue 8 Dec | RBA decision (meeting 7 to 8 Dec; announced 2:30 p.m. Sydney) | 10:30 | RBA Media Release 2025-02 |
| Thu 10 Dec | FOMC statement and projections (Wed 9 Dec, 14:00 ET) | 02:00, press conference 02:30 | Several secondary calendars; Fed site not opened |
| Thu 10 Dec | US CPI (November) | 20:30 | BLS CPI page |
| About 9 to 10 Dec | China CPI and PPI (November) | about 08:30 | Not confirmed |
| Thu 17 Dec | ECB decision (14:15 CET); BoE decision (12:00 UK, date official) | 20:15; 19:00 | Secondary for times; after the window |
| Fri 18 Dec | BoJ decision (meeting 17 to 18 Dec) | about 10:00 to 11:00 | Not confirmed; after the window |

- The FOMC falls in the early hours of Thursday 10 December in Vietnam and US CPI about 18.5 hours later: a team whose Week 7 class ends before then cannot use either.
- Illustrations of the surprise mechanism (not estimates): BIS Bulletin No. 90 (overreaction to a "somewhat disappointing" US labour release); RBA 3 November 2026 (a fully expected hike, but a dovish guidance change moved AUD and 3-year yields, from 4.86% to 4.77% per the WA Treasury Corporation).
- Forward guidance (latest before 1 December): Fed "accumulation of more information", hike priced for 9 December; ECB data-dependent, December hike widely expected; BoJ guiding to more hikes, December meeting after the window; PBoC no meeting, LPR about 20 December; RBA a December pause likely per Westpac; BoE market survey median 4.25% by February.

## Sources evaluated
| Key | Source | Rank | Status | Used for | Evidence | Limits for this report |
|---|---|---|---|---|---|---|
| FED-H10 | Federal Reserve Board (2026) H.10 Foreign Exchange Rates, weekly release of 23 Nov 2026 | A | Extract read | ES.Q1, fee table | Noon New York buying rates, 16 to 20 Nov | Table ends 20 Nov; the run's 23 Nov values are not in it; next release 7 Dec |
| BLS-CPI | US Bureau of Labor Statistics (2026) CPI news release, October 2026 (10 Nov) and Table 4 | A | Extract read (October release; September 3.7% in Table 4 not seen) | ES.Q1, S1.Q1 | Headline and core CPI | No October 12-month change |
| BLS-ES | BLS (2026) Employment Situation, October 2026 and release schedule | A | Extract | ES.Q1, S2.Q1 | Payrolls, unemployment, dates | |
| ECB-ACC | European Central Bank (2026) Account of the monetary policy meeting of 28 to 29 October 2026 (26 Nov) | A | Extract read | ES.Q2, S2.Q8 | Council's assessment | Qualitative |
| EUROSTAT | Eurostat (2026) euro indicators, HICP, 18 Nov | A | Not re-fetched (server redirected); 4.0% UNVERIFIED | ES.Q2 | 4.0% y/y October | November flash due 1 Dec; the ECB account gives 3.8% for September, so confirm |
| JP-STAT | Statistics Bureau of Japan (2026) CPI October 2026 (20 Nov) | A | Via assistant | ES.Q2 | 2.3% headline | |
| NBS | National Bureau of Statistics of China (2026) CPI October 2026 | A | Extract | ES.Q2 | 0.7% y/y | |
| BOE-NOV | Bank of England (2026) Monetary Policy Summary and Minutes, November 2026 (5 Nov) | A | Extract read | ES.Q2, S2.Q8, exemplar | Decision, vote, guidance | Page gives CPI 3.5% (Sep); the BoE rates page 3.6% is unresolved |
| RBA-NOV | Reserve Bank of Australia (2026) Media Release 2026-30, 3 Nov | A | Extract read | ES.Q2, S2.Q8, exemplar | Decision, vote, guidance | No inflation figure on the page; no meeting date |
| WATC | Western Australian Treasury Corporation (2026) RBA Update November 2026 | A/C | Extract read | S1.Q1, exemplar | Market reaction to the RBA | No timestamps |
| BIS-TRI | Bank for International Settlements (2025) OTC foreign exchange turnover in April 2025 (30 Sep) | A | Extract read | S1.Q6 | Triennial Survey headline figures | Turnover, not spreads; preliminary data; tables not seen |
| BIS-B90 | Aquilina, Lombardi, Schrimpf and Sushko (2024) The market turbulence and carry trade unwind of August 2024, BIS Bulletin No. 90 | A/C | Extract read (full PDF text) | ES.Q4, S1.Q3, S2.Q6, exemplar | Event study of one episode | One episode; estimate biased down; JPY 40 trillion appears both as headline and as the yen-loan figure |
| CHEUNG19 | Cheung, Chinn, Garcia Pascual and Zhang (2019) Exchange rate prediction redux, JIMF 95:332-362 | B | Extract read (to Appendix C) | S1.Q1, S1.Q2, S1.Q7 | Out-of-sample, rolling regressions, 1983 to 2014 data | Horizon starts at one quarter; no AUD or CNY; 2019 is older than five years, so say so in the text |
| DANIEL17 | Daniel, Hodrick and Lu (2017) The carry trade: risks and drawdowns, Critical Finance Review 6(2):211-262 | B | Extract read (to Section 7) | S1.Q3, ES.Q5 | G10 carry returns and drawdowns | Months-long portfolios; 2017 is older than five years |
| WESTPAC | Westpac (2026) Market Outlook, November 2026 | C | Via assistant | ES.Q3 | AUD forecast path | Market-maker; interested view |
| PRESS | Goldman Sachs, J.P. Morgan, Deutsche Bank and Commerzbank views via exchangerates.org.uk, Pound Sterling Live, FX Tribune, FXStreet; CNBC and Reuters; Babypips; Trading Economics; Newsquawk; Nikkei via Matrix News; WiseVoter; Caixin; Bloomberg | C/D | Extract or via assistant | Pointers and rank D figures | | Cite only as "reported by"; replace with primary where obtained |

## Verification pass 1 (1 December 2026)
Ten sources were re-fetched with WebFetch and saved in `sources/` (index: `sources/_index.md`). Each is a model-processed extract, not a verbatim copy. Results against the first run:

| Claim in the first run | Result |
|---|---|
| Fed H.10 "23 Nov" values | **Not in the fetched table** (ends 20 Nov). Replaced by 20 Nov values; E01, E10, E11 revised |
| Daniel et al.: drawdowns above 10% for some trades | **Unverified** (drawdown section not in the extract) |
| Daniel et al. third author "Lu Y" | **Corrected** to Lu Z (Zhongjin Lu) |
| Cheung et al. currencies | **Narrower**: CAD, GBP, JPY, CHF, EUR only; no AUD or CNY; one-quarter minimum horizon confirmed |
| BIS CNY share 8.8% | Extract gives **8.5% (preliminary)**; vintages differ; USD/CNY pair share 8.1% |
| BIS yen carry about JPY 40 trillion | Confirmed as the headline estimate, biased down; the same number is also the yen-loan figure; components overlap |
| BoE: Bank Rate 4%, vote 8 to 1, CPI 3.5% | Confirmed; the 3.6% on the BoE rates page remains unresolved |
| RBA: 4.85%, vote 6 to 3, dropped tightening bias | Decision and vote confirmed from the release; the dropped wording is from WATC, not shown in the release extract |
| WATC: 3-year yield 4.86% to 4.77%; AUD/USD 0.7001 to 0.6976 | Confirmed in the WATC extract; no timestamps |
| ECB: deposit rate 2.50%, September HICP 3.8%, "not sufficient" | Rate and HICP confirmed. The account says **some** members judged tightening not sufficient and **others** the opposite; the run's one-sided quote is corrected in ES.Q2 below |
| BLS October CPI +0.4% m/m, no 12-month figure | Confirmed. September 3.7% not seen |
| Eurostat October HICP 4.0% | **Unverified** (redirect); the ECB account's September 3.8% is the only euro-area figure confirmed |

Still to retrieve by the author: Eurostat, BLS Employment Situation, Statistics Bureau of Japan, NBS, official event calendars, and the full PDFs of the ten sources above (`docs/fetch_list.md`).

## Reference list (RMIT Harvard, provisional)
Not final: nothing here is cited in the report until the author or cite-audit has opened the source in full. Initials and access dates are to be confirmed on retrieval; none is filled in from memory.

- Aquilina M, Lombardi M, Schrimpf A and Sushko V (2024) 'The market turbulence and carry trade unwind of August 2024', *BIS Bulletin* No. 90, Bank for International Settlements, 27 August. [URL https://www.bis.org/publications/bulletin-90-market-turbulence-and-carry-trade-unwind-august-2024.pdf; access date to be confirmed on opening the original]
- Bank for International Settlements (2025) *OTC foreign exchange turnover in April 2025*, BIS Triennial Central Bank Survey, 30 September. [URL https://www.bis.org/statistics/rpfx25_fx.htm; access date to be confirmed]
- Bank of England (2026) *Monetary Policy Summary and Minutes, November 2026*, 5 November. [URL https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2026/november-2026; access date to be confirmed on opening the original]
- Cheung Y-W, Chinn MD, Garcia Pascual A and Zhang Y (2019) 'Exchange rate prediction redux: new models, new data, new currencies', *Journal of International Money and Finance*, 95:332-362. [doi:10.1016/j.jimonfin.2018.03.010 per the fetched paper; confirm on the original]
- Daniel K, Hodrick RJ and Lu Z (2017) 'The carry trade: risks and drawdowns', *Critical Finance Review*, 6(2):211-262, doi:10.1561/104.00000051. [initials per the fetched paper (Kent Daniel, Robert J. Hodrick, Zhongjin Lu); confirm on the original]
- European Central Bank (2026) *Account of the monetary policy meeting of 28-29 October 2026*, 26 November. [URL https://www.ecb.europa.eu/press/accounts/2026/html/ecb.mg261126~ccf28c8071.en.html; access date to be confirmed on opening the original]
- Reserve Bank of Australia (2026) *Statement by the Monetary Policy Board: Monetary Policy Decision*, Media Release 2026-30, 3 November. [URL https://www.rba.gov.au/media-releases/2026/mr-26-30.html; access date to be confirmed on opening the original]

## Base-knowledge exceptions (concept only; recorded per the age rule)
Meese and Rogoff (1983) on the random-walk benchmark; Andersen, Bollerslev, Diebold and Vega (2003) on announcement surprises; Barber and Odean (2000) on over-trading. None has been opened. Use only after the author retrieves it and only for the concept, with a current source for any claim about present conditions.

### Added 9 December 2026: payrolls consensus (retrieval R1, consensus part)
- Butters J (2026) 'Total nonfarm payrolls for November 2026 are projected to rise by 90,000', *FactSet Insight*, 3 December, accessed 9 December 2026. https://insight.factset.com/total-nonfarm-payrolls-for-november-2026-are-projected-to-rise-by-90000. Rank C (data provider's survey with stated sample: 25 estimates, median 90,000, range 70,000 to 210,000; unemployment 4.1%, 24 estimates). Replaces the planned Reuters relay, which was never saved and is blocked from the cloud session. Extract: `sources/FACTSET-NFP-NOV26_consensus_2026-12-03.txt`.

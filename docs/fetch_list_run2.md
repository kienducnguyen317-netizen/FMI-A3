# Fetch list: research run 2 (sources to retrieve)

Prepared 8 December 2026 from `docs/ASM3_research_return_run2.md`. Assignment: BAFI3182 ASM3 group FX report (Practical case 5; US payrolls, 4 December 2026). Save as `docs/fetch_list_run2.md` on `report-build`, beside the run 1 list `docs/fetch_list.md`.

**Lean: official-led**, as in run 1. The report rests on dated facts (BLS release, Fed and BoJ pricing, PBoC fixings, MoF data), so official and primary sources are fetched first. Peer-reviewed research comes second, for mechanisms and theory.

**This session could not read in full:** journal publisher sites (paywalled), CME FedWatch history, CFETS, the BoJ speech archive, the SCMP article body. For every journal article, only the abstract was read. Each item below is fetched by the author, saved under `sources/` with the file name given, and Claude then writes the `.txt` extract and indexes it in `sources/_index.md`. **Nothing is cited or evaluated until it has been read in full.**

**Ranks:** 1 = peer-reviewed research and official or primary reports (shared) | 2 = professional analysis and working papers | 3 = news and aggregators (pointer only) | 4 = not citable.
**Age limits (due 18 December 2026):** preferred 2021 or later; research ceiling 2016 (only when nothing newer measures the claim); older items are recorded base-knowledge exceptions, cited for the concept only.

**Rows from `docs/fetch_list.md` that this list resolves or narrows:** 9 (Miranda-Agrippino and Rey: now B10), 10 (spillovers to managed currencies: partly, B11; gap remains), 13 (PBoC rules: A6, B7), 14 (calendars: FOMC confirmed 8 to 9 Dec; BoJ 17 to 18 Dec; ECB date still open), 15 (event study: B1 to B5), 16 (Barber and Odean: C11).

---

## Priority A: official and primary data (rank 1): TO FETCH

These settle the event facts. A1 to A4 are the most urgent: they replace market-news relays that the report must not rely on.

| # | Item | URL or where to find it | Save as | What it settles |
|---|---|---|---|---|
| A1 | CME Group FedWatch (or QuikStrike) history: December 2026 FOMC probabilities and 2027 path, closes of 3 and 4 December 2026 | https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html (screenshots with the date visible if no export) | `sources/A1_CME-FedWatch_2026-12-03_04.pdf` | S2.Q3: pricing before and after the release; replaces relayed 98% and "completely priced in". Rank 1 (primary market data) |
| A2 | CFETS USD/CNY central parity, 30 November to 8 December 2026 | https://www.chinamoney.com.cn/english/ (central parity history) | `sources/A2_CFETS-fixing_2026-11-30_12-08.pdf` | S2.Q2: confirms inferred dates; adds 7 and 8 December (not found) |
| A3 | BLS Employment Situation, November 2026, full PDF (Tables A-1, B-1, B-3, B-8, Summary tables A and B) | https://www.dol.gov/newsroom/economicdata/empsit_12042026.pdf | `sources/A3_BLS-EMP-NOV26.pdf` | S2.Q1: labour force -178,000 and participation 61.8% (press figures) checked in Table A-1 |
| A4 | US Treasury daily par yield curve, 3 and 4 December 2026 | https://home.treasury.gov/resource-center/data-chart-center/interest-rates | `sources/A4_UST-yields_2026-12-03_04.pdf` | S2.Q3: confirms 2-year -8 bp (4.781%) and 10-year -8 bp (4.995%) |
| A5 | Federal Reserve H.10 weekly release dated 7 December 2026 (or FRED DTWEXBGS refreshed) | https://www.federalreserve.gov/releases/h10/ | `sources/A5_FED-H10_2026-12-07.pdf` | ES.Q1: broad dollar for 30 Nov to 4 Dec (series ended 27 Nov at fetch) |
| A6 | A current PBoC or CFETS page restating the ±2% band and the central parity method | Located 8 Dec by search (blocked here; author to open and save as PDF): (1) band rule, PBC notice of 14 July 2014 https://www.pbc.gov.cn/english/130721/2025080815062373819/index.html ; (2) 11 Aug 2015 announcement on the central parity https://www.pbc.gov.cn/english/130721/2025080815064585842/index.html ; (3) PBC article "Toward a More Market-based RMB Exchange Rate Formation Mechanism" http://www.pbc.gov.cn/en/3688259/3689029/3982923/4081273/index.html | `sources/A6_PBOC-band-rule.pdf` | S1.Q3: current wording of the rule (the 2014 announcement is the original) |
| A7 | Bank of Japan, Governor Ueda speech, Nagoya, 30 November 2026 (text) | https://www.boj.or.jp/en/ (Speeches and statements) | `sources/A7_BOJ-Ueda-speech_2026-11-30.pdf` | S2.Q3, ES.Q2: primary wording of the December hike signal |
| A8 | MoF quarterly intervention tables: 2022 Q3 and Q4; 2024 Q2 and Q3; 2026 Q2 and Q3 | https://www.mof.go.jp/english/policy/international_policy/reference/feio/ | `sources/A8_MOF-FXI_2022-2026.pdf` | S1.Q4: official dates and amounts (2026 Q3 already located: JPY 15,399.3 bn) |
| A9 | ECB Governing Council meeting calendar 2026 (December date) | https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html | `sources/A9_ECB-calendar-2026.pdf` | ES.Q2: meeting date (only projections date 17 Dec confirmed) |
| A10 | FOMC minutes, 27 to 28 October 2026 | https://www.federalreserve.gov/monetarypolicy/files/fomcminutes20261028.pdf | `sources/A10_FOMC-minutes_2026-10-28.pdf` | ES.Q2: Fed stance before the window; policy-path pricing |

---

## Priority B: peer-reviewed research, paywalled (rank 1): TO FETCH

Fetch the journal version through the RMIT Library. Where an open working-paper or accepted version exists (Priority C), read that first to decide whether the item is worth keeping; a cited claim still needs the journal version unless both Claude and the author cannot get it (then record the swap under "Replaced or unreachable").

**Ranking (author, 8 Dec 2026): fetch the seven "Now" items directly from the RMIT Library (no C-first step); four B items are covered by their free accepted versions; the rest wait until the core papers are read.** Also download, with no B version: C7 (Norges Bank 2026), C21 (Hecht and Lampenius 2023), C11 (Barber and Odean), C14 (Bonaparte and Cooper), plus C10, C12, C13, C20.

| # | Need | Item | URL or where to find it | Save as | What it settles |
|---|---|---|---|---|---|
| B2 | **Now** (S2.Q4) | Gürkaynak RS, Kısacıkoğlu B and Wright JH (2020) 'Missing events in event studies', *American Economic Review*, 110(12):3871-3912 | doi:10.1257/aer.20181470 | `sources/B2_GKW20.pdf` | S2.Q4: non-headline content moves prices (mixed release); check whether FX is covered |
| B3 | **Use C3 instead** (journal version not retrievable, author 8 Dec; S2.Q4, S1.Q2) | Stavrakeva V and Tang J (2024) 'A fundamental connection: exchange rates and macroeconomic expectations', *Review of Economics and Statistics*, in press (volume and pages to be confirmed on retrieval) | doi:10.1162/rest_a_01520 | `sources/B3_STAV24.pdf` | S2.Q4: drift via response to past news; S1.Q2 |
| B1 | **Now** (S2.Q4) | Andersen TG, Bollerslev T, Diebold FX and Vega C (2003) 'Micro effects of macro announcements: real-time price discovery in foreign exchange', *American Economic Review*, 93(1):38-62 | doi:10.1257/000282803321455151 | `sources/B1_ABDV03.pdf` | S2.Q4: speed of reaction; bad news larger than good news (EUR, JPY). Age exception: base knowledge, announcement-effect theory |
| B8 | **Now** (S1.Q2) | Ca' Zorzi M and Rubaszek M (2020) 'Exchange rate forecasting on a napkin', *Journal of International Money and Finance*, 104 (article number and doi to be confirmed on retrieval) | ScienceDirect via RMIT Library | `sources/B8_CAZORZI20.pdf` | S1.Q2: PPP beats random walk only at longer horizons |
| B9 | **Now** (S1.Q2) | Eichenbaum M, Johannsen BK and Rebelo S (2021) 'Monetary policy and the predictability of nominal exchange rates', *Review of Economic Studies*, 88(1):192-228 | doi:10.1093/restud/rdaa024 | `sources/B9_EICHEN21.pdf` | S1.Q2: predictability only beyond two years, regime-dependent |
| B7 | **Now** (S1.Q3) | Jermann UJ, Wei B and Yue VZ (2022) 'The two-pillar policy for the RMB', *Journal of Finance*, 77(6):3093-3140 | doi:10.1111/jofi.13178 | `sources/B7_JWY22.pdf` | S1.Q3: fixing rule and counter-cyclical factor; how the model-estimate gap is read |
| B13 | **Now** (S1.Q5) | Adam TR, Fernando CS and Salas JM (2017) 'Why do firms engage in selective hedging?', *Journal of Banking and Finance*, 77:269-282 | ScienceDirect via RMIT Library (doi to be confirmed on retrieval) | `sources/B13_ADAM17.pdf` | S1.Q5: timing a hedge is speculation with little evidence of value |
| B12 | Use C10 instead | Menkhoff L, Sarno L, Schmeling M and Schrimpf A (2016) 'Information flows in foreign exchange markets', *Journal of Finance*, 71(2):601-634 | doi:10.1111/jofi.12378 | `sources/B12_MENKHOFF16.pdf` | S1.Q2: short-horizon exception (order flow). Age: 2016, at the ceiling; no newer order-flow study found |
| B14 | Use C20 instead | Brown GW, Crabb PR and Haushalter D (2006) 'Are firms successful at selective hedging?', *Journal of Business*, 79(6):2925-2949 (details to be confirmed on retrieval) | JSTOR via RMIT Library | `sources/B14_BROWN06.pdf` | S1.Q5: small gains from selective hedging. Age exception: base evidence |
| B17 | Use C12 instead | Heimer R and Simsek A (2019) 'Should retail investors' leverage be limited?', *Journal of Financial Economics*, 132(3):1-21 (accepted version open) | doi:10.1016/j.jfineco.2018.10.017 | `sources/B17_HEIMER19.pdf` | S2.Q5: retail FX losses fall when trading falls |
| B18 | Use C13 instead | Hayley S and Marsh IW (2016) 'What do retail FX traders learn?', *Journal of International Money and Finance*, 64:16-38 (accepted version open) | doi:10.1016/j.jimonfin.2016.02.001 | `sources/B18_HAYLEY16.pdf` | S2.Q5: retail FX traders lose on average, even with experience. Age: 2016, at the ceiling |
| B4 | Later, only if a core paper falls short | Fatum R, Hutchison M and Wu T (2012) 'Asymmetries and state dependence', *Journal of the Japanese and International Economies*, 26(4):542-560 | doi:10.1016/j.jjie.2012.08.004 | `sources/B4_FATUM12.pdf` | S2.Q4: asymmetry in JPY/USD. Age exception: base knowledge, older than 2016 |
| B5 | Later, only if a core paper falls short | Evans MDD and Lyons RK (2008) 'How is macro news transmitted to exchange rates?', *Journal of Financial Economics*, 88(1):26-50 | doi:10.1016/j.jfineco.2007.06.001 | `sources/B5_EVANS08.pdf` | S2.Q4: gradual transmission through order flow. Age exception: base knowledge |
| B6 | Later, optional | Laakkonen H and Lanne M (2009) 'Asymmetric news effects on exchange rate volatility', *Studies in Nonlinear Dynamics and Econometrics*, 14(1) | doi:10.2202/1558-3708.1637 | `sources/B6_LAAK09.pdf` | S2.Q4: good vs bad news, EUR/USD volatility. Age exception; optional |
| B15 | Later, only if a core paper falls short | Stulz RM (1996) 'Rethinking risk management', *Journal of Applied Corporate Finance* (volume and pages to be confirmed on retrieval) | Wiley via RMIT Library | `sources/B15_STULZ96.pdf` | S1.Q5: when selective hedging can add value. Age exception: base theory |
| B16 | Later; prefer a newer study (E4) | Funke M and others (2015) journal version of BIS WP 492 on the CNH-CNY differential (reportedly *Journal of International Money and Finance*; authors and details to be confirmed on retrieval) | to be found | `sources/B16_FUNKE15.pdf` | S1.Q3: CNH-CNY link, peer-reviewed. Age: 2015, beyond the ceiling; use only if no newer study is found |
| B10 | Later, should-have question (ES.Q4) | Miranda-Agrippino S and Rey H (2020) 'U.S. monetary policy and the global financial cycle', *Review of Economic Studies*, 87(6):2754-2776 (accepted version open, CC-BY) | doi:10.1093/restud/rdaa019 | `sources/B10_MAR20.pdf` | ES.Q4: spillover framework (run 1 row 9) |
| B11 | Later, should-have question (ES.Q4) | *Open Economies Review* article on US and PRC monetary spillovers in Asia (authors, year, volume to be confirmed on retrieval) | doi:10.1007/s11079-022-09695-1 | `sources/B11_OER-spillovers-Asia.pdf` | ES.Q4: US shocks barely move emerging Asian real exchange rates (front matter missing in the fetched text) |

---

## Priority C: open copies to download now (working papers and accepted versions)

Download these first; Claude reads them and reports which B items are worth retrieving. Working papers are rank 2 unless they are the accepted version of a B item.

| # | Item | Direct URL | Save as | Use |
|---|---|---|---|---|
| C1 | ABDV03 working paper (NBER w8959) | https://www.nber.org/system/files/working_papers/w8959/w8959.pdf | `sources/C1_ABDV03_nber.pdf` | Read before B1 |
| C2 | GKW20 working paper (NBER w25016) | http://www.nber.org/papers/w25016.pdf | `sources/C2_GKW20_nber.pdf` | Read before B2 |
| C3 | STAV24 accepted version (LBS) | https://lbsresearch.london.edu/id/eprint/3970/1/A_Fundamental_Connection_Exchange_Rates_and_Macroeconomic_Expectations.pdf | `sources/C3_STAV24_accepted.pdf` | Can stand for B3 once the final citation is confirmed |
| C4 | Evans and Lyons (NBER w9433) | https://www.nber.org/papers/w9433.pdf | `sources/C4_EVANS08_nber.pdf` | Read before B5 |
| C5 | Fatum, Hutchison and Wu (Dallas Fed WP 49) | https://www.dallasfed.org/-/media/documents/research/international/wpapers/2010/0049.pdf | `sources/C5_FATUM12_wp.pdf` | Read before B4 |
| C6 | Goldberg and Grisse (2013), NY Fed Staff Report 626 | https://www.newyorkfed.org/research/staff_reports/sr626.pdf | `sources/C6_GOLD13.pdf` | S2.Q4: time variation; rank 2 |
| C7 | Gerdrup, Hallerud and Maffei-Faccioli (2026), Norges Bank Staff Memo 5/2026 | https://www.norges-bank.no/contentassets/1da9f16a950d4dba9e5b1f32865cacd5/staff-memo-5-2026-macroeconomic-news.pdf | `sources/C7_NB-MEMO26.pdf` | S2.Q4: current USDEUR evidence; rank 2 |
| C8 | Ca' Zorzi and Rubaszek (ECB WP 2151) | https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2151.en.pdf | `sources/C8_CAZORZI20_ecb.pdf` | Read before B8 |
| C9 | Eichenbaum, Johannsen and Rebelo (NBER w23158) | https://www.nber.org/papers/w23158.pdf | `sources/C9_EICHEN21_nber.pdf` | Read before B9 |
| C10 | Menkhoff et al. accepted version | https://core.ac.uk/download/286027911.pdf | `sources/C10_MENKHOFF16_accepted.pdf` | Can stand for B12 |
| C11 | Barber and Odean (2000), author copy | https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/Individual_Investor_Performance_Final.pdf | `sources/C11_BARBER00.pdf` | S2.Q5 (run 1 row 16). Age exception: base knowledge |
| C12 | Heimer and Simsek accepted version (MIT) | https://dspace.mit.edu/bitstream/1721.1/134174/2/w24176.pdf | `sources/C12_HEIMER19_accepted.pdf` | Can stand for B17 |
| C13 | Hayley and Marsh accepted version (City) | https://openaccess.city.ac.uk/id/eprint/15691/1/Learning.pdf | `sources/C13_HAYLEY16_accepted.pdf` | Can stand for B18 |
| C14 | Bonaparte and Cooper (2010), NBER w16022 | https://www.nber.org/papers/w16022.pdf | `sources/C14_BONAP10.pdf` | S2.Q5 counter-evidence; rank 2 |
| C15 | Jermann, Wei and Yue, conference version | https://conference.nber.org/conf_papers/f125274/f125274.pdf | `sources/C15_JWY22_conf.pdf` | Read before B7 |
| C16 | Funke et al. (2015), BIS WP 492 | https://www.bis.org/publ/work492.pdf | `sources/C16_FUNKE15_bis.pdf` | S1.Q3; confirm authors on the PDF |
| C17 | Cheung, Hui and Tsang (2017), BOFIT DP 7/2017 | https://publications.bof.fi/bitstream/10024/48570/1/dp0717.pdf | `sources/C17_CHEUNG17_bofit.pdf` | S1.Q3: CNH as a determinant of the fixing |
| C18 | Bahaj and Reis (2026), LSE working paper | https://personal.lse.ac.uk/reisr/papers/99-anatomypeg.pdf | `sources/C18_BAHAJ26.pdf` | S1.Q3: current CNH evidence; rank 2 |
| C19 | Adam, Fernando and Salas, working paper | https://www.wiwi.hu-berlin.de/en/Professorships/bwl/finance/Archiv/workingpapers/why-do-firms-engage-in-selective-hedging.pdf | `sources/C19_ADAM17_wp.pdf` | Read before B13 |
| C20 | Brown, Crabb and Haushalter, open copy | https://core.ac.uk/download/482072983.pdf | `sources/C20_BROWN06.pdf` | Can stand for B14; confirm details |
| C21 | Hecht and Lampenius (2023), *JRFM* 16(8):359 (open access, peer-reviewed) | https://digitalcollection.zhaw.ch/bitstream/11475/29702/3/2023_Hecht-Lampenius_Foreign-exchange-exposure-management_jrfm.pdf | `sources/C21_HECHT23.pdf` | S1.Q5: FX-specific selective hedging; rank 1 |
| C22 | Fatum, Yamamoto and Chen (2023), HIAS-E-132 | https://ies.keio.ac.jp/upload/20231024econo_Yamamoto_WP.pdf | `sources/C22_FATUM23.pdf` | S1.Q4: trend effect of the 2022 interventions; rank 2 |
| C23 | Miranda-Agrippino and Rey, NBER w21722 | https://www.nber.org/system/files/working_papers/w21722/w21722.pdf | `sources/C23_MAR20_nber.pdf` | Read before B10 |
| C24 | Laakkonen and Lanne, MPRA 8296 | https://mpra.ub.uni-muenchen.de/8296/1/MPRA_paper_8296.pdf | `sources/C24_LAAK09_mpra.pdf` | Read before B6 |

---

## Exemplar (structure only, not evidence)

| # | Item | URL | Save as | Use |
|---|---|---|---|---|
| X1 | Deutsche Bundesbank (2026) Monthly Report, January 2026, 'What determines the exchange rate movements of the euro against the US dollar?' | https://publikationen.bundesbank.de/content/972880 | `sources/X1_BBK-MR-2026-01_EURUSD.pdf` | R31 genre model: event-study presentation of EUR/USD reactions to US data (blocked from the cloud session, 8 Dec) |

---

## Priority D: press items behind paywalls (rank 3, pointer only): TO FETCH if needed

| # | Item | URL | Save as | Use |
|---|---|---|---|---|
| D1 | South China Morning Post (Dec 2026) 'Why Japan may wait before stepping in as yen weakens beyond key level' | https://scmp.com/economy/global-economy/article/3376550/why-japan-may-wait-stepping-yen-weakens-beyond-key-level | `sources/D1_SCMP-yen-timing.pdf` | S2.Q3: dated view that intervention waits for the Fed; interpretation only |
| D2 | South China Morning Post article with the 6.7146 fixing (date unknown) | https://scmp.com/economy/policy/article/3372944/yuan-fixing-trimmed-despite-four-year-high-offshore-beijing-manages-pace-appreciation | `sources/D2_SCMP-fixing.pdf` | Date it, or drop it; conflicts with the 4 Dec fixing of 6.7050 |

---

## Still to be found (no candidate located in run 2)

| # | Need | Question |
|---|---|---|
| E1 | A peer-reviewed study testing a release whose headline and unemployment rate point in opposite directions | S2.Q4 |
| E2 | A peer-reviewed study of US policy transmission to the CNY level under the fixing regime (run 1 row 10 remains open) | ES.Q4 |
| E3 | A peer-reviewed study of the 2024 or 2026 yen interventions, or of intervention near round-number levels | S1.Q4 |
| E4 | A newer (2021 to 2026) peer-reviewed study of the CNH-CNY link to replace B16 | S1.Q3 |

---

## Already retrieved

**8 Dec 2026, Priority B (journal versions, read in full):** B1, B2, B7, B8, B9, B13; B3 via its accepted manuscript C3 (published 2026, REStat 108(5), pp. 1332-1348). Extracts and index in `sources/`.


Official pages read in run 2 as stored or live copies (open the original before citing; save a PDF or screenshot beside the extract): BLS Employment Situation November 2026 (web version); FRED DTWEXBGS to 27 November; ECB Lagarde ECON hearing 30 November; Reuters FX wrap 4 December (via Kitco); Pound Sterling Live 4 December. Located but read only as search extracts: FOMC statements of 16 September and 28 October; MoF Q3 2026 intervention table and 3 August statement; MoF note of the 3 December call; ISM Services November; PBoC 2014 band announcement.

## Replaced or unreachable

| Item | Status | Substitute | Note |
|---|---|---|---|
| B3 Stavrakeva and Tang (2024), *Review of Economics and Statistics* | Not retrievable by the author (8 Dec 2026) | C3, the authors' accepted manuscript (LBS Research Online) | Same paper, not a lower-ranked source. Cite the journal article (doi:10.1162/rest_a_01520) with volume, issue and pages confirmed from the publisher page or the DOI landing page; check any quoted wording or page number against the accepted version only, and say so if quoting |

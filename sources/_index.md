# Source extracts: index and status

Created 1 December 2026. Each `.txt` file is a model-processed extract of a web page or PDF fetched with WebFetch: numbers as returned, narrative paraphrased, truncation noted at the foot. They are **not verbatim copies and not read in full by the author**. Under the source rules, a claim is cited only after the author (or cite-audit) has opened the original; save the PDF or a screenshot beside each file as the record.

| Key | File | Source | Rank | Gaps |
|---|---|---|---|---|
| BIS-TRI | `BIS-TRI_otc_fx_turnover_april2025.txt` | BIS Triennial Survey 2025, OTC FX turnover | A | Tables, graphs and annex missing; preliminary data |
| BIS-B90 | `BIS-B90_carry_trade_unwind_aug2024.txt` | BIS Bulletin No. 90 (2024) | A/C | Charts missing |
| BOE-NOV | `BOE-NOV_mpc_summary_2026-11-05.txt` | BoE MPC summary and minutes, November 2026 | A | Monetary Policy Report not included |
| RBA-NOV | `RBA-NOV_mr-26-30_2026-11-03.txt` | RBA Media Release 2026-30 | A | No time of release; no next meeting date |
| ECB-ACC | `ECB-ACC_account_oct2026_pub2026-11-26.txt` | ECB account, 28-29 October 2026 | A | Join between two fetch passes |
| CHEUNG19 | `CHEUNG19_exchange_rate_prediction_redux.txt` | Cheung et al. (2019), JIMF | B | Appendix C partial, D missing |
| DANIEL17 | `DANIEL17_carry_trade_risks_drawdowns.txt` | Daniel, Hodrick and Lu (2017), Critical Finance Review | B | Drawdown section, conclusion and references missing |
| FED-H10 | `FED-H10_weekly_release_2026-11-23.txt` | Federal Reserve H.10 weekly release | A | Values end 20 Nov |
| BLS-CPI | `BLS-CPI_oct2026_release.txt` | BLS CPI, October 2026 | A | Truncated in Table 2 |
| WATC | `WATC_rba_update_2026-11-03.txt` | WA Treasury Corporation RBA update | A/C | No timestamps |

**Not fetched:** Eurostat euro-area HICP (the server redirected to an error page); BLS Employment Situation; Statistics Bureau of Japan; NBS China; the FOMC, ECB and BoJ calendars; every item the research run listed as pending retrieval (fetch list rows 9 to 21); RBA Media Release 2025-02 (the 7 to 8 December meeting date).

See `docs/ASM3_research_return.md`, "Verification pass 1", for the claims these extracts confirm, correct or leave unverified.

## Run 2, Priority A (uploaded by the author 8 Dec 2026; originals in `fetch_pA/`, read in full)

| Key | File | Source | Rank | Gaps |
|---|---|---|---|---|
| BLS-EMP-NOV26 | `BLS-EMP-NOV26_employment_situation_2026-12-04.txt` | BLS Employment Situation, November 2026 (USDL-26-1747) | A | Consensus not in source |
| TREAS-YC | `TREAS-YC_daily_par_yields_2026-12.txt` | US Treasury daily par yields, 1 to 7 Dec 2026 | A | Closes only |
| CFETS-FIX | `CFETS-FIX_central_parity_2026-11-09_12-08.txt` | CFETS central parity, 9 Nov to 8 Dec 2026 | A | No model estimates |
| FED-H10B | `FED-H10_data_to_2026-12-04.txt` | Fed H.10 data file of 7 Dec 2026 (broad dollar to 4 Dec) | A | Bilateral rates ND after 23 Nov; base-year label to check |
| FOMC-OCT26 | `FOMC-MIN_minutes_2026-10-28.txt` | FOMC minutes, 27 to 28 Oct 2026 | A | |
| BOJ-UEDA26 | `BOJ-UEDA_speech_nagoya_2026-11-30.txt` | Ueda speech, Nagoya, 30 Nov 2026 | A | Does not name December |
| AV-DOC | `AV-DOC_api_documentation_2026-12-14.txt` | Alpha Vantage API documentation (FX_DAILY, latest 100 bars); cited n.d.-a | provider | No request limits on the page |
| AV-SUP | `AV-SUP_customer_support_2026-12-14.txt` | Alpha Vantage customer support (free tier 25 requests a day); cited n.d.-b | provider | No per-minute limit |
| BOJ-HOME | `BOJ-HOME_2026-12-14.txt` | Bank of Japan home page, 14 Dec 2026 (speech record) | A | Confirms the Ueda speech listing only |
| MOF-FXI | `MOF-FXI_intervention_1991-2026.txt` | MoF intervention operations to Sep 2026 | A | No intervention rates published |
| ECB-CAL | `ECB-CAL_governing_council_schedule_2026-27.txt` | ECB meeting schedule | A | |
| PBOC-2014 | `PBOC-2014_notice_interbank_prices_band.txt` | PBC notice, 14 Jul 2014 (2% band, fixing method) | A | March 2014 widening announcement not held |
| CME-FW | `CME-FW_fedwatch_dec2026_meeting_2026-12-08.txt` | CME FedWatch, 9 Dec 2026 meeting, as of 8 Dec 05:40 CT (now, 1 day, 1 week, 1 month) | A (market data) | 2027 meetings not captured |
| PBOC-2015 | `PBOC-2015_central_parity_announcement.txt` | PBC announcement, 11 Aug 2015 | A | No counter-cyclical factor |

## Run 2, Priority B (journal versions; uploaded by the author 8 Dec 2026; originals in `priority_B/`, read in full)

| Key | File | Source | Rank | Gaps |
|---|---|---|---|---|
| CAZORZI20 | `CAZORZI20_exchange_rate_forecasting_napkin.txt` | Ca' Zorzi and Rubaszek (2020), JIMF 104 | 1 | Monthly data to 2017; no CNY |
| EICHEN21 | `EICHEN21_monetary_policy_predictability.txt` | Eichenbaum, Johannsen and Rebelo (2021), REStud 88(1) | 1 | Horizons above two years only |
| ABDV03 | `ABDV03_micro_effects_macro_announcements.txt` | Andersen et al. (2003), AER 93(1) | 1 | 1992-98; age exception |
| GKW20 | `GKW20_missing_events_event_studies.txt` | Gürkaynak, Kısacıkoğlu and Wright (2020), AER 110(12) | 1 | Yields only, no FX |
| JWY22 | `JWY22_two_pillar_policy_rmb.txt` | Jermann, Wei and Yue (2022), JF 77(6) | 1 | Sample to 2020 |
| ADAM17 | `ADAM17_selective_hedging_gold_mining.txt` | Adam, Fernando and Salas (2017), JBF 77 | 1 | Gold, not FX |
| STAV26 | `STAV26_fundamental_connection_exchange_rates.txt` | Stavrakeva and Tang (2026), REStat 108(5) (accepted manuscript) | 1 | No journal page numbers |


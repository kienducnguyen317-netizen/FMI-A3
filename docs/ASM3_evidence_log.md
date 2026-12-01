# ASM3 evidence log

Use this when the assignment has no workbook, or when figures come from outside it (official statistics, market data, reports). **Every number in the report has a row here.** A number without a row does not go in the report.

Status: **VERIFIED** (seen in the primary source on the stated date), **REPORTED** (from research notes or press; check the primary before citing), **DERIVED** (calculated by a script or workbook from VERIFIED inputs; name the script or cell).

Data files: keep the original download untouched (`data/` is read-only once added) and record its source, URL, retrieval date, units and any rows dropped (not filled) in a provenance note or manifest beside it.

| ID | Number or claim | Value | Source (primary, with file path) | Retrieved / as at | Status | Used in |
|---|---|---|---|---|---|---|
| E01 | EUR/USD, AUD/USD, GBP/USD, USD/JPY, USD/CNY, 20 Nov 2026 (noon New York) | 1.0981; 0.6639; 1.3104; 158.76; 6.6770 | Federal Reserve H.10 weekly release of 23 Nov 2026, extract in `sources/FED-H10_weekly_release_2026-11-23.txt` (rank A; model-processed extract, check against the Fed page) | 1 Dec 2026 | REPORTED (seen in extract, not by the author) | Context; fee table; Section 1 |
| E01a | Superseded: the run's "23 Nov" values 1.0894; 0.6621; 1.3023; 159.28; 6.6643 | not found in the H.10 table | none | 1 Dec 2026 | WITHDRAWN: do not use | none |
| E01b | USD/CNY, H.10 via FRED series DEXCHUS: 20 Nov 2026 and 23 Nov 2026 | 6.6770; 6.6643 | `trading/charts/USDCNY_FRED-DEXCHUS_daily_20261123.csv` (author download of the FRED series, rank A source; file untouched) | Downloaded 1 Dec 2026 | VERIFIED (in the file) | Confirms E01's USD/CNY value for 20 Nov; the 23 Nov USD/CNY value withdrawn in E01a (6.6643) does exist in the H.10 series. Other pairs in E01a remain unconfirmed |
| E02 | Same pairs, 1 Sep 2026 | 1.1593; 0.7161; about 1.353; 160.03; 6.7202 | H.10 and CNBC/ECB cross (A/D); source column ambiguous, confirm date | 1 Sep 2026 | REPORTED | Context |
| E03 | DXY, 1 Sep and about 30 Nov 2026 | 99.57; 104.08 to 104.44 (+4.5% to +4.9%) | CNBC, Reuters relay, Babypips (rank D) | 30 Nov 2026 | REPORTED | Executive Summary chain (context) |
| E04 | Policy rates | US 3.75 to 4.00%; euro deposit 2.50%; Japan about 1.25%; China overnight 1.25%, 1-yr LPR 3.00%; UK 4.00%; Australia 4.85% | Official statements (BoE, RBA, ECB account) and press (rank A/D); see ES.Q2 | As at 1 Dec 2026 | REPORTED | Section 1; chain |
| E05 | Latest inflation | US 3.7% (Sep); euro area 4.0% (Oct); Japan 2.3% (Oct); China 0.7% (Oct); UK 3.5% (MPC) or 3.6% (BoE page); Australia not retrieved | BLS, Eurostat, Statistics Bureau of Japan, NBS, BoE (rank A) | As at 1 Dec 2026 | REPORTED; euro-area 4.0% and US 3.7% not seen in fetched sources; UK conflict open | Section 1 |
| E06 | CNY fixing 27 Nov 2026 against sell-side estimate | 6.7075 against 6.6604 | Newsquawk, Nikkei via Matrix News (rank D) | 27 Nov 2026 | REPORTED | Chain: local factor (CNY) |
| E07 | Scheduled events (ICT): US jobs 4 Dec 20:30; RBA 8 Dec 10:30; FOMC 10 Dec 02:00; US CPI 10 Dec 20:30; PBoC fix about 08:15 daily | As listed | BLS, RBA Media Release 2025-02 (A); FOMC time from secondary calendars (D) | 1 Dec 2026 | REPORTED; FOMC, NBS, ECB, BoJ unconfirmed | Event choice (D5) |
| E08 | Global OTC FX turnover April 2025; USD share of trades | USD 9.6 trillion a day; 89.2% | BIS Triennial Survey (rank A), extract read in `sources/BIS-TRI_otc_fx_turnover_april2025.txt`; preliminary data; CNY share 8.5% | 30 Sep 2025 | REPORTED (seen in extract) | Section 1 (primary task) |
| E09 | Yen carry positions before 5 Aug 2024 | About JPY 40 trillion (USD 250 billion), likely biased down | BIS Bulletin No. 90 (rank A/C), extract read in `sources/BIS-B90_carry_trade_unwind_aug2024.txt`; headline JPY 40 trillion, biased down, components overlap | 27 Aug 2024 | REPORTED (seen in extract) | Section 1 or 2 (carry risk), with the BIS hedge |
| E10 | Fee as a share of ticket (USD 10 assumed) | AUD min 0.15%; EUR min 0.09%; GBP min 0.08%; CNY min 0.07%; JPY min 0.03%; max tickets 0.011% to 0.018% | DERIVED from E01 (20 Nov rates) and case limits; fee rule unconfirmed (Q17) | 20 Nov 2026 rates | DERIVED | Risk rules (D4); Section 1 |
| E11 | Minimum primary tickets at 20 Nov rates | JPY 4, EUR 2, CNY 4 = 10; about USD 100 of fees | DERIVED from E01 (20 Nov rates) and case limits | 20 Nov 2026 rates | DERIVED | Table 1.1.1; D2 |

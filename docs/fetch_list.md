# ASM3 fetch list

Prepared 1 December 2026. Assignment: team FX trading report (Practical case 3, Corporation 3, China).

**Lean: official-led.** The report needs dated facts (central bank decisions, data releases, rates), so official and primary sources are fetched first; peer-reviewed research second (mechanisms and theory). Brief requirements override the lean (the brief sets none).

**Not reachable from the setup workspace:** the central bank, statistics and intergovernmental hosts (see `SETUP.md`). The author fetches each item and saves it under `sources/` (papers; Claude adds a plain-text extract) or `data/fetched/`.

**Ranks and age limits (due 18 December 2026):** rank 1 is shared by peer-reviewed research and official reports; preferred window 2021 to 2026; ceiling 2016 for research and findings, used only when nothing newer measures the claim; older only as a recorded base-knowledge exception (concept only). Data are the latest release. Nothing is cited or evaluated until read in full.

Sources Claude could not open (paywall, login, blocked site). The author retrieves each one and uploads it to `sources/` (papers; Claude adds a plain-text extract beside the PDF) or `data/fetched/` (reports, data, web pages). A listed source is not replaced with a lower-ranked one unless neither Claude nor the author can obtain it.

| # | Source (author, year, title) | Rank | Why it is needed (claim / section) | Link or DOI | Status (open / uploaded / unobtainable) |
|---|---|---|---|---|---|
| 1 (superseded by 9) | Rey (2015), global financial cycle and monetary policy independence (NBER working paper) | Peer-reviewed or working paper | Executive Summary: global-to-local transmission chain (#AoL1a) | candidate from the notebook; older than 10 years, so a recorded base-knowledge exception unless S1.Q2 or ES.Q5 finds a 2016 to 2026 source; confirm title and link | open |
| 2 | Kuttner (2001), Fed policy surprises and interest rates (Journal of Monetary Economics) | Peer-reviewed | Performance evaluation: judge the event by its surprise | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 3 | Brunnermeier, Nagel and Pedersen (2008), carry trades and currency crashes | Peer-reviewed | Strategy and lessons: JPY carry risk | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 4 | Meese and Rogoff (1983), empirical exchange rate models of the seventies | Peer-reviewed | Strategy: timing of primary purchases, limits of forecasts | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 5 | Bank for International Settlements (2025), Triennial Central Bank Survey (April 2025) | Official | Primary task: direct USD legs are the most liquid | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 6 | Barber and Odean (2000); Shefrin and Statman (1985) | Peer-reviewed | Lessons learned: over-trading, disposition effect (use one) | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 7 | Fama (1970) | Peer-reviewed | Strategy: technicals for timing, not direction | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 8 | Dated outlooks from at least three institutions on the team's pairs (FAQ Q9), and official calendars for the event chosen (FOMC, US employment report, US CPI, RBA, PBoC fixing) | Official / institutional | Strategy and event analysis | The team chooses and dates them | open |
| 9 | Miranda-Agrippino and Rey (2020), US monetary policy and the global financial cycle (Review of Economic Studies) | Peer-reviewed, within 10 years | ES.Q5: transmission framework; replaces Rey (2015), which is older than the 2016 ceiling | to be confirmed on retrieval | open |
| 10 | A peer-reviewed spillover study on managed currencies such as the CNY (2016 to 2026; for example Journal of International Economics or Journal of International Money and Finance) | Peer-reviewed | ES.Q5: does the framework hold for the CNY | to be found | open |
| 11 | IMF World Economic Outlook, October 2026; OECD Economic Outlook, November or December 2026 | Official | ES.Q3: institutional views on the dollar | to be found | open |
| 12 | Primary notes behind the Goldman Sachs, J.P. Morgan, Deutsche Bank and Commerzbank FX views (25 to 27 Nov 2026); dated USD/CNY and GBP views | Professional | ES.Q3: replace press relays | to be found (may need a client login) | open |
| 13 | PBoC and CFETS rules on central parity, the 2% band and the counter-cyclical factor; IMF China Article IV (latest) | Official | S1.Q4 | to be found | open |
| 14 | Official calendars: Federal Reserve FOMC 2026, ECB Governing Council, BoJ MPM schedule, NBS release calendar | Official | S2.Q1: confirm event dates and times | to be found | open |
| 15 | A 2016 to 2026 peer-reviewed event study of FX responses to FOMC and payroll surprises | Peer-reviewed | S2.Q6 | to be found | open |
| 16 | Heimer (2016), Review of Financial Studies, retail FX traders and the disposition effect; Barber and Odean (2000) (base knowledge, retail equities) | Peer-reviewed | S2.Q7: lessons; Barber and Odean is an age exception, concept only | to be confirmed | open |
| 17 | A peer-reviewed or central-bank study of execution scheduling, tranching or TWAP against lump-sum FX purchases, and of FX transaction costs (for example BIS Markets Committee) | Official or peer-reviewed | S1.Q7 | to be found | open |
| 18 | BIS Quarterly Review or IMF analysis (2021 to 2026) of episodes where the CNY fixing or corporate flows dominated USD moves | Official | ES.Q4 | to be found | open |
| 19 | ACI FX Global Code or a dealer quoting-convention glossary; RMIT Library Easy Cite Harvard guide (citing one's own earlier assessment) | Standards body; institution | X.Q1, X.Q4 | to be found | open |
| 20 | Exemplars for genres not yet found: post-trade performance attribution; transaction-cost analysis of execution; corporate treasury note on hedging a known foreign-currency payment | Professional | Exemplar review (R31) | to be found | open |
| 21 | Originals of the ten pages saved as extracts in `sources/` (see `sources/_index.md`): open each, save the PDF or a screenshot beside its extract, and confirm the figures the plan uses. Priority: FED-H10 (find the 23 Nov values or confirm they do not exist), DANIEL17 (drawdown section), BIS-TRI (final CNY share) | Official and peer-reviewed | Extracts are model-processed, not verbatim; nothing is cited until the original is read | see the register in the research return | open |
| 22 | Eurostat euro-area HICP, October 2026 (18 Nov release) and November flash (1 Dec); BLS Employment Situation (Oct) and CPI Table 4 (Sep 3.7%); Statistics Bureau of Japan CPI; NBS China CPI | Official | ES.Q2 inflation table; the first run's figures are unverified | to be found | open |

Rows 1 to 7 are candidates named in the notebook; rows 8 to 22 come from the research run of 1 December 2026. Claude has not read any listed source in full. Confirm each exists and says what the plan needs before citing (cite-audit does this).

# ASM3 fetch list

Prepared 1 December 2026. Assignment: team FX trading report (Practical case 3, Corporation 3, China).

**Lean: official-led.** The report needs dated facts (central bank decisions, data releases, rates), so official and primary sources are fetched first; peer-reviewed research second (mechanisms and theory). Brief requirements override the lean (the brief sets none).

**Not reachable from the setup workspace:** the central bank, statistics and intergovernmental hosts (see `SETUP.md`). The author fetches each item and saves it under `sources/` (papers; Claude adds a plain-text extract) or `data/fetched/`.

**Ranks and age limits (due 18 December 2026):** rank 1 is shared by peer-reviewed research and official reports; preferred window 2021 to 2026; ceiling 2016 for research and findings, used only when nothing newer measures the claim; older only as a recorded base-knowledge exception (concept only). Data are the latest release. Nothing is cited or evaluated until read in full.

Sources Claude could not open (paywall, login, blocked site). The author retrieves each one and uploads it to `sources/` (papers; Claude adds a plain-text extract beside the PDF) or `data/fetched/` (reports, data, web pages). A listed source is not replaced with a lower-ranked one unless neither Claude nor the author can obtain it.

| # | Source (author, year, title) | Rank | Why it is needed (claim / section) | Link or DOI | Status (open / uploaded / unobtainable) |
|---|---|---|---|---|---|
| 1 | Rey (2015), global financial cycle and monetary policy independence (NBER working paper) | Peer-reviewed or working paper | Executive Summary: global-to-local transmission chain (#AoL1a) | candidate from the notebook; older than 10 years, so a recorded base-knowledge exception unless S1.Q2 or ES.Q5 finds a 2016 to 2026 source; confirm title and link | open |
| 2 | Kuttner (2001), Fed policy surprises and interest rates (Journal of Monetary Economics) | Peer-reviewed | Performance evaluation: judge the event by its surprise | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 3 | Brunnermeier, Nagel and Pedersen (2008), carry trades and currency crashes | Peer-reviewed | Strategy and lessons: JPY carry risk | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 4 | Meese and Rogoff (1983), empirical exchange rate models of the seventies | Peer-reviewed | Strategy: timing of primary purchases, limits of forecasts | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 5 | Bank for International Settlements (2025), Triennial Central Bank Survey (April 2025) | Official | Primary task: direct USD legs are the most liquid | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 6 | Barber and Odean (2000); Shefrin and Statman (1985) | Peer-reviewed | Lessons learned: over-trading, disposition effect (use one) | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 7 | Fama (1970) | Peer-reviewed | Strategy: technicals for timing, not direction | candidate from the notebook; check the age limit (see header) before use; confirm | open |
| 8 | Dated outlooks from at least three institutions on the team's pairs (FAQ Q9), and official calendars for the event chosen (FOMC, US employment report, US CPI, RBA, PBoC fixing) | Official / institutional | Strategy and event analysis | The team chooses and dates them | open |

Rows 1 to 7 are candidates named in the expectations brief; Claude has not read any of them. Confirm each exists and says what the plan needs before citing (cite-audit does this).

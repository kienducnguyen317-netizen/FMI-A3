# ASM3 research map

Version 2, 8 December 2026, for report plan v2.0 (`docs/ASM3_report_plan.md`). Replaces version 1 (1 December; git history). It lists what to find, not which sources to use. Window: platform reset (2 Dec 2026) to the close (12:00 ICT, 8 Dec 2026). Times in ICT. Team results come from the exports and trade logs, not from research.

Priority: **M** must-have, **S** should-have, **N** nice-to-have. Evidence type: D data, T theory, C case, P policy or official statement, B benchmark, I internal record.

## Executive Summary: the global, national and local chain (rubric 1; BQ1, BQ2)

| ID | Research question | Type | Why | Pri | Scope |
|---|---|---|---|---|---|
| ES.Q1 | How far did the broad dollar move before and during the window, and what moved expectations of the Fed path? | D, P | BQ2 global leg | M | FRED DTWEXBGS to the latest weekly update; Fed statements to 8 Dec |
| ES.Q2 | What did Japan (MoF, BoJ), China (PBoC fixing) and the euro area (ECB path) do or signal in the window that set their currencies against the dollar? | P, D | BQ2 national leg | M | Official statements and fixings, dated |
| ES.Q3 | Where did national policy outweigh the global dollar trend, and where did it not (for example the euro after payrolls)? | D, I | Counter-evidence; HD depth | M | StockTrak and FRED rates; team records |
| ES.Q4 | How does research describe the transmission of US policy to other currencies, and does it hold for a managed currency? | T | Theory for the chain | S | 2016 to 2026 |

## 1 Trading Strategy (rubric 2; BQ3 to BQ7)

| ID | Research question | Type | Why | Pri | Scope |
|---|---|---|---|---|---|
| S1.Q1 | What did the trading-week forecasts expect for each currency on 2 Dec, and how did the daily forecasts change those views? | I | BQ4, BQ7 (ASM2 forecasts not used, author 8 Dec) | M | `docs/ASM3_pair_outlook_20261202.md`; `trading/daily/*/` forecasts |
| S1.Q2 | How do exchange-rate models perform against a random walk at horizons of days to weeks, and where do they fail? | T, D | Theory critique in P2 | M | Peer-reviewed, 2016 to 2026 preferred; include evidence that some models do beat a random walk |
| S1.Q3 | How does the PBoC's daily fixing and band shape the onshore and offshore yuan, and how is the gap to model estimates read? | P, T | CNH purchases and the weakened card | M | Official description of the fixing; research on CNH-CNY linkage |
| S1.Q4 | What does evidence say about the yen as a funding currency and about official intervention near round-number levels? | T, D | KN-004 sizing; carry critique | S | Recent intervention episodes; carry reversals |
| S1.Q5 | When does hedging a known foreign-currency payment early lower its cost, and when is the timing itself a forecast? | T, C | Primary-task logic (BQ6) | M | Corporate hedging literature; counter-evidence that timing is speculation |

## 2 Trading Performance Evaluation (rubric 3; BQ8 to BQ10)

| ID | Research question | Type | Why | Pri | Scope |
|---|---|---|---|---|---|
| S2.Q1 | What did the BLS report on 4 Dec 2026 show (payrolls, unemployment, revisions), and what was the dated consensus? | P, D | BQ8 | M | BLS release; consensus dated before 20:30 ICT 4 Dec |
| S2.Q2 | How did EUR/USD, USD/JPY and USD/CNH move in the hour and the day after the release, and what else moved them? | D | BQ8, attribution | M | Platform screenshots and FRED daily rates; other releases 3 to 7 Dec |
| S2.Q3 | Why did the dollar fall against the euro but not the yen: what happened to the priced Fed path and to Japan-specific drivers? | P, D | Transmission (P2) | M | Fed funds pricing before and after; yen-specific news 4 to 7 Dec |
| S2.Q4 | What does research find about currency reactions to macro surprises (size, speed, asymmetry, drift), and does a mixed release behave differently? | T | Lesson 2; R32 | M | Peer-reviewed; intraday or daily; major currencies |
| S2.Q5 | Is there evidence against the lesson that discipline limits activity (for example, that more frequent trading lowers returns after costs)? | T | Lesson 3, counter-evidence | S | Peer-reviewed; trading frequency and costs |

## Cross-cutting
- Definitions: CNH and CNY; hedging and speculation; reward to risk and R.
- The count rule for "speculative transactions" (lecturer, Q16) and the fee rule (Q17): internal answers, not research.

```
SOURCE GUIDANCE (apply to every research question in this map)

Source categories, strongest to weakest for academic use:
1. Peer-reviewed journal articles and academic books (use Google Scholar and
   library databases such as Scopus, Web of Science, EBSCO, ProQuest, JSTOR).
2. Official statistics and datasets: national statistics offices, central
   banks, ministries, regulators, customs and tax authorities.
3. International organisations: World Bank, IMF, OECD, UN agencies, WTO, ILO,
   UNCTAD, regional development banks (ADB, AfDB, IDB, EBRD).
4. Legislation, policy documents, white papers, parliamentary and court records.
5. Company primary documents: annual and sustainability reports, filings
   (10-K, 20-F), investor presentations, earnings transcripts.
6. Industry and trade associations, standards bodies.
7. Think tanks and research institutes (state the funder or affiliation).
8. Consultancy and market-research reports (McKinsey, Deloitte, PwC, KPMG, EY,
   BCG, Bain; Statista, IBISWorld, Euromonitor), noted as non-peer-reviewed.
9. Credible business and quality press (FT, Economist, WSJ, Reuters,
   Bloomberg, major national papers), used for events and context, not as the
   sole support for an analytical claim.
Do not use: Wikipedia, blogs, forums, undated web pages, AI-generated
summaries, or content farms. Use them only to locate primary sources.

Rules:
- Match source to evidence type: statistics from categories 2-3 (the primary
  publisher, not a secondary quote); theory from category 1 and course
  readings; policy from category 4; firm-level facts from category 5.
- Prefer the primary source over any source that cites it. Trace secondary
  figures back to their origin.
- Triangulate key statistics with a second independent source where one
  exists; report any disagreement and its likely cause (definition, year,
  method).
- Respect the recency and scope notes on each question. Older sources are
  acceptable only for foundational theory or historical context.
- For every source return: author or organisation, year, title, publisher or
  journal, volume/issue/pages or table number, URL or DOI, and date accessed.
- Report findings in your own words with figures, units and dates. Make no
  claim without a source, and say plainly when no adequate source exists.
- Report evidence that contradicts the expected position as well as evidence
  that supports it.
- Paywalled or login-locked sources: if a relevant, high-quality source
  (especially a peer-reviewed journal article) cannot be opened in full, do
  not replace it with a lower-quality source, and do not rely on the abstract
  or a secondary summary for the claim. Ask the author to retrieve it,
  giving the full citation, URL or DOI, the question ID it would answer, and
  what it is expected to contribute (for example, "the estimate of X for
  country Y, 2015-2022"). Leave that question marked "pending retrieval"
  until the author supplies the source.
- Label every source's type and access status (open, paywalled, or retrieved
  by author). End the return with a retrieval list of all paywalled items,
  ordered by the priority of the question each supports.
```

Jurisdiction examples: US Bureau of Labor Statistics (Employment Situation); Federal Reserve Board (H.10 via FRED); People's Bank of China and CFETS (central parity); Bank of Japan and Japan's Ministry of Finance; European Central Bank; Reserve Bank of Australia.

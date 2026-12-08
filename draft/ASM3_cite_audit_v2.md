# Cite-audit of draft v2 (8 December 2026)

Draft audited: `draft/ASM3_draft_v2.md`. Style: RMIT Harvard (assumed; brief names no style). Method: each in-text citation was matched to its reference entry and checked against the source extract in `sources/` (written from the full text or file the author uploaded); DOIs were read from the PDFs in `sources/priority_B/` and `sources/C3_STAV24_accepted.pdf`. Uncited factual claims and placeholders were checked against `docs/ASM3_research_return_run2.md` and the trade logs. This audit changes no wording in the draft; refine applies the actions.

**Counts:** 18 references, 26 in-text citations. Verdicts by reference: 10 VERIFIED, 7 PARTIAL, 1 entry incomplete only (Anthropic); 0 NOT FOUND, 0 CONTRADICTED, 0 MISMATCH, 0 ORPHAN (both directions checked). Flags: 1 wrong DOI, 4 incomplete entries, 9 uncited claims or placeholders (6 need retrieval, 1 can be sourced now, 1 to cut or retrieve, 1 to soften).

**Checked and cleared during the audit:** the Ministry of Finance amounts (JPY 15,399 billion for 30 July to 3 August 2026) are correct. The extract converted the file's units (100 million yen) to JPY billion, and the 2024 total in the same extract (JPY 9,788.5 billion for April to May 2024) matches the known JPY 9.8 trillion.

---

## 1. Findings that need action (severity order)

### A1. Adam, Fernando and Salas (2017): wrong DOI, PARTIAL wording (section 1.5)
- Claim: "In a ten-year sample of North American gold-mining firms they find no evidence that firms which hedge selectively have an information advantage; the practice is instead more common in financially constrained firms."
- Source (ADAM17, tier 1, accessible): "no evidence that selective hedging is more prevalent among firms that are believed to possess an information advantage"; "strong evidence that selective hedging is more prevalent among financially constrained firms".
- Verdict: **PARTIAL**. The paper tests whether selective hedging is more common among firms believed to have an information advantage; it does not test whether hedgers have one. Flag: **INCOMPLETE ENTRY (wrong DOI)**. The PDF prints doi:10.1016/j.jbankfin.2015.05.006; the draft has 10.1016/j.jbankfin.2015.06.001.
- Action for refine: reword to "selective hedging is no more common among firms believed to have an information advantage, and more common among financially constrained firms"; correct the DOI and remove the VERIFY flag.

### A2. Eichenbaum, Johannsen and Rebelo (2021): PARTIAL (section 1.3)
- Claim: "in inflation-targeting countries the real exchange rate predicts the nominal rate only at horizons longer than two years".
- Source (EICHEN21, tier 1): the real exchange rate is "highly negatively correlated with future changes in the NER at horizons greater than two years"; the results "pertain to medium and long horizons and are distinct from" the short-horizon literature.
- Verdict: **PARTIAL**. "Only" is stronger than the paper, which does not test the short horizon itself.
- Action: "predicts the nominal rate at horizons longer than two years; the paper leaves shorter horizons to the earlier literature, which finds little predictability". DOI verified (10.1093/restud/rdaa024).

### A3. Stavrakeva and Tang (2026): PARTIAL wording; entry details to confirm (section 2.2)
- Claim: "surprises in macroeconomic releases explain 65% of quarterly exchange-rate changes and 73% for EUR/USD".
- Source (STAV26, tier 1, accepted manuscript): news accounts for "65 percent over all periods" of "quarterly exchange rate variation" (up to 91% in US recessions) and "73 percent of the EUR/USD quarterly exchange rate change variation".
- Verdict: **PARTIAL** ("changes" should be "variation"; the share is of variance, not of each change). Nine currencies, 2001 to 2020, surveyed expectations and the role of past news: verified.
- Flag: **INCOMPLETE ENTRY (to confirm)**. Volume 108(5), pages 1332 to 1348 come from the LBS cover page; the journal version could not be retrieved (decisions log, 8 Dec). The DOI 10.1162/rest_a_01520 is printed on the manuscript.
- Action: change "changes" to "variation"; confirm volume and pages on the MIT Press page if reachable, otherwise keep as printed on the LBS record.

### A4. CME Group (2026): PARTIAL on attribution (section 2.2)
- Numbers verified: a rise of at least 25 bp at 100% on 1, 7 and 8 December; 50 bp probability 10.4% (1 Dec) to 6.4% (7 Dec); March 2027 expected rate −1.5 bp from 1 to 7 December after +28 bp from 6 November to 1 December (computed from the captured tables).
- Verdict: **PARTIAL**. The 1 to 7 December window also contains the ISM services release of 3 December and other news, and by 8 December most of the small decline had reversed (extract). The draft's "The release therefore trimmed the most aggressive outcomes" attributes the whole change to the release.
- Action: "Between 1 and 7 December, a window that contains the release, ..."; add that most of the decline had reversed by 8 December, which supports the "small change" reading.

### A5. China Foreign Exchange Trade System (2026): PARTIAL (Executive Summary)
- Claim: "The People's Bank of China set the daily yuan fixing well above market-model estimates ... (China Foreign Exchange Trade System 2026)".
- Source (CFETS-FIX, tier 2): gives the fixings only; the model estimates come from Reuters surveys relayed by the press (extract line 10). The 3 to 4 December fixings (6.7052 to 6.7050) in section 2.2 are **VERIFIED**.
- Verdict: **PARTIAL**. The citation supports the fixing, not the comparison with estimates.
- Action: cite the estimates separately as reported by the press (retrieval R2) or state "set the fixing weaker than market estimates reported in the press".

### A6. Jermann, Wei and Yue (2022): PARTIAL on application (section 1.3)
- Verified: two pillars (previous close and basket), the countercyclical factor from 2017, daily data from December 2015 to December 2020, adjusted R² 0.77, sample ending in 2020, coefficient not published.
- Verdict: **PARTIAL**. The paper documents the countercyclical factor as a tool "to dampen depreciation pressure". The draft's reading that the PBoC was holding back the yuan's rise in December 2026 is the same mechanism used in the other direction, which is the report's inference.
- Action: label it: "the same mechanism, used here against appreciation, which is this report's inference".

### A7. Bureau of Labor Statistics (2026): PARTIAL on one figure; consensus uncited (section 2.1)
- Verified: payrolls −6,000; average hourly earnings +0.2%; September and October revised down by a combined 78,000; labour force −178,000; participation 61.8%; release at 8:30 a.m. ET on 4 December.
- Verdict: **PARTIAL**. "The unemployment rate fell to 4.0%": BLS says it "changed little at 4.0 percent", and the previous month's rate is not in the extract.
- Flag: **UNCITED CLAIM**. The expected values (4.1% unemployment, +0.3% earnings) are consensus figures, which BLS does not publish.
- Action: "the unemployment rate was 4.0%"; cite the expected values to the dated consensus source (R1).

### A8. Board of Governors of the Federal Reserve System (2026b), FOMC minutes: PARTIAL wording (Executive Summary, section 2.2)
- Verified: the target range of 3.75% to 4.00% after the October meeting.
- Verdict: **PARTIAL** (minor). The minutes say market pricing assigned "high probabilities" to a 25 bp hike by year-end and "two more by the summer of 2027". The draft's "futures priced a rise by the year end and two more" drops the probability qualifier.
- Action: "market pricing assigned high probabilities to a rise by the year end and two more by the summer of 2027".

### A9. Uncited claims and placeholders

| ID | Location | Claim | Status | Action |
|---|---|---|---|---|
| U1 | 2.1 | Consensus +90,000, range 80,000 to 92,000 | Placeholder; Reuters poll via the Reuters wire of 4 Dec [RTRS-FX-1204] and Pound Sterling Live (tier 3 and 4) | Retrieve (R1) |
| U2 | 1.3, 1.6 | Fixing 400 to 500 pips (and about 410 on 7 Dec) weaker than model estimates | Placeholder; REPORTED via press | Retrieve (R2), or label "reported in the press" |
| U3 | 2.2 | The euro had fallen for seven sessions | Placeholder; Reuters wire 4 Dec: EUR/USD "snapped a seven-day losing streak" | Retrieve (R1, same report) |
| U4 | 2.2 | ISM services beat expectations on 3 Dec | Placeholder; ISM release (55.8 against 54.5 consensus) | Retrieve (R3) |
| U5 | 2.2 | Japan's finance minister held a call with the US Treasury Secretary on 3 Dec | Placeholder; MoF readout [MOF-0312] | Retrieve (R4) |
| U6 | Executive Summary | ECB deposit facility rate | **Can be sourced now:** ECB account of the October 2026 meeting (`sources/ECB-ACC_account_oct2026_pub2026-11-26.txt`), deposit rate 2.50% after hikes in June and September; the extract is model-processed, so the author confirms the figure on the ECB page (URL in the extract) | Cite European Central Bank (2026) and add the reference entry |
| U7 | 2.4 | Retail traders who trade more often earn less after costs | Placeholder; Barber and Odean (2000) not read | Cut, or retrieve (R5) |
| U8 | 1.1 | Japan's MoF "had intervened above about 160 yen per dollar" | **UNCITED CLAIM**: MoF does not publish the rate at which it intervened (MOF-FXI extract) | Soften to "had bought yen in April, May, July and August 2026 (Ministry of Finance Japan 2026)", or cite the press for the level |
| U9 | 1.1 | Euro expected flat to weaker because US rates were expected to rise further than euro-area rates | Team outlook (team records). The ECB account shows markets also priced further ECB hikes | Coherence note: keep as the team's expectation and say that both banks were expected to raise rates, the Fed from a higher level |

### A10. Reference entries to complete
- Board of Governors of the Federal Reserve System (2026a), H.10: URL needed (fetch list A5: https://www.federalreserve.gov/releases/h10/; the cited series is the Data Download Program's nominal broad dollar index).
- Ueda (2026): speech URL needed (boj.or.jp, Speeches and statements, 30 November 2026).
- Andersen et al. (2003): the DOI is not printed in the JSTOR copy (JSTOR stable 3132161). Confirm 10.1257/000282803321455151 on the AER page, or cite with the JSTOR stable URL.
- Anthropic (2026): apply the RMIT Harvard form for generative AI (the RMIT AI guide linked in the brief).

---

## 2. Verified citations

| Reference | Tier | Where cited | What was checked |
|---|---|---|---|
| Board of Governors of the Federal Reserve System (2026a), H.10 | 2 | Executive Summary | Broad dollar 121.6656 (30 Oct) to 124.5892 (4 Dec): +2.40% (recomputed) |
| Ministry of Finance Japan (2026) | 2 | Executive Summary, 2.2 | Operations on 30 Apr, 4 and 6 May, 30 and 31 Jul, 3 Aug 2026; Q3 JPY 15,399.3 bn; units checked |
| Ueda (2026) | 2 | Executive Summary, 2.2 | "the Bank will continue to raise the policy interest rate"; does not name December (the draft does not claim it does) |
| People's Bank of China (2014) | 2 | 1.3 | 2% band around the central parity for onshore interbank trading |
| People's Bank of China (2015) | 2 | 1.3 | Quotes refer to the previous day's close, supply and demand, and major-currency moves |
| Ca' Zorzi and Rubaszek (2020) | 1 | 1.3 | Ten currencies against the USD, monthly 1975 to 2017, beats the random walk; one tenth of the adjustment in six months. DOI 10.1016/j.jimonfin.2020.102168 confirmed on the PDF: remove VERIFY |
| Gürkaynak, Kısacıkoğlu and Wright (2020) | 1 | 2.4 | About 40 pages of other data; a single latent factor explains essentially all yield variance in event windows; no FX results (the draft states this). DOI confirmed |
| Andersen et al. (2003) | 1 (age exception: foundational) | 2.4 | Five-minute data 1992 to 1998; quick jumps; bad news has greater impact. Predates the euro (stated in the draft) |
| US Department of the Treasury (2026) | 2 | 2.2 | 2-year par yield 4.86% (3 Dec) to 4.79% (4 Dec) |
| China Foreign Exchange Trade System (2026), fixings | 2 | 2.2 | 6.7052 (3 Dec) to 6.7050 (4 Dec) |

Peer-reviewed share: 7 of 18 references (all seven read in full); official sources 9; tool or team records 2. No weak or grey source is cited; the tier 3 and 4 items (Reuters, Pound Sterling Live) sit only behind placeholders.

---

## 3. Retrieval requests (priority order)

| # | Source | What is needed | Claim that depends on it | How |
|---|---|---|---|---|
| R1 | Reuters market report, 4 December 2026, 17:15 ET (dollar after payrolls) | The consensus (Reuters poll +90,000) and the line "snapped a seven-day losing streak" | 2.1 consensus (basic question on the event); 2.2 seven sessions | RMIT Library (Factiva or Refinitiv), or a dated syndicated copy |
| R2 | Press report of the PBoC fixing against the Reuters estimate (for example Reuters, 4 and 7 December) | The estimate and the fixing on the same day | 1.3 (400 to 500 pips), 1.6 (about 410 pips on 7 Dec) | Factiva; or label as reported and keep without a number |
| R3 | ISM Services PMI, November 2026 (ismworld.org) | Headline 55.8 and release date | 2.2 alternative explanation | ISM site (public) |
| R4 | MoF Japan readout of the 3 December call | Date and content | 2.2 alternative explanation | mof.go.jp (English press releases) |
| R5 | Barber and Odean (2000), *Journal of Finance* 55(2) | Main finding on trading frequency and net returns | 2.4 one sentence | RMIT Library; otherwise cut the sentence |

---

## 4. Handoff to refine

- **Soften (PARTIAL):** A1, A2, A3, A4, A5, A6, A7 (unemployment wording), A8.
- **Correct entries:** Adam DOI to 10.1016/j.jbankfin.2015.05.006; remove VERIFY from Ca' Zorzi; add URLs for H.10 and Ueda; confirm the Andersen DOI and the Stavrakeva and Tang volume and pages; format the Anthropic entry.
- **Add source:** ECB (2026) account of the 28 to 29 October meeting for the deposit rate (U6).
- **Uncited claims:** U8 soften; U9 rephrase; U7 cut unless R5 arrives.
- **Retrieve:** R1 to R4 (author); R1 carries the consensus behind the analysed event and comes first.

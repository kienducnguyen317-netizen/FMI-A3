# Handoff: ASM3 research run 2 (Claude chat, Research mode)

Prepared 8 December 2026 from the repository (branch `report-build`, plan v2.1, research map v2). Paste everything below the line into a new Claude chat with Research turned on. Bring the return back to the repository session (section "Bringing it back").

---

## Prompt to paste

I am a student on an RMIT Vietnam team writing a 1,000-word group report for BAFI3182 Financial Markets and Institutions, Assessment 3 (FX trading). I need a research return, not a draft. Do not write report prose.

**Context.** The team traded a simulated FX account (StockTrak) from 2 to 8 December 2026 for Practical case 5: a European corporation received USD 5 million and had to buy EUR (reserve), CNY 1,000,000 (supplier payment; the platform's yuan is offshore CNH) and JPY 50,000,000 (lease) at the lowest cost, plus speculative trades, buy and sell only, all against USD. The report analyses one event: the **US Employment Situation report for November 2026, released Friday 4 December 2026 at 8:30 a.m. Eastern (20:30 Vietnam time)**. Team records show payrolls about −6,000 against about +90,000 expected, unemployment falling to 4.0% and revisions about −78,000; these are unverified and must be checked against the BLS release. On the platform, EUR/USD rose from about 1.0800 to 1.0843 after the release, while USD/JPY barely moved (about 160.4 to 160.6). The team's own trade figures come from platform exports; do not research them.

**Research questions, in priority order** (M = must-have, S = should-have):

1. **S2.Q1 (M).** What did the BLS Employment Situation of 4 December 2026 report (nonfarm payrolls, unemployment rate, average hourly earnings, revisions to the two prior months)? What was the consensus forecast, from a source dated before the release? Give the BLS table numbers.
2. **S2.Q4 (M).** What does peer-reviewed research find about how exchange rates react to macroeconomic announcement surprises (size, speed, asymmetry between good and bad news, drift after the release)? Does a mixed release (headline and unemployment pointing in opposite directions) behave differently? Prefer studies of major currencies (EUR/USD, USD/JPY) and US payrolls specifically; 2016 to 2026 preferred, foundational older studies (for example Andersen et al. 2003) allowed as theory.
3. **S1.Q2 (M).** How do exchange-rate models (interest differentials, PPP, monetary models) perform against a random walk at horizons of days to weeks, and where do they fail? Include evidence that some models or conditions do beat a random walk. I already hold Cheung, Chinn, Garcia Pascual and Zhang (2019) "Exchange rate prediction redux", Journal of International Money and Finance; find one or two newer peer-reviewed studies that confirm or challenge it at short horizons.
4. **S2.Q3 (M).** Why did the dollar fall against the euro but not the yen after the release? Find dated evidence (4 to 7 December 2026) on Fed funds futures or market-implied pricing for the December FOMC before and after the release, and yen-specific drivers in the same days (Japan Ministry of Finance statements on intervention near 160 per dollar, Bank of Japan hike expectations).
5. **S2.Q2 (M).** What else moved EUR/USD, USD/JPY and USD/CNH between 3 and 7 December 2026 (ISM services on 3 December, any US-Japan officials' call on 3 December, PBoC daily central parity fixings 3 to 8 December, ECB speakers)? Dated facts only.
6. **ES.Q1 and ES.Q2 (M).** How far did the broad dollar move from late October to early December 2026 (Federal Reserve broad dollar index, FRED series DTWEXBGS), and what did the Fed, the Bank of Japan and Japan's Ministry of Finance, the People's Bank of China (fixing), and the ECB do or signal in that period?
7. **S1.Q3 (M).** How does the PBoC daily central parity (fixing) and the ±2% onshore band shape CNY and offshore CNH, and how do analysts read the gap between the fixing and model estimates (the "counter-cyclical factor")? One official description (PBoC or CFETS) and one peer-reviewed or IMF/BIS study of the CNH-CNY link.
8. **S1.Q5 (M).** When does hedging a known foreign-currency payment early lower its cost, and when does choosing the timing become a forecast (speculation)? Corporate hedging literature, peer-reviewed preferred, plus counter-evidence.
9. **S1.Q4 (S).** Evidence on the yen as a funding currency and on official intervention near round-number levels (2022 and 2024 episodes; carry-trade reversal of August 2024). I already hold BIS Bulletin No. 90 (2024) and Daniel, Hodrick and Lu (2017).
10. **S2.Q5 (S).** Evidence that more frequent trading lowers returns after costs (for example Barber and Odean), or evidence against it.
11. **ES.Q4 (S).** Research on the transmission of US monetary policy to other currencies (dollar spillovers), and whether it holds for a managed currency such as the yuan.

**Source rules.**
- Rank sources: (1) peer-reviewed journals and academic books; (2) official statistics and central banks (BLS, Federal Reserve, FRED, PBoC, CFETS, BoJ, Japan MoF, ECB); (3) IMF, BIS, OECD; (4) quality press (Reuters, Bloomberg, FT, WSJ, Nikkei) for dated event facts and consensus only, never as sole support for an analytical claim.
- Do not use Wikipedia, blogs, forums, undated pages or AI summaries except to locate a primary source.
- Prefer the primary source over anything that cites it; triangulate key figures with a second independent source and report any disagreement.
- Never invent a source, figure, page or DOI. If no adequate source exists, say so plainly.
- Report evidence that contradicts the expected position as well as evidence that supports it.
- Paywalled or login-locked sources: do not replace a strong paywalled source with a weaker open one, and do not rely on the abstract for the claim. List it for me to retrieve (full citation, DOI or URL, question ID, what it should contribute) and mark the question "pending retrieval".

**Return format.**
- One section per question ID, in the order above: findings in your own words with figures, units, dates and times (state the time zone), each claim tagged with its source key.
- For each source: a short key (for example BLS-EMP-NOV26), author or organisation, year, title, journal or publisher, volume, issue and pages or table number, URL or DOI, date accessed, source type (rank 1 to 4), access status (open, paywalled), and one or two sentences on its strengths and limits for this use (sample, period, currencies, data frequency).
- A reference list in RMIT Harvard style, alphabetised.
- A retrieval list of paywalled items, ordered by question priority.
- A short list of claims you could not verify.

---

## Bringing it back (repository session)

1. Save the whole return as `docs/ASM3_research_return_run2.md` (or paste it into the repository session and ask Claude to file it).
2. Download every open PDF and any paywalled one you retrieve; upload to `sources/` (Claude writes the `.txt` extract and indexes it in `sources/_index.md`).
3. Paywalled items go on `docs/fetch_list.md`.
4. Then in the repository session: "exemplar review (R31) against plan v2.1, then first draft" on branch `report-build`.

## Still needed from the author (not research)
- StockTrak portfolio and positions screenshots taken after 12:00 ICT 8 December (locked value; KN-004 at the lock).
- Team facts: team name (Han01_Team5?), members and student IDs, campus, tutorial lecturer, who writes which section.
- Cover page and peer review form copied into `data/cover/`.

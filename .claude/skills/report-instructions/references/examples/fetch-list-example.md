> **Example fetch list.** Taken from a banking and debt-structure assignment (VHC). Read it as a model of the format in `sources-and-fetch-list.md` Section 6, not as content to copy.
>
> - **Lean: official-led.** The brief was fact-heavy (rates, filings, decrees), so official sources were fetched before journal articles. Under the skill's default, official sources and peer-reviewed research share rank 1; this list's "Tier 1" (official) and "Tier 2" (peer-reviewed) both map to rank 1, and its Tier 3 and Tier 4 map to ranks 2 and 3. A research-led assignment would put the journal group (Priority C) first.
> - **Age limits (R35).** C1 to C6 are all older than ten years. Myers (1984) and Fama (1970) are base knowledge (foundational theory) and would stay, each with an `Age exception: base knowledge, <what>` line. Graham and Harvey (2001), Faulkender (2005), Vickery (2008) and Koijen et al. (2009) are research findings, so under the current rule they would not be chosen; planning would replace them with research from the last ten years (ideally five) that measures the same claims, and the Priority C note about old US data would no longer be needed.
> - **No silent substitution.** Items the session could not reach (A1 text layer, B5, E2) stayed on the list with a status, and were not replaced by lower-ranked sources.

---

# Fetch list: sources to retrieve (ranked by credibility)

Prepared 13 November 2026. This session cannot reach these hosts (vinhhoan.com, vietstock.vn and others return "host not found"), so the student fetches each item and saves it under `evidence/sources/` with the file name given. Claude then reads it and updates the notes and the Assumptions sheet. Nothing is cited as evidence, or evaluated, until it has been read in full.

**Credibility tiers (used to choose between sources):**

| Tier | Type | Use |
|---|---|---|
| 1 | Primary and official: the company's audited filings; the State Bank of Vietnam, the Hanoi Stock Exchange, the National Statistics Office; legal texts on government databases; the banks' own rate pages | Facts and figures in the report |
| 2 | Peer-reviewed research | Theory and evidence for the arguments |
| 3 | Professional analysis: Big Four tax alerts; broker research; ADB; Damodaran datasets | Interpretation and estimates, stated as estimates |
| 4 | News and aggregators | Pointer to a Tier 1 source only; cite only when no Tier 1 source exists |

---

## Priority A: VHC's own filings (Tier 1): RECEIVED 13 Nov 2026

A1 to A4 received and filed in `evidence/sources/`. A2, A3 and A4 read (findings in `plan/notes_draft.md`, N10). A1 is a scanned PDF with no text layer; A2's comparatives cover its balance sheet, so read A1 page by page only if a 2025 full-year note is needed (for example the financial-risk note).

| # | Item | URL | Save as | What it settles |
|---|---|---|---|---|
| A1 | VHC audited consolidated financial statements 2025 (English) | https://www.vinhhoan.com/investors/ (file "VHC_Consolidated FS 2025_EN") | `evidence/sources/A1_VHC_audited_FS_2025.pdf` | Borrowings note (lenders, currency, rates, security); tax note (incentives, exemption for processed aquatic products); deposits and their rates; capital commitments |
| A2 | VHC reviewed interim consolidated FS, 6 months to 30 June 2026 | https://www.vinhhoan.com/wp-content/uploads/2026/08/VHC_Reviewed-Consolidated-FS_6M2026_EN.pdf | `evidence/sources/A2_VHC_reviewed_FS_6M2026.pdf` | Current borrowings, including the new long-term loan seen in 2026; construction in progress |
| A3 | VHC annual report 2025 | https://cmsv5.fiingroup.vn/medialib/FG/2026/2026-04/2026-04-20/VHC/20260417--VHC--Annual-report-2025.pdf (mirror: https://static2.vietstock.vn/vietstock/2026/4/23/20260417___vhc___annual_report_2025.pdf) | `evidence/sources/A3_VHC_annual_report_2025.pdf` | Revenue by market and product; 2026 investment plan and the Dong Thap project; financing and FX policy |
| A4 | VHC AGM 2026 documents (plan, capex, dividend) | https://www.vinhhoan.com/investors/ (AGM 2026 section) | `evidence/sources/A4_VHC_AGM_2026.pdf` | Project timeline and drawdown date |

## Priority B: official rates and rules (Tier 1): RECEIVED 13 Nov 2026

B1, B2, B3, B4 (Vietnamese decree plus KPMG summary) and B6 received and read (N11). B5 (Law 67/2025) not received; the 20% applicable rate is confirmed by VHC's tax note (A2 note 37), so B5 is optional.

| # | Item | URL | Save as | What it settles |
|---|---|---|---|---|
| B1 | SBV Official Letter 9608/NHNN-CSTT (18 Oct 2026) | https://www.sbv.gov.vn (search "9608/NHNN-CSTT") | `evidence/sources/B1_SBV_9608.pdf` | The rate cuts the SBV ordered (replaces the news reports) |
| B2 | Vietcombank corporate (KHDN) deposit and lending rate tables, current | https://www.vietcombank.com.vn (Doanh nghiep > Lai suat) | `evidence/sources/B2_VCB_corporate_rates.pdf` | Deposit rate on idle funds (corporate, not retail); context for the 9.2% variable rate |
| B3 | HNX government bond yield curve, latest (3 Nov 2026 if available) | https://hnx.vn/en-gb/trai-phieu.html (daily yield updates) | `evidence/sources/B3_HNX_yield_curve.pdf` | 2-, 5- and 10-year yields (replaces Cbonds) |
| B4 | Decree 320/2025/ND-CP, Articles 4, 18 and 19 | https://vanban.chinhphu.vn (search "320/2025/ND-CP"); English summary: https://assets.kpmg.com/content/dam/kpmg/vn/pdf/2025/12/decree-320-en.pdf | `evidence/sources/B4_Decree_320_2025.pdf` | Whether processed aquatic products are tax-exempt or at a preferential rate |
| B5 | CIT Law 67/2025/QH15 | https://english.luatvietnam.vn/thue/law-on-enterprise-income-tax-no-67-2025-qh15-404386-d1.html | `evidence/sources/B5_CIT_Law_67_2025.pdf` | 20% standard rate |
| B6 | NSO CPI release, October 2026 | https://www.nso.gov.vn (Press releases) | `evidence/sources/B6_NSO_CPI_Oct2026.pdf` | Confirms the case's 4.57% and 5.09% |

## Priority C: peer-reviewed research (Tier 2): RECEIVED 13 Nov 2026

C1 to C6 received and read (N12). Student caution: data are old (1960s to 2006, US); use for theory and mechanisms, paired with current Tier 1 evidence.

DOIs to be confirmed on retrieval. Save each as `evidence/sources/C#_<author>_<year>.pdf`.

| # | Reference | Where | Used for |
|---|---|---|---|
| C1 | Vickery J (2008) 'How and why do small firms manage interest rate risk?', *Journal of Financial Economics* | Google Scholar: https://scholar.google.com/scholar?q=Vickery+2008+How+and+why+do+small+firms+manage+interest+rate+risk | C1 fixed vs variable; natural hedge |
| C2 | Faulkender M (2005) 'Hedging or market timing? Selecting the interest rate exposure of corporate debt', *Journal of Finance* 60(2):931–962 | https://doi.org/10.1111/j.1540-6261.2005.00751.x | C1; Week 11 (no outguessing the curve) |
| C3 | Koijen RSJ, Van Hemert O and Van Nieuwerburgh S (2009) 'Mortgage timing', *Journal of Financial Economics* 93(2):292–324 | https://doi.org/10.1016/j.jfineco.2008.09.005 | Fixed premium as insurance |
| C4 | Myers SC (1984) 'The capital structure puzzle', *Journal of Finance* 39(3):575–592 | Google Scholar: https://scholar.google.com/scholar?q=Myers+1984+The+capital+structure+puzzle | Pecking order: why borrow while holding net cash |
| C5 | Graham JR and Harvey CR (2001) 'The theory and practice of corporate finance: evidence from the field', *Journal of Financial Economics* 60(2–3):187–243 | Google Scholar: https://scholar.google.com/scholar?q=Graham+Harvey+2001+theory+and+practice+of+corporate+finance | CFOs value flexibility; WACC practice |
| C6 | Fama EF (1970) 'Efficient capital markets: a review of theory and empirical work', *Journal of Finance* 25(2):383–417 | Supplied as a course reading (check course files first) | Week 11 |

## Priority D: professional estimates (Tier 3): OPTED OUT by the student (13 Nov 2026); fetch only if needed

Consequence: the common discount rate stays a stated placeholder (9.7%).

| # | Item | URL | Save as | Used for |
|---|---|---|---|---|
| D1 | Shinhan Securities, VHC update (Q3 2025) | https://shinhansec.com.vn/uploads/report/Update_report_VHC_Q3_2025_EN.pdf | `evidence/sources/D1_Shinhan_VHC_Q3_2025.pdf` | WACC 9.4% and its inputs (discount rate) |
| D2 | Damodaran, country risk premiums (Vietnam), latest | https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/ctryprem.html | `evidence/sources/D2_Damodaran_ctryprem.pdf` | Cross-check of the equity risk premium in D1 |
| D3 | ADB AsianBondsOnline, Viet Nam market summary (latest) | https://asianbondsonline.adb.org/vietnam/market_summary/vn_market_summary_202603.pdf | `evidence/sources/D3_ADB_ABO_Vietnam.pdf` | Yield-curve context if B3 is unavailable |
| D4 | US Department of Commerce, frozen fish fillets from Vietnam, latest administrative review results | https://www.federalregister.gov (search "certain frozen fish fillets Socialist Republic of Vietnam final results") | `evidence/sources/D4_US_AD_pangasius.pdf` | Earnings-fall event: duty on VHC |

## Already retrieved

- SSI iBoard exports (FiinTrade), annual and quarterly, 13 Nov 2026: `evidence/vhc_financials/` (Tier 3 data provider; cross-check headline figures against A1).

## Priority E: exemplars for the genre review (R31), structure only: E1 and E3 RECEIVED and read 13 Nov 2026; E2 unreachable (not needed)

Needed to finalise the exemplar review in `plan/report_plan.md`, section 5. Used as models of structure and method, not as evidence or text. Hosts blocked from this session.

| # | Item | URL | Save as |
|---|---|---|---|
| E1 | IMF and World Bank (2019) MTDS guidance note | https://pubdocs.worldbank.org/en/671771552946461937/MTDS-Guidance-Note.pdf (mirror: https://thedocs.worldbank.org/en/doc/671771552946461937-0090022019/original/MTDSGuidanceNote.pdf) | `evidence/sources/E1_MTDS_guidance_note_2019.pdf` |
| E2 | Bath & North East Somerset Council, Treasury Management Strategy Statement decision report 2025-26 | https://democracy.bathnes.gov.uk/documents/s85791/E3555%20Decision%20-%20Treasury%20Management%20Strategy%20Statement.pdf (alternative: https://mycouncil.oxford.gov.uk/documents/s82843/Treasury%20Management%20Strategy%202025%2026%20v4.pdf) | `evidence/sources/E2_council_treasury_strategy.pdf` |
| E3 | HM Treasury (2026) The Green Book (financial case chapter) | https://assets.publishing.service.gov.uk/media/6984ac702df808759a7bd740/The_Green_Book_2026.pdf | `evidence/sources/E3_Green_Book_2026.pdf` |

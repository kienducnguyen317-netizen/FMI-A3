# ASM3 submission checklist

Deliverables: three files via Turnitin: (1) group report (.docx), (2) Trade Notes export and (3) Transaction history export (missing either export costs 20% of the total score). Due Friday 18 December 2026, 11:59 PM ICT.

## Checked on the upload files (18 December 2026, Claude Code)
- [x] Report `output/submission/ASM3_Han01_Team5_Report.docx` opens and renders: 37 pages, A4 on every section, Table 1.3 and Appendix A landscape
- [x] Word count from the .docx, Executive Summary to the end of the Conclusion: 1,100 excluding body tables, figures, captions and notes; 2,152 including them (caution wording patched into 2.4 and 2.5, 18 Dec); both stated on the cover (team rule of 17 Dec, awaiting the lecturer)
- [x] Executive Summary is one paragraph (102 words)
- [x] Every in-text citation has a reference entry and every entry is cited (body or appendices); no em-dashes, contractions or first person
- [x] No open markers (`[filled`, `[EVIDENCE NEEDED`, `[SOURCE NOT READ`, `[Insert`, `[UPDATE`, `TODO`)
- [x] Every body pointer to an appendix resolves; every appendix item supports an existing section
- [x] Every number in the body has an evidence-log row (E73 to E77 added 18 Dec); Tables 1.4 and 2.2 match `report_tables.py` from the fills
- [x] Table of contents (inserted by kn in Word) matches the rendered page numbers
- [x] Cover: subject, campus, title, team, members and IDs, teacher, dates, pages, word count, AI statement; peer review lists each member's parts with all four signatures
- [x] Glossary and abbreviations checked against the body and appendices (FRED added)
- [x] Transaction History upload is byte-identical to the platform export `data/exports/TransactionHistory_2026-12-07_1.csv` (16 trades)
- [x] Trade Notes upload holds 32 notes, every one a row of the platform export `data/exports/TradeNotes_12_6_2026_1.csv` (31 practice notes removed, author decision 8 Dec); all 16 trades have at least one note; longest note 300 characters
- [x] `tradelog_check.py`: 0 errors, 0 warnings; primary task met (EUR reserve USD 271,151 against USD 250,000; CNY 1,000,000; JPY 50,000,000)

## Left to the team
- [ ] Lecturer's written answer on excluding tables from the count (if tables count, the report is about 1,050 words over; fallback v24)
- [ ] Open the report in Word once and update the table of contents field (References > Update Table), then save
- [ ] Upload all three files in one attempt

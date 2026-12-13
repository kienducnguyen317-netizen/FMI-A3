# Document Format: RMIT Layout (Section 9)

Part of the `report-instructions` skill. This file defines how the document looks. How citations and reference entries are written is in `referencing.md`. The brief's own formatting requirements override this file wherever they conflict; note any deviation.

### 9.1 Page setup and type

| Property | Value | docx-js |
|---|---|---|
| Page size | US Letter 8.5″ × 11″ | `size: { width: 12240, height: 15840 }` |
| Margins | 1″ all sides | 1440 DXA each |
| Header / footer from edge | 0.5″ | 720 |
| Usable width | 6.5″ | 9360 DXA |
| Body | Times New Roman 12pt, black, justified | Normal style |
| Line spacing | 1.15 | `line: 276, lineRule: auto` |
| Paragraph spacing | 0 before, ~8pt after; no first-line indent; no blank lines between paragraphs | `before: 0, after: 160` |
| Heading 1 | 20pt bold, accent (~#2F5496) | before 360, after 80 |
| Heading 2 | 16pt bold, accent | before 160, after 80 |
| Heading 3 | 14pt regular, accent | before 160, after 80 |
| Essay title | 24pt bold, black, centred | |
| Subtitle info | 12pt, centred | |

Use Word's built-in Heading 1-3 styles so the table of contents works; never fake headings with bold body text.

### 9.2 Heading numbering
Reports use numbered headings (1. Introduction, 1.1 Business Context, 1.1.1 Sub-topic). Short essays are unnumbered. If the brief is silent, number headings for reports over about 1,500 words.

### 9.3 Document patterns

**Pattern A: short essay (about 1,000-1,500 words, no cover sheet required).**
Page 1: title (24pt bold, centred); student name and number; topic or case; "Word count: XXXX words" (all centred). Then Introduction, body sections, Conclusion. References on a new page. No table of contents; no executive summary unless the brief requires one.

**Pattern B: formal report (longer reports and group work).**
Cover sheet → (declaration overflow) → optional title page → Table of Contents → glossary or abbreviations if needed → Executive Summary if the brief requires → 1. Introduction → body sections → Conclusion (and Recommendations) → References (new page) → Appendices.

### 9.4 RMIT Assignment Cover Sheet
Heading: **RMIT University – Assignment Cover Sheet** (bold, centred, large). One-page table:

| Field | Content |
|---|---|
| Course Code | e.g. ECON1313\|1327 |
| Course Name | e.g. Basic Econometrics |
| Title of Assignment | e.g. Assessment 2 - Individual Assignment (40%) |
| Student name(s) | Full name; groups list every name with student number |
| Student Number | e.g. S4144679 |
| Teachers Name | Lecturer or tutor |
| Group Number | e.g. G01 |
| Assignment due date | DD/MM/YYYY |
| Date of Submission | DD/MM/YYYY |
| Word Count | Number only, counted the brief's way |

Below the table, include the course's Declaration and statement of authorship. If the user has not supplied it, leave a marked placeholder; never invent it. Leave any personal field not supplied as a marked blank. The word count is compulsory and must be accurate (several briefs penalise missing or incorrect counts).

### 9.5 Table of Contents
Formal reports only, on its own page after the cover sheet (and title page). Heading "Table of Contents" (bold, H1 size, unnumbered). Generated from heading styles 1-3, dot leaders, right-aligned page numbers, indented sub-levels.

### 9.6 Tables
- Full page width or sized to content, whichever is cleaner; set column widths that sum to 9360 DXA.
- Header row bold, with light grey shading or a light bottom border; thin single borders on all cells; padding about 72 DXA.
- Times New Roman 12pt, or 11pt if the table is wide.
- Caption **above**: "Table [number]: Description".
- No shading on data rows unless needed for readability.
- Tables hold numbers; interpretation goes in the paragraph that follows (R18).

### 9.7 Figures
- Centred, placed as close as possible to the text that discusses them.
- Caption **below**: "Figure [number]: Description".
- Chart settings chosen deliberately (AN1); titles claim only what is shown (R22).
- Many briefs penalise screenshots of software output; reproduce results as tables and export charts properly.

### 9.8 Table and figure numbering
Tables and figures share **one counter**, built from the section they sit in.
- **Reports:** `Figure a.b.x` / `Table a.b.x`, where `a.b` is the full number of the lowest numbered heading the item sits under and `x` is its position among all tables and figures under that heading. The counter restarts under each heading. Example: in Section 1.1, Figure 1.1.1, Table 1.1.2, Figure 1.1.3; in Section 1.2, Table 1.2.1; in Section 2 with no subsection, Figure 2.1.
- **Appendices:** `Appendix Table A.1`, `Appendix Figure A.2`; restart in each appendix (Appendix Figure B.1).
- **Short essays:** a plain shared counter (Figure 1, Table 2, Figure 3).
- In-text references use the exact caption label ("as shown in Table 1.1.2"). If a heading is renumbered, renumber every item under it and every reference to it (R06).

### 9.9 Glossary and abbreviations
Include a glossary or abbreviation list when the audience is mixed or terms are technical; define terms at first use in the text as well (R13, R39); the list does not replace spelling a term out in the body.

### 9.10 Reference list layout
New page; heading "References" as Heading 1; each entry a separate paragraph; flush left with no hanging or first-line indent; justified; body paragraph spacing; alphabetical by author surname; no numbering or bullets; URLs not hyperlinked. Entry format: `referencing.md`.

### 9.11 Appendices
After the reference list; each on a new page; labelled "Appendix A: Title" as Heading 1; every appendix referred to in the body. Appendices hold supporting detail only: raw data, screenshots, full tables, calculation workings and whole optional points (each complete with its reasoning and named in the body). Evidence a main claim depends on, and every reason, mechanism and assumption rationale, stays in the body (R16, R36). In market or trading analyses every required analytical step stays in the body; only supplementary extras may move.

### 9.12 Page numbers, block quotes
- Page numbers at the bottom, right-aligned or centred (consistent), Times New Roman 12pt; numbering starts from the cover sheet unless the brief says otherwise. Some briefs require page numbers explicitly.
- Direct quotes of 30 or more words: block quote, no quotation marks, indented 0.5″ (720 DXA), same font and size, introduced with a colon, citation at the end.

### 9.13 Building the .docx (docx-js)
1. Set US Letter page size explicitly (docx-js defaults to A4).
2. Use built-in `HeadingLevel.HEADING_1/2/3` for headings so the TOC works.
3. Set the Normal style to Times New Roman 12pt, justified, line 276.
4. Tables: `columnWidths` on the table and `width` on every cell, both in `WidthType.DXA`, summing to 9360.
5. Reference entries: plain paragraphs, no indent, body spacing.
6. Page breaks: `PageBreak` inside a `Paragraph`; before the TOC, References and each Appendix.
7. Render to PDF and inspect page images before presenting:
   ```bash
   python scripts/office/soffice.py --headless --convert-to pdf output.docx
   pdftoppm -jpeg -r 100 output.pdf page
   ```

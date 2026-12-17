# draft/: versions, audits and refine cycles

Every draft and every refine step is saved here, so each change can be traced, compared with the previous version and undone.

## How the folder works

- **A new version only for a substantial change** (refine cycle, trim, new or rewritten paragraph, new source, figure or table, changed number or finding; author, 10 December 2026). Small wording changes are made in the current version in place and noted in its section of `ASM3_notes.md`; earlier versions are never edited. A new version is `ASM3_draft_vN.md`, with a banner line under the title: `**DRAFT vN (what changed). NOT FOR SUBMISSION**`. (If the repository keeps a separate working copy that the build reads, it always equals the latest snapshot minus the banner.)
- **Every refine step leaves a record** that names the version it read and the version it produced.
- **`ASM3_notes.md` is the running note between versions.** Its "Current state" block stays true; each new version adds a section.
- **Commit at the end of every stage** with the file names in the message, so `git log draft/` reads as the history.

## File names

| Pattern | What it is | Written by |
|---|---|---|
| `ASM3_draft_vN.md` | Full snapshot of the report at version N | first-draft, refine Stage 2, trims, author edits |
| `ASM3_notes.md` | Running note: current state, then a section per version (what changed from the previous version, word count by section, where the locked answers sit, corrections, open items carried forward) | every stage |
| `ASM3_cite_audit_vN.md` | Cite-audit of draft vN: one verdict per citation, retrieval list, handoff to refine | cite-audit |
| `ASM3_refine_cN_critique.md` | Refine Phase A, cycle N, Stage 1: critique with item IDs | refine critic |
| `ASM3_refine_cN_stage2.md` | Stage 2 record for cycle N: each critique item and its outcome (applied, declined, deferred), with the version produced | refine refiner |
| `../docs/ASM3_trimming_guide.md` | Ranked list of the points that must survive the trim to the word limit (kept in `docs/`, author 15 Dec 2026) | updated at every version; read by the word-count optimiser |
| `ASM3_refine_vN_trim.md` | Phase B trim record: words before and after by section, what was cut or moved to an appendix, the R33 compression check | word-count optimiser |
| `ASM3_refine_phaseB_stage3_4.md` | Phase B compliance check before the Word build | refine Stage 4 |
| `ASM3_humanize_vN.md` | Voice pass on vN, only if the author asks for it by name | humanize |

## Version log

| Version | Date | Stage | Counted words | Record |
|---|---|---|---|---|
| v1 | 8 Dec 2026 | first-draft (master, two critic passes) | 4,268 (ES excluded); 4,651 with ES | `ASM3_notes.md` v1 section |
| v2 | 8 Dec 2026 | first-draft revision (author requests: process overview, FA and TA roles, figures, glossary) | 4,723 (ES excluded) | `ASM3_notes.md` v2 section |
| (audit) | 8 Dec 2026 | cite-audit of v2 | n/a | `ASM3_cite_audit_v2.md` |
| (critique) | 8 Dec 2026 | refine cycle 1, Stage 1 on v2 | n/a | `ASM3_refine_c1_critique.md` |
| v3 | 8 Dec 2026 | refine cycle 1, Stage 2 | 5,339 (ES excluded) | `ASM3_refine_c1_stage2.md` |
| (critique) | 8 Dec 2026 | refine cycle 2, Stage 1 on v3 | n/a | `ASM3_refine_c2_critique.md` |
| v4 | 8 Dec 2026 | refine cycle 2, Stage 2 | 5,968 (ES excluded) | `ASM3_refine_c2_stage2.md` |
| v5 | 8 Dec 2026 | v4 plus Markdown image previews for Figures 1.1 and 1.2 (no text change) | 5,968 (ES excluded) | n/a |
| v6 | 8 Dec 2026 | v5 plus Appendix A (trade register, Table A.1) and a pointer to it in 1.2 | 5,976 (ES excluded; appendix not counted) | n/a |
| v7 | 8 Dec 2026 | v6 plus the speed of the FX reaction merged into lessons 1 and 2 (author's lesson, reframed) | 6,082 (ES excluded) | n/a |
| v8 | 8 Dec 2026 | v7 plus Figure 2.1 (15-minute bars) and corrections: the yen rose at the release; the team bought after the euro's spike | 6,347 (ES excluded) | n/a |
| (critique) | 8 Dec 2026 | refine cycle 3, Stage 1 on v8 | n/a | `ASM3_refine_c3_critique.md` |
| v9 | 8 Dec 2026 | refine cycle 3, Stage 2 | 6,497 (ES 512 excluded) | `ASM3_refine_c3_stage2.md` |
| (critique) | 9 Dec 2026 | refine cycle 4, Stage 1 on v9: marked against the rubric, criterion by criterion | n/a | `ASM3_refine_c4_rubric.md` |
| v10 | 9 Dec 2026 | refine cycle 4, Stage 2: rubric fixes C1a to C1c, C2a, C4b | 6,869 (ES 540 excluded) | `ASM3_refine_c4_rubric.md` |
| v11 | 9 Dec 2026 | consensus cited to FactSet (Butters 2026), replacing the Reuters placeholder | 6,880 (ES 540 excluded) | evidence log E61 |
| v12 | 9 Dec 2026 | teammates' Assessment 2 forecasts for USD/JPY and GBP/USD added to 1.1 (C2b) | 6,991 (ES 540 excluded) | evidence log E62 |
| v13 | 9 Dec 2026 | euro's run before the release corrected from "seven sessions" to five days, cited to H.10 | 7,018 (ES 540 excluded) | evidence log E63 |
| v14 | 10 Dec 2026 | FA framing (1.4 opener, Figure 1.2 caption); 1.1 group voice: "a member's" Assessment 2 forecast and "Other members" (the earlier v14 and v15 merged into this file, author) | 7,574 (ES included) | none |
| v15 | 10 Dec 2026 | Event finding corrected: retention measured from each peak (euro kept under half, yen about two thirds) and limited to the release session; Fed rise fully priced (cap on the move); drift over the following sessions | 7,815 (ES included) | evidence log E65 |
| v16 | 11 Dec 2026 | Phase B trim pass 1: v15 compressed by 46%; 1.4 merged into 1.2; reconciliation moved to new Appendix D; orphaned ECB (2026) and PBoC (2015) references removed | 4,251 (ES included) | `ASM3_refine_v16_trim.md` |
| v17 | 11 to 13 Dec 2026 | Edits made in v16 in place after trim pass 1, split out as v17 on 13 Dec (author): Appendices E to G (Level 2 detail restored) with numbered two-way pointers; ASM1 lessons and skill v1.9 fixes (terms at first use, reasons in the body, table labels, ES condition and risk view); quote conventions and fixing direction; rubric-worded headings, new 1.4 Risk management and 2.3 Local, national and global interlinkages; Table 1.1 drivers, Table 2.1 release plan (purchases now Table 1.2, decisions Table 2.2); fee as StockTrak's commission; release-plan finding corrected (no rule for conflicting signals). v16 restored to the trim-pass-1 text | 5,135 (ES to Conclusion; peer statement excluded) |
| v18 | 14 Dec 2026 | Table 2.2 rebuilt (author): every holding exposed to the payrolls release, bought before or after, with its change in value to the 4 Dec close, plus the speculative results; intro sentence in 2.4 states the USD 1,045 release-night effect of buying the required currencies early; 2.3 "neither purchase was exposed" corrected to "their cost was fixed before it". Carries v17's in-place edits (ES locked, source markers, Appendix H screenshots, Alpha Vantage references) | 5,224 (ES to Conclusion) |
| v19 | 15 Dec 2026 | Team comments on v17 applied as recommended in `draft/ASM3_v17_comments_response.md` (author): 1.1 opening and quote convention shortened, perspectives merged into the three-levels paragraph, pound detail moved to new Appendix E6; 1.2 paragraphs merged, reconciliation sentence cut; 1.3 "Three theories", Jermann sentence rewritten in plain terms, repeated KN-004 amounts cut; 1.4 points back to the 1.2 rules, Eichenbaum left to Appendix F2; 1.5 Adam evaluation shortened, chat rule cut; 1.6 time stop moved to E3; 2.1 prose repeating Table 2.1 cut; 2.2 side notes moved to G2 and G3; 2.3 exposure wording corrected, repeated perspectives cut; 2.4 breaches and zone verdict compressed; 2.5 lessons 1 and 2 merged. Glossary kept in place (author). Decided comments added in place (author, 15 Dec): #18 Fed and ECB meeting dates with the ECB calendar as a new reference (European Central Bank 2026b; the account becomes 2026a); #69 the buy-at-the-end comparator named as the measure of the strategy, no target return | 4,901 (ES to Conclusion) |
| v20 | 15 Dec 2026 | Trim pass 2 checkpoint (author asked to see the about-1.4k version first): body cut following `docs/ASM3_trimming_guide.md`; Table 1.1 → Table E.1, Table 2.2 → Table G.2, Figures 1.1 and 1.2 → H.5 and H.6, side checks to D2, E1, E7 to E9, G1, G3, G5, G6, H4; ES unchanged at first (100-word proposal in the trim record); then, in place, the C1 and C4 fixes and a 124-word ES (`ASM3_v20_rubric_check_C1_C4.md`) | 1,861 (ES to Conclusion, after the in-place edits) | `ASM3_refine_v20_trim.md` |
| v21 | 16 Dec 2026 | v20 plus the peer-sample techniques (T1 claim-first openers, T2 limitations as clauses, T3 one five-sessions line, T4 lesson as mistake-cause-fix); 1.6 merged into 1.2; no content cut | 1,881 | `docs/exemplars/A3_sample_review_voice_and_flow.md` |
| v22 | 16 Dec 2026 | Intermediate trim from v20 (second pass of the cut) | 1,437 | `ASM3_refine_v22_v23_check.md` |
| 1k1 (`ASM3_draft_1k1.md`) | 16 Dec 2026 | Deeper trim from v20 (sixth pass), stopped by the author; saved as v21, then v23, then renamed 1k1 | 1,117 | `ASM3_refine_v22_v23_check.md` |
| v23 | 16 Dec 2026 | (was v24) v22 repaired after the refine check (accuracy fixes; restored forecast drivers, all three adjustments, source limits, Table 2.1 in-line row, weak-row reason, zone verdict also in Appendix C2); wording compressed; team target about 1,500 | 1,746 (after the S8 fixes, wording-only compression and the 1.2 horizon sentence, 17 December 2026) | `ASM3_refine_v22_v23_check.md` |
| v24 | 17 Dec 2026 | v23 with the 17 December proposal applied: one place per point, grouped appendix pointers, options 2 to 4 (1.4 merged into 1.2), theory Table 1.2, fuller Tables 1.1 and 2.1 | 2,041 all text; 1,472 without body tables, figures, captions and notes (after critic passes 1 and 2 and the 1.2 wording fixes) | `ASM3_v24_proposal_17dec.md`; critic `ASM3_refine_v24_critic_multi.md` (S5, S7, S8) |
| v25 | 17 Dec 2026 | v24 trimmed to about 1,100 without tables (kn): facts moved into new Tables 1.1 (expectations), 1.2 (trading and risk rules) and 2.2 (speculative positions); reasons kept in prose; theories Table 1.3, purchases Table 1.4 | 1,098 without body tables, figures, captions and notes; 2,150 all text (clean: all nine strategies run, no open findings) | `ASM3_refine_v25_critic_multi.md` |

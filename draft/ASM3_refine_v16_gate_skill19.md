# Draft v16 checked against report-instructions v1.9 (13 December 2026)

v16 is mid-trim (4,515 counted words), so this check covers what the trim cannot fix by itself: the new rules R36 to R39 first, then the parts of the pre-submission gate that apply to a draft. **No report text was changed** (author rule: tell first).

## 1. New rules R36 to R39

| Rule | Result | Where | Proposed fix |
|---|---|---|---|
| R36 Reasons in the body | Mostly passes; the 13:35 reason is now in the body (12 Dec). **Three gaps remain.** | (a) 1.4: "added exposure but no fee". The reason it added no fee (five euro tickets were needed either way) is only in E5. (b) 1.3: Ca' Zorzi and Rubaszek and Eichenbaum et al. get their limit in the body but not their strength (peer-reviewed, long samples); the strength is only in F2. (c) 2.3: PN-001 "closed for a loss". The reason it was closed (the card rule: the outlook expected a weaker euro, so speculative euro was sold) is only in Table A.1. | (a) Add "because five tickets were needed either way". (b) Add "both peer-reviewed, with long samples". (c) Add "closed under the card rule, because the outlook expected a weaker euro". About 25 words |
| R37 Mirror the rubric; format by genre | **Partial.** C3 is mirrored (2.1 event, 2.2 transmission, 2.3 decisions, 2.4 lessons). C2's elements (Assessment 2 evidence, FX theories, market expectations, risk management) are spread over 1.1 to 1.3. Risk management has no heading of its own, and there is no subsection on local, national and global interlinkages (C1). The genre format for a market or trading analysis has two parts. The **drivers table** is missing: the expectations in 1.1 are about 250 words of prose. The **scenario table** is also missing, although the release plan had strong, in-line and weak rows (2.1). | Headings in the rubric's words: 1.1 "Market expectations and Assessment 2 evidence"; 1.3 "FX theories: critique and enhancement"; 1.3's last paragraph as "1.4 Risk management"; the closing paragraph of 2.2 as "Local, national and global interlinkages", or a short subsection. A **drivers table** in 1.1 (pair; driver; expectation; Assessment 2 or card link; what happened) would replace most of the expectations prose and save words. A small **scenario table** in 2.1 (plan row; expected reaction; actual result) would make the missing "mixed" row visible. Both tables would be built in trim pass 2 |
| R38 Word rule | Rule recorded with its source (lecturer, 9 December). The brief has no per-question word guide; the course's suggested split is followed. **Total 4,515 against the 1,100 ceiling: trim pending.** | Whole report | Trim passes 2 onwards (cut points, not reasons) |
| R39 Marker reading quickly | ES states the decision, reason and condition (12 Dec). **Five terms are still used before they are explained.** | 1.2: trade IDs (PN-001, KN-004) appear before the sentence that explains them; "average true range (ATR)" is named but not what it measures; "Fibonacci retracements" is unexplained; "reward-to-risk ratio" is not defined. 1.2, 2.2 and the captions: "bars" (15-minute bars, release bar) | Explain the IDs at first use: "PN-001 (trades are numbered by the member's initials)". ATR: "a measure of the typical daily price range". Fibonacci: "levels at set fractions of the previous move". Reward-to-risk: "the gain at the target divided by the loss at the stop". Bars: "15-minute price bars (one high, low and close per 15 minutes)". About 45 words |

**Final critic, body only, against each criterion's HD wording:**
- **C1** "explains the interlinkages ... justifies the diverse perspectives". The chain is explained (1.1 levels, 1.1 perspectives, 2.2 close, ES, Conclusion). The justification of the perspectives is one sentence ("made the strategy a hedging programme with small views"). Holds at DI to HD; the heading fix above makes it findable.
- **C2** "critically justifies ... Assessment 2, FX theories, market expectations, sound risk management; excellent integration". All four elements are present, each theory has helped/failed/enhanced, and every decision traces to a card. Risk management is the least visible element (no heading).
- **C3** "critically evaluates ... significant event ... analysis of trading decisions ... insightful lessons supported by evidence". Fully mirrored; each lesson has evidence and a source.
- **C4** Fails only on length at present. The table and figure fixes are below.

## 2. Pre-submission gate items that apply now

| Gate item | Result | Note |
|---|---|---|
| 2 R07/R33 | Fail (length only) | 4,515 against 1,100; R33 was done for pass 1 |
| 9, 23 citations | Pass | Checked both ways (11 Dec); no reference changed since |
| 13 R18 | **Partial** | Figure 1.2 is not followed by a sentence that interprets it (the next paragraph is about process in practice). Add one sentence: card direction, the zone, the stop and the targets for KN-004 |
| 15 R13/R34 | Partial | See R39 above |
| 19 captions | **Build fix** | The Markdown puts figure captions above the figures; `formatting.md` wants them below. Fix at the build |
| 21 appendices | **Build fix** | Order of first reference in the body is B, E, C, A, F, D, G; relabel at the build so that appendices run in the order they are cited (or cite A first) |
| 26 known errors | Open | Placeholders: Alpha Vantage page check, Anthropic Easy Cite form, ECB 2.50% confirmation, Ueda URL |
| 29 R35 | Pass | Andersen et al. (2003) is a recorded base-knowledge exception (`docs/ASM3_research_return.md`, line 185); the body calls it foundational |

## 3. Summary of proposed changes (awaiting approval)

- **Now (about 70 words):** the three R36 reasons; the five R39 explanations; one interpretation sentence for Figure 1.2; rubric-worded headings in 1.1, 1.3 and the new risk-management and interlinkage headings.
- **Trim pass 2 (saves words):** a drivers table in 1.1 and a scenario table in 2.1 (R37), replacing prose.
- **Build:** figure captions below figures; appendices relabelled in order of first reference.

**Applied 13 December 2026** (author approved): the R36 reasons, the R39 terms, the Figure 1.2 sentence and the rubric-worded headings (new 1.4 Risk management and 2.3 Local, national and global interlinkages; sections renumbered). Count 4,651. The tables wait for trim pass 2 and the caption and appendix order wait for the build.

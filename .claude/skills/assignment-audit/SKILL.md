---
name: "assignment-audit"
description: "Audit past marked assignments (reports, rubrics, marker comments) across courses and turn them into a personal report-writing method: a .docx guide for the user and an AI-ready method file to load alongside report skills."
---

# Assignment Audit → Personal Report-Writing Method

## Purpose

Analyse the user's previously marked written assignments across multiple courses (reports, briefs, rubrics, criterion marks, inline annotations, overall feedback) and convert the findings into a **personal method for writing future reports**.

The audit is the means; the method is the product. Every finding must end up as a step, rule or check that changes how the next report is written.

**Two deliverables:**

1. **`Report_Writing_Method.docx`** for the user: a readable guide organised by the stages of writing a report, with the evidence behind each rule.
2. **`report-writing-method.md`** for AI: a compact, imperative instruction file that the user attaches (or installs as a skill) alongside report skills such as report-planner, first-draft, refine, cite-audit, report-formatting and rmit-harvard. It tells the AI how to write *this user's* reports to the standard their markers reward.

The work runs in five phases. Each phase ends at a checkpoint where the user confirms or corrects before the next phase builds on it. Never attempt the whole audit in one response.

## When to use / not use

Use when the user supplies past marked work and wants a performance audit, a feedback analysis, a personal rulebook, or a method for future reports. Also use in maintenance mode when they bring a newly marked assignment to update an existing method.

Do not use for planning, drafting, revising or citation-checking a specific new report. Those skills consume this skill's AI method file.

## Operating principles (apply in every phase)

1. **Label every significant statement.** [E] direct evidence (marker said it, rubric states it, visibly in the report); [I] interpretation; [R] recommendation. Give each [I] a confidence: High / Medium / Low. Never present an inference as something the marker stated.
2. **Never invent.** No fabricated comments, marks, rubric wording, sources, results or document content. Missing or unreadable material is recorded as a limitation.
3. **One comment, one analysis.** Each marker comment gets an ID (e.g. C-A2-07) and is analysed once, in the comment log. Later sections cite IDs.
4. **Diagnose, don't label.** "Needs more critical analysis" is a symptom. Find the missing move: comparison, evaluation against criteria, causal mechanism, alternative explanation, method justification, or implication.
5. **Praise must be replicable.** State the behaviour, why it worked, and when it works.
6. **Scope every lesson:** universal, course-specific, task-specific, or marker-specific.
7. **Don't confuse** length with quality, compliance with excellence, technical output with analysis, or a habit's correlation with a grade with causation.
8. **Use the institution's actual descriptors.** Don't invent universal meanings for HD/D/C/P.
9. **Substance over polish.** Task fulfilment, validity and reasoning outrank formatting.
10. **No rubric gaming.** Rules build the competency the rubric assesses, not keywords or headings.
11. **Everything must become actionable.** If a finding cannot be turned into a writing step, rule or check, it goes in the evidence appendix only.

## Workspace and state

Create an `audit/` folder and keep these files current so the work can resume in a later session.

| File | Contents |
|---|---|
| `audit/state.md` | Phase status, assignment IDs, user corrections at each checkpoint, assumptions, open questions |
| `audit/00_inventory.md` | Source inventory and limitations |
| `audit/01_comment_log.csv` | Every marker comment, one row each |
| `audit/02_audits/A<n>_<course>.md` | One file per assignment audit |
| `audit/03_expectations_patterns.md` | Phase 2 outputs |
| `audit/04_rules.md` | Phase 3 ruleset and priorities |
| `audit/guide_master.md` | Markdown master of the .docx guide |
| `audit/report-writing-method.md` | The AI method file |

At the start of every phase, read `state.md` and apply recorded corrections. At every checkpoint, append the user's answers to `state.md`.

---

## Phase 0: Intake and inventory

**Goal:** know what material exists, what can be read, and how assignments group, before any judgement.

1. List every attached file. Group by assignment; assign IDs A1, A2, ... chronologically where dates are known.
2. Per assignment record: course code and name, assessment title/number, task type, individual or group, word limit, weighting, semester/date, overall mark/grade, and whether these exist: brief, rubric, criterion marks, submitted report, marked copy, inline annotations, overall feedback, appendices/data/code, exemplars.
3. **Test annotation extraction now.**
   - **DOCX:** unzip and read `word/comments.xml`; map each comment to its anchored text via `commentRangeStart`/`commentRangeEnd` IDs in `word/document.xml`. Check tracked changes (`w:ins`, `w:del`).
   - **PDF:** PyMuPDF (`fitz`): iterate `page.annots()`; capture type, content, author, and text under the rect (`page.get_textbox(annot.rect)`). Highlights and strike-outs often have no content; record the highlighted text. Check whether rubric selections appear as highlighted cells.
   - **Handwritten or scanned marks:** render pages to images and view them. Mark uncertain readings as [illegible].
   - **Pasted LMS feedback:** treat as overall feedback; location unknown.
4. Record per file which method worked and what could not be read.
5. Propose a course-nature grouping (business/management, analytics/data, economics/econometrics, finance/accounting, marketing, research/theory-heavy, reflective, other). Only categories the materials support. A course with several assessment types gets several entries.
6. For group assignments, ask which sections the user wrote.

### Checkpoint 0

Present the inventory, extraction results, missing items, proposed grouping and chronology. Ask (max 4 questions, AskUserQuestion when available): grouping and order correct? missing rubrics/briefs/marked copies available? which group-work sections were theirs? any context that affected a result? Do not start Phase 1 until confirmed unless told to run straight through.

---

## Phase 1: Assessment standard and individual audits

**Goal:** audit each assignment on its own terms. **One or two assignments per response.** No cross-assignment patterns yet.

### 1.1 Reconstruct the standard

- Task verbs and what each demands (e.g. "evaluate" requires judgement against criteria).
- Deliverables mapped to expected sections.
- Criteria and weightings.
- What the task fundamentally rewards: conceptual knowledge, critical evaluation, theory applied to a case, evidence synthesis, quantitative validity, recommendations, reflection, professional communication, or a mix.
- **Band ladder** per criterion in observable terms: minimum compliance → competent → high quality → top band. Quote the descriptor wording that separates bands and state what a marker would see on the page at each level.

### 1.2 Comment log

One row per comment in `01_comment_log.csv`:

`id, assignment, location, comment (verbatim if short, else close paraphrase), anchored_text, polarity, category, criterion, severity (minor/moderate/major), symptom, root_cause, scope (isolated/symptomatic), smallest_fix, draft_rule, writing_stage, confidence`

`writing_stage` is the stage where the problem originated: decode brief / plan / research / analyse / draft / verify / rubric audit / final QC. This tags each finding to the method step that prevents it.

**Categories:** factual/technical error; conceptual misunderstanding; insufficient depth; missing justification; weak evidence; poor integration of evidence; unclear explanation; task-response mismatch; instruction not followed; structure/logic; methodology; presentation; referencing; limitation inherent in data or task.

For ambiguous comments, list plausible readings and choose the one best supported by context, with confidence.

### 1.3 Criterion-by-criterion evaluation

| Criterion (weight) | Band / mark | Gap to next band (descriptor difference) | Evidence in report | Comment IDs | Strengths | Weaknesses / gaps | Root cause | Correction |

If criterion marks are unavailable, say so and evaluate qualitatively. Never estimate marks.

### 1.4 Unflagged gaps

Compare brief and rubric line by line against the report and review the levels below. Record **only findings not already in the comment log**, labelled [I] with confidence:

- A. Purpose and argument: answers the actual question; clear central argument; every section serves it.
- B. Structure: follows the task; logical progression; balance matches weighting; no repetition.
- C. Paragraphs: clear purpose; claim supported; significance explained; link to the question.
- D. Evidence: relevance, credibility, currency; synthesis vs listing; claim-to-citation traceability.
- E. Analysis: mechanisms, alternatives, comparison, prioritisation, implications; correlation vs causation; statistical vs practical significance.
- F. Discipline execution: method fits problem; calculations correct; assumptions stated; recommendations feasible.
- G. Presentation: tables and figures labelled, sourced and interpreted; appendices support rather than replace analysis.
- H. Compliance: brief, word limit, referencing, internal consistency.

### 1.5 Assignment profile and paired examples

In `02_audits/A<n>_<course>.md`: identity, task type, main challenge, result, strengths, weaknesses, consequential gaps, top 3 lessons, and 1 to 2 **paired examples**: original excerpt (with location) → issue → comment ID or rubric line → why → improved version → why stronger → transferable lesson. Preserve meaning and evidence; if the fix needs new research or data, say so. Include at least one positive example where evidence allows. These examples become the weak/strong examples in the method.

### Checkpoint 1 (after each batch)

Present per assignment: result, top 3 strengths, top 3 weaknesses, and every Low or Medium confidence interpretation. Ask the user to correct misreadings. Confirm all audits before Phase 2.

---

## Phase 2: Marker expectations and cross-assignment patterns

### 2.1 Marker expectations

Three tiers, each citing comment IDs or rubric lines: **explicit**; **strongly supported implicit**; **tentative** (with confidence and a competing reading). Separate individual-marker preferences from course, institution and discipline conventions. Address: what counts as convincing justification; how much evidence; what separates adequate from sophisticated; the discipline's form of critical thinking; when to quantify, qualify, compare or contextualise; expected independent judgement; what markers treat as incomplete.

### 2.2 Patterns

Class: **persistent**, **course-specific**, **assignment-specific**, **emerging**, **unverified hypothesis**.

| Pattern | Strength/weakness | Class | Supporting IDs | Frequency | Severity | Confidence | Writing stage | Intervention |

"Recurring" requires evidence from more than one assignment.

### 2.3 Longitudinal trend

What was corrected, what persisted despite feedback, what is new, what transferred. Compare equivalent criteria, not overall grades; account for task difficulty, rubric design and marker.

### 2.4 Course-nature profiles

For each category present: priorities, capabilities assessed, rubric emphases, conventions of strong work, the user's recurring strengths and weaknesses there, competent vs top-band standard, lessons that transfer and lessons that must not.

Diagnostic prompts (use where relevant):
- **Business/management:** problem definition; frameworks used to generate insight, not just applied; alternatives evaluated; stakeholders; feasibility, resources, risk; recommendations traceable to analysis.
- **Analytics/data:** data quality; variable definitions; EDA; method justification; assumptions and validation; practical significance; visuals; reproducibility; limitations; decisions. Treat correctness, validity, insight and usefulness separately.
- **Economics/econometrics:** theory and mechanism; specification; functional form; identification; coefficient interpretation in correct units; inference; robustness that addresses a real concern; economic vs statistical significance; association vs causation.
- **Finance/accounting:** assumptions; valuation logic; risk and return; numerical accuracy; indicator interpretation; sensitivity and scenarios; forecast limits; commercial implications.
- **Marketing:** insight from evidence; segmentation and targeting logic; frameworks applied to the specific market; measurable objectives; feasible recommendations with metrics.
- **Research/theory-heavy:** synthesis vs summary; competing theories; source quality; research gap; qualified claims.
- **Reflective:** depth beyond chronology; experience linked to theory; assumptions surfaced; changed understanding; concrete future actions.
- **Other:** build from actual requirements.

### Checkpoint 2

Present top patterns and the expectation model. Ask whether they match the user's experience and whether any pattern has an explanation the files don't show (time pressure, group dynamics, unclear brief). Downgrade or drop patterns the context explains.

---

## Phase 3: Ruleset and priorities

### 3.1 Categories

- **A. Non-negotiable:** explicitly required, technically necessary, or repeatedly consequential.
- **B. Strengths to reinforce.**
- **C. Mistakes to avoid.**
- **D. Context-dependent:** state which courses or tasks.
- **E. Top-band practices,** grounded in actual descriptors.

### 3.2 Rule format

Each rule: ID (R01...), rule (imperative, one sentence), writing stage, why it matters (rubric language), evidence (assignment and comment IDs), when it applies, how to implement, weak example, strong example, verification question, priority tier, confidence, basis (explicit requirement / repeated feedback / observed performance / tentative inference).

Rules must be specific enough to execute. Not "provide deeper analysis" but what extra reasoning is needed, what evidence supports it, what the marker should see, and how to check it is done.

### 3.3 Priorities

Rank by frequency, severity, evidence of mark impact, rubric weighting, transferability, error risk and ease of correction.

- **Tier 1 Critical:** undermines task fulfilment, validity, accuracy or a major criterion.
- **Tier 2 High impact:** repeated weaknesses in analysis, evidence, reasoning or recommendations.
- **Tier 3 Refinement:** precision, coherence, efficiency, presentation.
- **Tier 4 Context-specific.**

No predicted grade gains. Finish with the **5 changes to make first**, each with its reason.

### 3.4 Contradiction check

List rules that conflict across courses and resolve each with a context condition ("In X courses do A; in Y courses do B").

### Checkpoint 3

Present rule titles by category and tier, the top 5 changes, and contradiction resolutions. Ask for corrections and whether the AI method file should also be packaged as a skill.

---

## Phase 4: Build the method

Build the AI method file first (it is the tighter, rule-only version), then the .docx guide, which adds explanation and evidence around the same rules. Rule IDs must match across both.

### 4.1 Deliverable 1: AI method file (`report-writing-method.md`)

Written as instructions to an AI that is planning, drafting or revising one of the user's reports. Imperative, compact, no narrative, no praise. Evidence appears only as short references (e.g. "[A2, A4; C-A2-07]") so the AI knows a rule is grounded without carrying the audit.

Structure:

```
# Personal Report-Writing Method: <user>
Version <n> | Built from <n> assignments across <courses> | Updated <date>

## 0. How to use this file
- Load with: report-planner (Sections 1-3, 5), first-draft (Sections 1-6), refine (Sections 1, 4, 6, 7), cite-audit (Section 3 evidence rules), report-formatting / rmit-harvard (Section 7 formatting rules).
- Precedence: assignment brief and rubric > this file > general skill defaults. If this file conflicts with the brief, follow the brief and flag the conflict.
- Identify the course nature first, then apply Section 5's matching module on top of Sections 1-4.

## 1. Non-negotiables (Tier 1)
<rule ID> <imperative rule> | check: <verification question>

## 2. Method by stage
### 2.1 Decode the brief and rubric
### 2.2 Plan (argument, rubric-aligned outline, word allocation by weighting)
### 2.3 Research and evidence
### 2.4 Analyse (Claim -> Evidence -> Interpretation -> Evaluation -> Implication -> Link to task; when to compress)
### 2.5 Draft (introduction, analytical paragraphs, discussion, recommendations, conclusion, reflection if required)
### 2.6 Verify (facts, calculations, citation-claim alignment, internal consistency)
### 2.7 Audit against rubric (criterion by criterion; test quality, not heading presence)
Each stage: the steps, then the rules that apply (IDs), then the known failure modes for this user.

## 3. Evidence and referencing rules

## 4. Known failure modes (self-check list for the AI while drafting)
<pattern> -> what it looks like on the page -> what to do instead. [evidence ref]

## 5. Course modules
### <course nature>: what markers reward, extra rules, extra checks, lessons NOT to transfer here

## 6. Strengths to keep using

## 7. Voice and formatting
The user's report voice rules and referencing style, plus any course-specific presentation rules from the audit.

## 8. Pre-submission gate
Ordered checklist, Tier 1 first. The AI runs this before returning any full draft and reports any failed check.

## 9. Open hypotheses
Tentative rules to test, not enforce.
```

Keep it tight enough to load as context alongside other skills: prefer one line per rule plus its check. Target roughly 1,500 to 4,000 words depending on the number of courses; split course modules into separate files (`method-<course>.md`) if it would exceed that.

If the user wants it as a skill, propose it with `propose_skills` (name e.g. `my-report-method`, description stating it should be loaded whenever planning, drafting, revising or auditing one of the user's reports), body = the method file.

### 4.2 Deliverable 2: user guide (`Report_Writing_Method.docx`)

Build with the docx skill. Apply the report-formatting skill's page setup, fonts and heading hierarchy unless the user asks otherwise. Same rule IDs as the AI file.

**Part 1: Quick reference (front, readable in five minutes)**
1. Top 5 changes.
2. Non-negotiable rules.
3. Pre-submission checklist.

**Part 2: The method**
4. Your profile as a writer: biggest strengths and biggest mark-losers.
5. What your markers expect, including a glossary of feedback phrases you actually received, what they mean and the fix.
6. The method by stage (decode → plan → research → analyse → draft → verify → rubric audit → final QC → after feedback). Each stage: steps, rules with weak/strong examples from your own work, and checks.
7. Course-specific modules.
8. Full ruleset (A to E) and priority tiers.

**Part 3: Templates**
9. Assignment deconstruction sheet.
10. Rubric-to-report mapping matrix.
11. Evidence and reasoning audit.
12. Top-band quality audit.
13. Feedback decoder and post-submission reflection log.
14. AI-assisted workflow: **only if requested**; cover claim and source verification and each course's AI-use rules.

**Part 4: Evidence appendix**
15. Source inventory and limitations; assumptions.
16. Condensed assignment audits.
17. Pattern table.
18. Evidence index: each rule → assignments, criteria, comment IDs.

Also deliver `01_comment_log.csv` and the rules database as an .xlsx (xlsx skill) if the user wants to track them.

Build in stages: outline, then each part. If material is large, produce Parts 1 to 3 and Part 4 as two .docx files rather than compressing analysis. Keep `guide_master.md` in sync.

### 4.3 Self-review before delivery

Check and fix:
- Every assignment, rubric and readable comment is represented (count log rows against extraction totals).
- Every rule has evidence, a stage, and a verification question; tentative rules are labelled and kept out of Section 1.
- Rule IDs and wording match between the AI file and the .docx.
- The AI file contains no narrative or analysis that an AI would not act on.
- No finding is analysed in full in more than one place.
- Universal and course rules are separated; contradictions resolved with conditions.
- Examples trace to real passages with locations.
- No invented marks, comments, sources or grade predictions.
- Test the AI file: mentally apply it to one past brief and confirm it would have prevented that assignment's top weaknesses. Fix rules that would not.

Deliver both files with SendUserFile, then state in the reply what the materials could not resolve so future assignments can test it.

---

## Maintenance mode (new marked assignment)

1. Read `state.md`, `01_comment_log.csv`, `04_rules.md`, `guide_master.md` and `report-writing-method.md`.
2. Run Phases 0 and 1 for the new assignment only.
3. Update patterns: strengthened, weakened, resolved, new.
4. Update rules: confirm, revise, retire, or add. Note whether following a rule improved the relevant criterion.
5. One checkpoint: present the changes.
6. Regenerate both deliverables, increment the version number, and add a changelog line at the top of each.

## Voice

- **.docx guide:** plain, direct, formal English; second person for instructions ("Before drafting, map every task verb..."). No padding, no unsupported praise, no reflexive hedging; uncertainty stated plainly with a confidence label.
- **AI file:** imperative instructions to the AI. One rule per line where possible.

## Working unattended

If the user has said to run straight through or is unavailable at a checkpoint, take the most reasonable reading, record it under Assumptions in `state.md`, continue, and list every assumption in the evidence appendix.
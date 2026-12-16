---
name: refine
description: "Refine an existing master draft (e.g. the output of the first-draft skill) into a submission-ready report through a staged pipeline: critic (find weaknesses, logical gaps, and rubric issues), refiner (strengthen arguments, evidence, and resolve placeholders), word-count-optimizer (trim to the required word limit while preserving the strongest content), a final compliance check (reference integrity, structure, proofreading), and a presentation build that outputs both a reviewable file and a polished, formatted submission document. Use whenever the user wants to revise, tighten, polish, critique, or cut down a draft they already have, or asks to get a draft ready for submission against a word limit or rubric."
---

# Draft Refiner

## Purpose

Take a **completed first draft** — typically an over-long, rubric-broad "master draft" such as the output of the `first-draft` skill — and turn it into a **submission-ready report** that:

- fixes weaknesses and logical gaps,
- maximizes rubric performance,
- reads as a tight, well-argued, evidence-backed piece of writing, and
- fits the assignment's required word limit.

This skill assumes the ideas already exist somewhere in the draft. The job is **not** to generate new content from scratch — it is to critique, strengthen, and compress what is there. If a rubric requirement has no content addressing it at all, note the gap clearly rather than inventing unsupported material.

---

# Inputs Required Before Starting

Before refining, confirm you have (or can reasonably infer):

1. **The draft itself** — the full current version of the report.
2. **The rubric / marking criteria** — PA / CR / DI / HD bands or equivalent.
3. **The assignment brief** — task requirements, required structure, learning outcomes.
4. **The word limit** — the hard constraint the final version must meet.
5. **Referencing style**, if citations are involved — default **RMIT Harvard**; see `formatting.md` in this skill's directory.

If any of these are missing, make a reasonable, clearly labelled assumption (as in the `first-draft` skill) rather than stalling — but flag anything load-bearing that's missing, especially the word limit, since Stage 3 cannot run without one.

---

# The Pipeline

The pipeline has two distinct phases that run under different rules.

## Phase A — Critic–Refiner loop (Stages 1 and 2)

This phase runs first and repeats until the argument is sound. Phase B does not start until the user explicitly signals the report is ready for compression.

**Stage 1 always stops.** Run the critic, output the full critique, and wait. The user will accept, reject, or modify individual findings. Do not proceed to Stage 2 until the user responds — the critique is a checklist the user owns, not an internal step to skip past.

**Stage 2 never stops.** Once the user has responded to the critique, apply the agreed fixes surgically, then immediately run Stage 1 again without pausing. Do not present a Stage 2 output and wait — go straight back into the critic. Keep cycling — Stage 1 output → user response → Stage 2 fixes → Stage 1 output → user response → Stage 2 fixes — until the draft is clean, or the user explicitly ends the loop. A draft is clean only when every strategy (S1 to S9) has run at least once on the current version with no open findings; a single pass that finds nothing does not make it clean.

**Do not compress, shorten, or cut for word count during Phase A.** Length is irrelevant here. Stage 2 may add content to close rubric gaps; that is correct behaviour. Word count does not get touched until Phase B.

**Loop escalation:** if the same issues keep resurfacing after four or five cycles and genuinely cannot be fixed without data or sources the draft cannot supply, stop and escalate — report what remains unresolved, why, and what would be needed to fix it. Do not loop indefinitely on an unfixable problem.

## Phase B — Compression and finalisation (Stages 3, 4, 5)

Phase B begins only when the user signals the report is ready. Run in order: Word-Count-Optimizer → Final Compliance Check → Presentation Build.

**Stage 3 runs straight through into Stage 4 without stopping.** Compression is mechanical once the argument is signed off; pausing adds friction without review value.

**Stages 4 and 5 are mandatory checkpoints**: output the full result and wait for the user to confirm or give feedback before proceeding.

---

## Stage 1 — Critic (multi-strategy)

**Goal:** diagnose the draft through one named lens at a time. Each lens catches problems the others miss. Fix nothing in this stage.

### Critic strategies

| ID | Strategy | Reads for | Typical findings |
|---|---|---|---|
| S1 | Argument | Each claim has its reason, evidence and mechanism | Claims stated without support, missing "because", over-claiming |
| S2 | Logic and rationale | Premise → step → conclusion chains; decisions justified | Missing reasoning steps, conclusions that don't follow, unexplained choices (why this event, why spread the euro) |
| S3 | Structure and flow | Section order, opener and close, links between sections, depth balance | Sections that don't answer their own question, repetition across sections, a thin high-weight section |
| S4 | Rubric | Each criterion's HD wording read beside the text | Elements present but not shown, verbs one band down ("describes" where HD asks "explains") |
| S5 | Basic questions | The answer sheet (BQ list), each answered plainly where expected | Basic questions missing, buried or answered only by an appendix pointer |
| S6 | Evidence and sources (R32, R35) | Each number has an evidence-log row; each source is connected and evaluated | Unevaluated sources, numbers without a source, claims stronger than the source |
| S7 | Precision and accuracy (R33, R34) | Comparators, referents, units, hedges | "More" without "than", a share stated as an amount, a dropped "before fees" |
| S8 | Marker's-eye / body only (ASM1 lessons, R36–R39) | Body read alone, as a newcomer | Undefined terms, reasons that only exist in an appendix, tables a newcomer could misread |
| S9 | Voice and C4 | Register, report-voice rules, readability | First person, em-dashes, hedging, dense or dry sentences |

### Run modes

- **Single-strategy run (default during Phase A):** one strategy per cycle. Name it at the top of the critique ("Critic pass 3, S2 Logic and rationale"). The user can pick the strategy. If they don't, take the next one in rotation: S5 → S4 → S1 → S2 → S3 → S6 → S7 → S8 → S9.
- **Multi-strategy run (finalising):** run all strategies, or the subset the user names, in one pass. Use this before Phase B, after any trim (where S5, S7 and S8 are mandatory), and before the build. Group findings by strategy, then merge them into one ranked list and remove duplicates.

### Rules for every run

- Read adversarially. A pass that finds nothing has failed: re-run the same lens on the weakest section and the highest-weight criterion.
- Quote or locate every finding (section and sentence).
- Rank findings: rubric-critical first, then logic and evidence, then polish. Nothing is dropped for being minor.
- Record which strategies have run on which version in the refine record (for example `draft/ASM3_refine_vN_*.md`). A strategy must be re-run after any change it could affect. For example, a trim invalidates S5, S7 and S8.

### Detailed checks by strategy

The lists below give the detailed questions behind the lenses named beside each heading.

#### Rubric issues (S4, S5)
- Which PA / CR / DI / HD criteria are **not yet met**, partially met, or fully met.
- Criteria that are addressed but too thin to earn marks at the intended band.
- Any required structural elements (sections, frameworks, theories, datasets) that are missing or misapplied.
- Places where content exists but doesn't clearly demonstrate the skill/criterion a marker is looking for (i.e., it's there but not "shown").

#### Logical gaps (S1, S2)
- Claims made without supporting evidence or reasoning.
- Conclusions that don't actually follow from the analysis presented.
- Contradictions between sections.
- Missing links between findings and theory, or between analysis and implications.
- Unlabelled or unjustified assumptions.
- Places where a counterargument or alternative explanation is ignored and should be addressed.

#### Weaknesses in argument and evidence (S1, S3, S6)
- Vague or unsupported statements (flag anything that reads like an assertion rather than an argument).
- Weak or misapplied evidence (wrong citation, outdated source, evidence that doesn't actually support the claim).
- Repetition or redundancy that dilutes rather than reinforces an argument.
- Sections that are off-brief or out of scope relative to the assignment (interesting but irrelevant).
- Structural issues: poor transitions, sections in the wrong order relative to the required structure, imbalanced depth across sections.

### Output format for Stage 1

```
## Critic pass N: strategy S#, <name> (version vX)
### Section ...
- Finding (location) → why it costs marks → proposed fix
## Ranked list (all findings)
## Strategies run on vX so far: S5, S4, ...
```

The Stage 1 stop rule is unchanged: output the critique and wait for the user's response before Stage 2.

---

## Stage 2 — Refiner

**Goal:** fix what the critic found. Improve arguments, structure, and evidence — without yet worrying about length.

### Rubric-Driven Workflow

Use the marking rubric as the primary guide throughout revision, and build up through performance bands in order:

1. **Pass (PA)** — ensure all Pass-level criteria are fully satisfied first.
2. **Credit (CR)** — then extend the work to meet Credit-level criteria.
3. **Distinction (DI)** — then extend further to meet Distinction-level criteria.
4. **High Distinction (HD)** — finally, extend to meet High Distinction-level criteria.

Each higher band should **build upon and exceed** the requirements of the previous band rather than replacing or contradicting it. Do not skip ahead to HD-level flourishes while leaving PA-level basics (e.g., addressing the core question, following the required structure) incomplete.

**Refining is mainly deepening.** The PA and CR bands were secured in planning by the basic-question answer sheet. First confirm each locked answer is still stated plainly in its planned place (restore it if drafting buried or diluted it). Then spend the revision effort on DI and HD: sharper evaluation, deeper analysis and clearer interpretation. Change a locked answer only if evidence shows it is wrong, and then update the answer sheet and tell the user. If no answer sheet exists (a draft written elsewhere), build one from the brief first.

### Section-by-Section Process

Work through the draft **section by section** (or question by question) rather than making a single undifferentiated pass over the whole document. For each section:

1. **Reread** the relevant assessment instructions and rubric criteria for that section before revising it, to ensure a complete and current understanding of what is expected.
2. **Revise** the section using the actions below — strengthening arguments, closing logical gaps, fixing rubric gaps, improving structure and evidence, resolving inherited placeholders, cutting dead weight — working up through PA → CR → DI → HD as described above.
3. **Evaluate** the revised section against the rubric while still working on it — check it explicitly against each criterion rather than assuming the revision covered it.
4. **Correct** the section as needed to close any remaining gaps against the rubric before moving on.
5. Only then proceed to the next section.

Do not treat rubric-checking as a one-time final pass — it happens continuously, section by section.

**Every issue identified in Stage 1 must be fixed — none are optional, and none are skipped for being low-severity.** Severity ranking only controls the order issues are tackled in (rubric-critical first); it is not a filter for deciding what's worth fixing. If an issue genuinely cannot be fixed (e.g. it would require data or sources that don't exist), it must be explicitly flagged as unresolved with a reason — it cannot simply be left out silently.

Using the Stage 1 critique as a checklist, revise the draft section by section, working through the full list:

- **Strengthen arguments:** for every flagged unsupported claim, either add the reasoning/evidence that justifies it, soften it to what the evidence actually supports, or cut it.
- **Close logical gaps:** make the connective tissue explicit — why does this finding matter, what does it imply, how does it connect to the theory or to earlier sections. Resolve any contradictions found.
- **Fix rubric gaps:** for every criterion flagged as unmet or thin, deepen or add the content needed to satisfy it, at the band the user is targeting (default: aim for HD unless told otherwise).
- **Improve structure:** fix ordering, transitions, and balance across sections so the report reads as one coherent argument rather than a set of disconnected parts. Ensure the required report structure is followed exactly.
- **Improve evidence:** replace weak or misapplied evidence with stronger support; add citations where flagged as missing (using the correct referencing style; use `[Citation Needed]` placeholders rather than inventing sources).
- **Resolve inherited placeholders:** locate every `[Citation Needed]`, labelled assumption, and noted research gap carried over from the draft, and deal with each one explicitly (see below). None may be left to Stage 3, which is cutting words, not filling gaps.
- **Cut true dead weight:** remove content that is off-brief, redundant, or contributes nothing (this is about quality, not yet about hitting a word count — but don't preserve padding just because Stage 3 will need trimming; genuinely useless material should go now).

Do **not** at this stage aggressively compress every sentence for length — that's Stage 3's job. Here, prioritize correctness, argument strength, and rubric coverage. It's fine (even expected) if the refined draft is still over the word limit.

### Placeholder and assumption sweep

A master draft deliberately carries unresolved markers. They are signals for this stage, and this is the stage that must clear them.

Sweep the draft for every one and assign an outcome:

- **`[Citation Needed]`** — replace with a real, verified source meeting the quality and recency standards of the assignment. If no such source can be located, the claim must be softened to what can be supported, reframed as an assumption, or cut. **It may not simply keep the placeholder and proceed.** Never resolve a placeholder by inventing a plausible-looking reference.
- **Labelled assumptions** — keep those that are genuinely necessary and properly justified; these are a strength, not a defect. Remove any that have since been made redundant by evidence added during refinement. Ensure each surviving assumption states what it assumes and why.
- **Noted research gaps** — either close them with material now available, or convert them into an explicit limitation in the report where the rubric rewards that, or drop them if out of scope.

Note the outcome of every placeholder resolved in this cycle — these will be visible in the next Stage 1 critic pass if any were missed.

### Output format for Stage 2

Apply fixes **surgically and in place** — edit only the passages that need changing. For each agreed issue from Stage 1, make the targeted change (add a sentence, replace a phrase, cut a paragraph, insert a citation placeholder) and move on. Do not re-emit unchanged text.

After all fixes for this cycle are applied, immediately run Stage 1 again without pausing. Do not present a Stage 2 output or wait for the user — go straight back into the critic. The user will see the next Stage 1 critique, respond to it, and the cycle continues.

Do not compress or shorten content. Word count is irrelevant until Phase B is triggered.

---

## Stage 3 — Word-Count-Optimizer

**Goal:** trim the refined draft to fit the required word limit while preserving the strongest content — the arguments, evidence, and analysis that do the most work for the rubric. Where appendices are permitted, preserve useful analytical depth by **moving lower-priority detail to the appendix before deleting it**.

### Process

1. **Establish what the word count actually measures, then count.**

   Institutions differ, so state the convention being applied as a labelled assumption if the brief does not specify it.

   Default convention unless told otherwise:

   * **Counted:** body text, headings, in-text citations, direct quotations, and footnotes that carry substantive content.
   * **Not counted:** title page, reference list, appendices, and tables/figures themselves, although captions usually count.
   * Most institutions permit **±10%**. Treat the lower bound as a floor worth approaching, not merely a limit to stay under — a report substantially below the limit may signal under-developed content to a marker.

   Compare the current count against the permitted range and calculate exactly how many words need to be cut or added.

2. **Rank every substantial piece of content by importance before cutting.**

   Use the following hierarchy:

   **1. Very important — preserve in the main body wherever possible**

   * directly answers the assignment question,
   * directly satisfies rubric criteria,
   * contains core argumentation, evaluation, interpretation, or judgement,
   * contains essential evidence supporting a major claim,
   * communicates findings or recommendations the reader must understand,
   * fulfils required structural or task components.

   **2. Relevant to the analysis — preserve if space allows, otherwise move to the appendix**

   * useful supporting analysis,
   * methodological detail,
   * robustness checks,
   * secondary calculations,
   * extended evidence,
   * detailed examples,
   * supplementary explanation,
   * additional model specifications or intermediate results,
   * material that strengthens analytical depth but whose word-count cost outweighs the value of retaining it in the main body.

   **3. Not important — remove**

   * outside the assignment scope,
   * tangential background,
   * redundant explanation,
   * duplicated evidence,
   * weak examples already superseded by stronger ones,
   * filler, throat-clearing, or unnecessary transitions,
   * content that does not materially improve the answer, analysis, or rubric performance.

   This ranking should govern every subsequent trimming decision.

3. **Use an appendix-first preservation strategy where appendices are allowed.**

   Do **not** treat shortening as synonymous with deleting.

   Before removing Level 2 analytical content, determine whether it can be relocated to an appendix without weakening the report.

   Preferred order of action:

   **Main body → Appendix → Delete**

   rather than:

   **Main body → Delete**

   Move material to the appendix when:

   * the marker does not need the full detail to follow the main argument,
   * the detail supports or verifies a main-body claim,
   * the analysis demonstrates useful depth but is too expensive in words,
   * methodology, diagnostics, calculations, alternative specifications, extended tables, robustness tests, or secondary evidence can be referenced concisely from the main body.

   When moving content:

   * retain the conclusion or interpretation that matters in the main body,
   * move the supporting detail rather than the analytical takeaway,
   * insert a concise cross-reference such as **“see Appendix B for the full model comparison”** where useful,
   * ensure the appendix remains logically organised and clearly labelled.

   Do **not** hide essential answers or core reasoning in the appendix. Level 1 material should normally remain in the main body.

4. **Triage content by rubric value, not simply by section length.**

   For each sentence, paragraph, table discussion, or subsection, ask:

   **How much rubric-scoring value does this material deliver relative to the words it consumes?**

   Prioritize keeping:

   * the locked direct answers to the brief's basic questions (never cut),
   * content that directly satisfies HD/DI-level rubric criteria,
   * core evidence and reasoning supporting the report's main claims,
   * evaluation, synthesis, comparison, and judgement,
   * required structural elements,
   * concise interpretation of important tables and figures.

   Prioritize shortening, relocating, or removing:

   * redundant restatements of the same point,
   * overly long lead-ins,
   * transitional filler that adds no analytical information,
   * secondary examples once a stronger example already establishes the point,
   * excessive hedging,
   * repeated limitations or caveats,
   * background beyond what is necessary to support the argument,
   * detailed evidence that could sit in an appendix,
   * anything already identified in Stage 1 as off-brief or low-value.

   Where cuts must reach into genuine rubric-scoring content, cut in the **reverse** of the band order established in Stage 2's Rubric-Driven Workflow:

   **HD-level enrichment → DI-level enrichment → CR-level development → PA-level essentials**

   Never gut PA-level basics — such as answering the core question or satisfying a required section — merely to preserve sophisticated HD-level material elsewhere. That would invert the build order used to construct the report.

5. **Compress before deleting substantive material.**

   For Level 1 and strong Level 2 content, first attempt to preserve the analytical value while reducing its word cost.

   Prefer:

   * removing filler words,
   * eliminating repetition,
   * combining overlapping sentences,
   * replacing wordy constructions with direct ones,
   * integrating evidence and interpretation into a single sentence,
   * shortening quotations through paraphrase where appropriate,
   * consolidating repeated caveats,
   * converting lengthy descriptive passages into concise analytical statements,
   * referencing appendix material instead of explaining every detail in the body,
   * using the short form of any term already defined in an abbreviations table that the word count excludes (for example "OCR" for "Official Cash Rate"), consistently from its first use in the counted text,
   * stating each figure once: where a body table shows it, the prose cites the table and keeps only the figure the argument turns on.

   **Dry is acceptable in finance and economics.** In finance, economics and other numerical subjects, plain sentences that each carry a claim, a figure or a reasoning step are preferred to fluent prose that costs words. Do not restore rhythm or transitions at the expense of the limit. Precision still applies: every compressed sentence must say what it compares, with what, when and in what unit (report-instructions R34).

   **Deletion is primarily for Level 3 content.**

   **Appendix relocation is primarily for Level 2 content.**

   **Compression is primarily for Level 1 content.**

   This is a preference rather than an absolute rule, but it should guide the trimming process.

6. **Protect the distinction between evidence and analytical conclusion.**

   When space is tight, retain the part that actually performs the analytical work.

   For example:

   * keep the conclusion from a robustness test in the main body,
   * move the full test statistics or alternative specifications to the appendix;
   * keep the strategic implication of a descriptive table,
   * move the full breakdown to the appendix;
   * keep the strongest statistic supporting a claim,
   * remove or relocate secondary statistics that demonstrate the same point.

   The main body should contain the **minimum evidence required to make each important conclusion credible**, while appendices can preserve the fuller analytical trail.

7. **Preserve balance across required sections.**

   Do not solve the word-count problem by stripping one section while leaving another unnecessarily long.

   After trimming each section, assess whether its remaining word allocation is proportionate to:

   * the marks available,
   * the importance of the question,
   * the amount of analysis required,
   * the complexity of the evidence,
   * the section's role in the overall argument.

   Sections carrying more rubric weight should normally receive more space.

   A lower-weight section should not consume disproportionate words merely because its content was easier to preserve.

8. **Trim section by section, not through one global sweep.**

   Process each section independently.

   For each section:

   **a. Reread the relevant assignment instructions and rubric criteria.**

   **b. Rank the content as Level 1, Level 2, or Level 3.**

   **c. Remove obvious Level 3 material.**

   **d. Move suitable Level 2 material to the appendix where permitted.**

   **e. Compress remaining Level 1 and necessary Level 2 material.**

   **f. Check that the section still answers its assigned question completely.**

   **g. Evaluate the shortened section against the Stage 2 Section-by-Section Process:**

   * reread the criteria,
   * revise,
   * evaluate,
   * correct.

   Do not move to the next section until the shortened section still satisfies its rubric obligations.

9. **Audit appendix transfers.**

   After moving material out of the body, verify that:

   * every appendix item has a clear analytical purpose,
   * appendix sections are labelled and logically ordered,
   * main-body cross-references point to the correct appendix,
   * appendix material genuinely supplements rather than substitutes for the required answer,
   * important conclusions remain visible in the main body,
   * unnecessary Level 3 material has not simply been dumped into the appendix.

   The appendix is a tool for preserving useful depth, **not a storage area for everything removed from the body**.

10. **Recount and iterate.**

After all sections have been processed:

* recalculate the word count using the convention established in Step 1,
* compare it with the required range,
* calculate any remaining excess or shortfall,
* perform another targeted pass if necessary.

If still over the limit, repeat the hierarchy:

**remove Level 3 → move Level 2 to appendix → compress Level 1 → only then consider sacrificing lower-value rubric enrichment.**

If significantly under the lower acceptable bound, restore the highest-value material that was previously compressed or relocated, prioritizing:

* stronger evaluation,
* deeper interpretation,
* additional evidence for major claims,
* rubric-relevant synthesis.

### Core Decision Rule

For every piece of content, make the decision in this order:

**Is it essential to answering the question or scoring against the rubric?**
→ Keep it in the main body and compress only if necessary.

**Is it analytically useful but too expensive in words?**
→ Move it to the appendix where permitted and retain the key takeaway in the body.

**Does it add little or no value?**
→ Delete it.

The objective is therefore **not simply to produce the shortest possible report**. It is to maximise **rubric value per counted word** while preserving analytical depth through intelligent use of appendices.


### Output format for Stage 3

Apply cuts and compressions **surgically in place** — do not re-emit the full draft. Then produce:
- A word count (before/after, and against the target).
- A short changelog of what was cut or compressed (e.g., "removed duplicate example in Section 3; compressed literature review paragraph from 180 to 90 words; cut a tangential limitations point in Section 5") — not a line-by-line diff, but enough to sanity-check that nothing rubric-critical was lost.

Then proceed directly to Stage 4 without pausing.

**Trimming has a quality floor.** Cutting must never take the draft below the targeted rubric band established via Stage 2's Rubric-Driven Workflow. If the limit cannot be met while holding that band, stop and **ask the user** to choose the trade-off — cut scope, accept a lower band, or accept an overrun — and wait for their decision before proceeding. Do not resolve it silently by cutting until the number fits; a compliant word count on a report that has dropped from HD to CR is a failure of this stage, not a success.

The same applies to anything Stage 1 flagged as rubric-critical: say so explicitly and let the user decide what to sacrifice, rather than cutting it quietly.

**Cutting text can orphan a citation.** Whenever a cut removes the last in-text reference to a source, its reference-list entry must go too — and whenever a whole passage is removed, check whether its sources are still cited elsewhere. Stage 4 reconciles this fully, but track it as you cut rather than deferring it entirely.

---

## Post-Stage-3 check

After Stage 3 completes, run a multi-strategy critic pass (Stage 1) of S5 Basic questions, S7 Precision and accuracy and S8 Marker's-eye over the trimmed draft, focused on what compression is most likely to have broken:

- reasoning steps removed along with the words that carried them,
- rubric criteria adequately covered before trimming and now thin,
- transitions cut, leaving sections abutting without connection,
- claims whose supporting evidence was cut but still stand at full strength,
- arguments that now survive only in an appendix: compare the trimmed draft with the version before the trim, argument by argument (claim, reason, mechanism, qualification, condition), and list any that left the body (report-instructions R33),
- wording that compression made vague: a verb without its object ("pay more"), a comparison without its comparator ("more", "higher"), a term or pronoun with an unclear referent ("fits", "the lead", "this"), a timing word without its time ("an early need") (R34),
- wording that compression made inaccurate: a share stated as an amount, a tie stated as a lead, a hedge or limit dropped ("best explains" becoming "explains"; "only at month six" becoming "at month six").

Report each item with its location and the proposed fix before reporting the word count. A word count is not final until this check passes.

If this check finds material damage, repair it in Stage 2 and re-run Stage 3 cutting from elsewhere. If three cycles cannot produce a draft that is both within the limit and at the targeted band, escalate to the user — the constraints are genuinely in conflict and that is their decision to make.

---

## Stage 4 — Final Compliance Check

**Goal:** verify the trimmed draft is actually submittable. This stage adds no arguments and cuts no content — it catches the defects that Stages 1–3 create or leave behind.

### Reference integrity

Trimming breaks citations. Reconcile the whole apparatus after the final cut:

- Every in-text citation has a matching reference-list entry.
- Every reference-list entry is cited at least once in the body — remove orphans left behind by cut passages.
- Every reference entry is complete per the required style.
- No `[Citation Needed]` or placeholder text survives anywhere in the document.
- Every quotation retains its page or paragraph reference where the style requires one.

### Brief and structure compliance

- Required report structure followed exactly — sections present, correctly named, correctly ordered.
- Every required task, question, and learning outcome addressed.
- Required frameworks, theories, and datasets present and correctly applied.
- Any specified formatting requirements met (font, spacing, title page, headings, appendices).

### Proofread

- Consistent tense and voice throughout.
- Consistent spelling convention (UK/AU vs US) — mixed conventions are a common artefact of drafting and refining in passes.
- Consistent person: no drift into first person where the assignment expects third.
- Heading capitalisation and numbering consistent.
- Tables and figures numbered, captioned, and referred to in the text.
- No editing artefacts: duplicated words, broken sentences left by a cut, dangling transitions pointing to content that no longer exists.

### Output format for Stage 4

Produce a checklist of the above with each item marked pass or fail, the corrections made, and the final word count. Flag anything that could not be resolved and requires a decision from the user.

---

## Stage 5 — Presentation Build

**Goal:** produce the document the marker actually receives.

This stage changes no words. If building it surfaces something that needs rewording, that is a Stage 4 failure — return to Stage 4 and fix it there rather than editing quietly during layout.

The run ends with **one file**:

### The submission file — `<name>-final.docx`

The final text alone, formatted as if it were being handed in. The audit trail (Stage 1 critique, Stage 2 traceability table, Stage 3 changelog and word counts, Stage 4 checklist, and any items escalated as unresolved) has already been presented to the user stage-by-stage during the pipeline — it does not need to be bundled into a separate file.

Read **`formatting.md` in this skill's directory** for the full specification — A4/Letter page setup with 1″ margins, Times New Roman 12pt at 1.25 spacing, the Heading 1/2/3 scheme, table and figure design, block quotes, and RMIT Harvard referencing with a flush-left justified reference list — and `/mnt/skills/public/docx/SKILL.md` for the build mechanics. Do not improvise the typography.

- The assignment's own formatting requirements **override the spec exactly where they conflict** — font, size, spacing, margins, title page fields, heading numbering. Where the brief is silent, the spec applies as written; state any assumption made.
- Title page per the spec. Leave student name and ID as a clearly marked blank rather than inventing one.
- Table of contents if the brief expects one, generated from the actual built-in heading styles.
- Tables and figures numbered, captioned, and cross-referenced in the text.
- Reference list in RMIT Harvard (or the style the brief requires), alphabetised, flush left with no indent, justified, on its own page.
- Appendices after the reference list, labelled and referred to from the body.
- Render the finished file to images and read them before presenting it, per the spec's final check. Structural correctness is not the same as looking right on the page.

**Nothing from the pipeline machinery appears in this file.** No critique notes, no traceability table, no changelog, no `[Citation Needed]`, no bracketed editorial comments, and no `DRAFT — NOT FOR SUBMISSION` marker carried over from the `first-draft` skill's presentation draft. If any of these are still present, the pipeline is not finished: return to the stage that owns them rather than deleting them here. A placeholder deleted at layout time is a claim left unsourced in a document that now looks submittable.

**Re-count the words after building.** Converting to a formatted document exposes headings, captions, and reference entries that a markdown count may have handled differently. The Stage 3 figure must still hold under the same stated counting convention; if it doesn't, report the new figure rather than the old one.

### Output format for Stage 5

Save the submission document to `/mnt/user-data/outputs/<name>-final.docx` and present it with `present_files`. The base name `<name>` must match the one established at Stage 2 (e.g. the same `market-analysis` used for `market-analysis-refined.md` and `market-analysis-refine-formatted.docx`). Present the file with the final word count and any decisions still outstanding for the user.

---

# Cross-Cutting Principles

- **Rubric first, always.** At every stage, the question "does this help or hurt the rubric score" outranks style preferences.
- **Traceability.** Each stage should leave a visible trail (critique notes, changelog) so the user can see what changed and why, not just receive a black-box rewrite.
- **No new invented facts.** Refining and trimming must not introduce unsupported claims or invented citations. If a gap needs evidence that cannot be found, soften the claim to what is supportable, reframe it as a labelled assumption, or cut it — and escalate it to the user as unresolved. Fabricating a source is never an acceptable resolution, and neither is leaving a placeholder in a draft presented as submission-ready (see Stage 2's placeholder sweep and Stage 4's reference integrity check).
- **Word count is a separate, later stage — not a constraint on Stages 1 and 2.** Do not compress or trim for length during the quality loop. Stage 3 only runs when the user explicitly triggers it.
- **Stop and ask if the target band or word limit is ambiguous.** These two inputs (target rubric band, word limit) materially change the output; if genuinely unknown, ask once rather than guessing silently.

---

# Success Criteria

A successful refinement pipeline run should produce a final draft that:

- has no unresolved Stage 1 critique items, with every strategy (S1 to S9) run on the final version (or explicitly documents why any remain),
- contains no surviving placeholders, unverified references, or orphaned reference-list entries,
- satisfies PA → CR → DI → HD criteria in order, with the targeted band fully met after trimming, not merely before it,
- reads as a coherent, well-evidenced argument with no unsupported claims,
- follows the required report structure exactly,
- fits the required word limit under a stated counting convention,
- is internally consistent in tense, voice, spelling convention, and formatting,
- is delivered as a formatted submission document carrying the final text alone,
- is ready for submission, subject to the author's own source verification and compliance with their institution's AI-use policy.
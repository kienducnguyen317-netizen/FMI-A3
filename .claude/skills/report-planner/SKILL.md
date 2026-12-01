---
name: "report-planner"
description: "Turn whatever reference material the author has — a previous student's sample report, the author's own past assignments and marker feedback, or nothing but the current rubric — into an appraised benchmark and a section-by-section report plan for a new report. Runs two internal layers: an EMULATE layer when a peer sample is present (appraise its structure and depth for strengths to emulate), and a SELF-REVIEW layer when the author supplies their own past work (appraise it diagnostically for recurring weaknesses to fix). Either, both, or neither may run; it works with whatever exists and still produces the plan. Use whenever an author is planning a report and provides a sample, exemplar, past report, their own previous assignment(s), or asks to 'plan my next report using my last one'. Produces planning artefacts that first-draft can consume, but stands alone. It does NOT copy or reskin any reference. Do NOT use for drafting (first-draft), citation checks (cite-audit), revising (refine), or slides."
---

# Report Planner

## Purpose

Produce a **section-by-section report plan** for a new report, built from whatever reference material the author can supply. The plan is the deliverable; it can feed the `first-draft` skill or stand alone as a planning document.

The skill runs two internal layers, selected by what the author provides:

- **EMULATE layer** — a previous student's sample report is available. Appraise it as a **structural and analytical benchmark**: what to emulate, what to improve on, what no longer applies.
- **SELF-REVIEW layer** — the author's own past assignment(s), with or without marker feedback, are available. Appraise them **diagnostically**: the author's recurring weaknesses to fix, and proven strengths to keep.

Either layer may run, both may run together, or neither — in which case the benchmark is drawn from the current rubric's top-band descriptors and genre conventions alone. The skill works with whatever exists and states plainly how strong its benchmark is as a result.

Whichever layer(s) run, the reference influences **how the new report is built** — its architecture, analytical depth, argument flow, evidence density, and presentation — not **what the new report says**. Content and conclusions come from independent research against the current assignment, never from any reference.

The governing hierarchy for the whole workflow:

> **The current assignment instructions determine what must be done.**
> **The reference material is a benchmark for how well and how deeply it can be done — a benchmark to be judged, not trusted.**
> **Independent research determines what the new report actually says.**

The assignment brief and rubric are the **binding authority** the final report must satisfy. The plan this skill produces exists to serve them, not to override them. Where the plan and the brief ever diverge — because a reference pulled the plan one way — the brief governs, and the plan must be corrected to match it. Following the current assignment instructions is not one input among several; it is the standard the whole exercise is measured against.

---

# The Reference Is Evidence, Not Authority

The single most important discipline in this skill: **no reference report — whether a peer's sample or the author's own past work — is automatically a high-scoring exemplar, and none must be treated as one.**

A reference may be strong, mediocre, or weak. It may have earned a high mark or a low one. It may predate the current rubric. Copying its choices uncritically imports its mistakes, its outdated requirements, and its weaknesses directly into the new report.

Every deconstruction therefore carries three verdicts, not one:

1. **Strengths** — what the reference does well that is worth keeping or emulating.
2. **Gaps and weaknesses** — what it does poorly, thinly, or not at all, and must therefore *not* be repeated.
3. **Applicability** — whether the choice still fits the current assignment and rubric, or is an artefact of a previous semester or a different task.

A section can be structurally elegant and analytically shallow at the same time. Keep the structure; do not keep the shallowness. The blueprint must record both.

## The two layers appraise for different reasons

The three-verdict discipline is shared, but the two layers point it in opposite directions:

- **EMULATE (peer sample):** appraisal is **aspirational**. You are mining someone else's work for structural strengths and depth to reach for, while filtering out their weaknesses. The default question is *"what here is worth emulating?"*
- **SELF-REVIEW (own past work):** appraisal is **diagnostic**. You already produced this work, so the value is not in copying it but in catching your own habits before you repeat them. The default question is *"what did I keep getting wrong, and what did I reliably get right?"*

When both layers run, the sample sets the structural target and the self-review sets the personal-weakness watchlist; both flow into one plan.

## Marker feedback is the highest-value input — with a timing caveat

If **marker feedback, a marked-up copy, a rubric grid, or a grade** exists for any reference, it is the most valuable single input after the current assignment itself. Ask for it explicitly at the start.

Feedback turns appraisal from inference into evidence:

- Treat praised elements as **validated strengths**.
- Treat criticised elements as **confirmed weaknesses** to fix, not features to repeat.
- Where a grade is known, calibrate: a credit-level reference shows what credit-level work looks like — a benchmark to *exceed*, not to match.
- Where feedback contradicts your own appraisal, note the discrepancy; the marker's view governs, but the discrepancy is informative.

**The timing reality for the self-review layer.** Marker feedback on an assignment typically arrives well after submission — often while the author is already working on the next one. This means feedback on the *current* assignment does not exist yet and never will in time. The self-review layer is built around this: it draws on the author's **earlier** marked assignments, whose feedback has arrived, and treats the criticisms that **recur across several pieces** as the reliable signal — far more trustworthy than any single one-off comment.

The layer works with whatever the author actually has:

- **Several past assignments with feedback** → strongest case. Prioritise recurring criticisms; a weakness flagged across multiple pieces is a confirmed pattern.
- **One past assignment with feedback** → usable, but state that a single marker's comments may be topic-specific rather than a settled habit.
- **Past assignment(s) without feedback yet** (e.g. recent work still awaiting marking) → still usable. Appraise on your own diagnostic read and label every weakness `[inferred]` rather than `[confirmed: feedback]`.

If no feedback of any kind is available, say so plainly and proceed on appraisal alone, flagging that the strengths/weaknesses verdicts are inferred rather than confirmed.

---

# A Modular, Standalone Skill

This skill does one thing: it turns reference material into an appraised benchmark and a report plan. It stops there. It does not draft, research, cite-check, or format — those are separate jobs done by separate skills or by the author directly.

It composes with the other report skills but does not depend on them and does not require them to run:

```
[report-planner]  →  produces: requirements, blueprint, adaptation notes,
                     report plan, research map
```

The plan it produces is a general-purpose artefact. It can optionally be handed to `first-draft`, which drafts section-by-section against a plan and rubric; but it is equally usable as a standalone planning document, or as input to any other drafting approach the author prefers. Nothing here assumes a particular next step, and this skill claims no precedence over any other.

**Optional handoff to `first-draft`.** If the author does continue with `first-draft`, note that it is rubric-driven and treats the current rubric and brief as its authority. The plan this skill produces is an *additional* structural input, not a replacement for the rubric: `report_plan.md` and `adaptation_notes.md` set structure, depth targets, and evidence density, while the current rubric and brief remain the final authority wherever the two conflict.

---

# Inputs Required Before Starting

Confirm you have (or can reasonably infer) the current-assignment group, then take whatever reference material exists.

## Current assignment (authority — mandatory where available)

1. **The current assignment brief and instructions** — task, required structure, learning outcomes.
2. **The current rubric / marking criteria** — PA / CR / DI / HD bands or equivalent.
3. **The assigned country, sector, or topic** for the new report.
4. **Word limit, referencing style, formatting requirements.** Default **RMIT Harvard** unless specified.
5. **Lecturer guidance, workshop material, guest-speaker material, required readings** — anything that sets current expectations.

## Reference material (benchmark — appraised, not trusted; provide whatever exists)

The skill runs whichever layer the available material supports. None of the following is individually mandatory, but at least the current assignment must be present for any layer to have something to appraise against.

**For the EMULATE layer:**

6. **A peer sample / exemplar report.**
7. **Marker feedback, grade, or marked-up copy for the sample**, if it exists — request explicitly.
8. **What semester or year the sample is from**, if known — informs the adaptation gap-check.

**For the SELF-REVIEW layer:**

9. **The author's own past assignment(s)** — one or several. More is better; recurring patterns across several pieces are the strongest signal.
10. **Marker feedback / grades for those past assignments**, if returned yet — request explicitly, and note that current-assignment feedback will not exist in time (see the timing caveat above).
11. **Which unit/task each past assignment was for**, if known — so genuinely transferable habits are separated from task-specific ones.

If the current brief or rubric is missing, **ask once** before proceeding — without them there is no authority to appraise any reference against, and the exercise collapses into reskinning or aimless self-critique. If they remain unavailable, state that you are proceeding on an inferred rubric, set out the inference, and flag that every downstream artefact must be rechecked once the real criteria arrive.

If **no reference material of either kind** is available, say so, and run the skill in benchmark-from-rubric mode: Stage 2 derives the benchmark from the current rubric's top-band descriptors and standard genre conventions instead of from a reference. The remaining stages are unchanged.

For lesser gaps (unknown grade, unknown semester, feedback not yet returned), make a labelled assumption and continue.

---

# Workflow

Run these stages in order. Do not collapse them into a single pass — the separation prevents reskinning and keeps the appraisal honest.

For the full detail of each stage — what to extract, how to appraise in each layer, the output templates — read **`references/stages.md`** in this skill's directory. The summary below is the spine.

| Stage | Input | Output |
|---|---|---|
| **1. Establish authority** | Current brief, rubric, lecturer/guest material | In context |
| **2. Deconstruct + appraise reference** | Sample and/or own past work, feedback | In context |
| **3. Adaptation gap-check** | Requirements + blueprint | In context |
| **4. Build report plan** | Blueprint + adaptation notes + assigned topic | `report_plan.md` |
| **5. Research map** | Report plan | `research_map.md` |

**Stages 1–3 run as in-context working reasoning** — extract, appraise, and gap-check in the conversation without writing files. The separation still happens; it just doesn't produce intermediate artefacts. Stages 4 and 5 produce the two files the author actually uses.

Stages 1–5 are the whole of this skill. Research execution, evidence mapping, drafting, and audits are out of scope — leave them to whatever drafting approach the author uses next.

## Stage 1 — Establish authority

Extract every current requirement in context: required sections, learning outcomes, rubric criteria, required theories/frameworks, required evidence and source types, word limit, appendix rules, referencing style, formatting, and any lecturer-specific expectation. This becomes the **highest-authority input** for everything downstream.

Do this **before** opening any reference material, so references are read through the lens of current requirements rather than the requirements being anchored to a reference.

## Stage 2 — Deconstruct and appraise the reference

This stage runs one or both layers depending on inputs. Whichever runs, capture analytical *function*, not content, and never reproduce any reference's country/sector-specific claims or conclusions.

**EMULATE layer (peer sample present):** reverse-engineer the sample into a reusable blueprint — sections and subsections, purpose and argument-role of each, approximate word allocation, evidence density and types, theoretical frameworks, tables/figures, appendix strategy, referencing patterns, writing style. For every section, record the three verdicts, appraising aspirationally (strengths to emulate, weaknesses to avoid, applicability to the current rubric).

**SELF-REVIEW layer (own past work present):** appraise the author's past assignment(s) diagnostically. Extract, across the pieces: recurring criticisms and lost-mark patterns, structural or analytical habits that repeat, evidence and referencing tendencies, and proven strengths worth keeping. Where several assignments are available, prioritise weaknesses that **recur** — those are confirmed habits. Where feedback exists, tag verdicts as confirmed; where it does not yet exist, tag them inferred.

**Both layers:** produce one combined benchmark in context — the sample sets the structural/depth target, the self-review sets the personal-weakness watchlist. **Neither layer:** derive the benchmark from the rubric's top-band descriptors and genre conventions, and mark the whole blueprint as rubric-derived.

Fold in marker feedback wherever it exists, marking each verdict as confirmed-by-feedback, confirmed-by-grade, or inferred.

## Stage 3 — Adaptation gap-check

Compare `assignment_requirements.md` against `benchmark_blueprint.md` and record, in `adaptation_notes.md`: what still applies unchanged, what the current semester has changed (new/removed criteria, different weighting or word limit, different required theories or readings, different lecturer/guest expectations), and what is country/sector/task-specific to a reference and cannot transfer. For the self-review layer, this is also where you separate genuinely transferable habits from ones tied to a different task type. This is where outdated or non-transferable elements are caught before they contaminate the plan.

## Stage 3b — Basic-question answer sheet (secure the Credit)

The Credit is secured here, in planning, not later. List every basic question the brief and rubric ask, in the brief's order and wording: each task verb ("identify", "describe", "explain", "calculate", "compare", "recommend") with its counts, types and constraints. For each, write a one- or two-sentence direct answer and the section and paragraph where it will sit (ideally that section's opening or closing sentence). Reserve words in the section budgets for these answers before allocating any to depth. If an answer cannot yet be given, mark `[ANSWER NEEDED: question]` and resolve it before the plan is finished. The plan is not complete until every basic question has its answer, so that the plan alone describes a report that passes at Credit. Later stages (exemplar review, first-draft, cite-audit, refine) then work mainly to evaluate, analyse and interpret, deepening the report toward High Distinction.

## Stage 4 — Build the report plan

Convert the appraised blueprint plus the adaptation notes into a section-by-section specification for the **new** topic, in `report_plan.md`. For each section specify title, purpose, target word count, main argument, the research questions it must answer, required evidence types, statistics and theories, potential tables/figures, the rubric criteria it addresses, the basic questions it answers (with their locked answers from Stage 3b), its HD-depth targets (the evaluation, analysis and interpretation later stages will add), and its connection to the sections either side.

Each section carries forward the Stage 2 verdicts. From the emulate layer: **emulate the sample's strengths here, and where the sample was weak, specify how the new report will do better.** From the self-review layer: **each section names the author's relevant recurring weakness and the specific guard against repeating it.** The plan recreates strong analytical function and depth, and exceeds it wherever a reference — peer or own — was weak.

## Stage 5 — Research map

For every section of the plan, set out what needs to be researched for the assigned country/sector/topic. Do not name, search for or recommend specific sources; finding sources is done afterwards by the author in Research mode. Output `research_map.md`.

For each section, list:

- **Topics to investigate:** the themes, concepts and issues the section depends on.
- **Research questions:** numbered (S2.Q1, S2.Q2, ...), phrased neutrally so they do not presuppose the answer. Include at least one question per section that looks for evidence against the expected position.
- **Evidence type needed** for each question: statistic or data series, theory or framework, case or example, policy or legislation, comparison or benchmark.
- **Why it is needed:** the rubric criterion or Stage 3b basic question it supports.
- **Priority:** must-have, should-have or nice-to-have, so limited time goes first to the questions that secure marks.
- **Scope notes:** time window, geography, unit or definition that matters (for example "last five years", "Vietnam only", "real not nominal").

Close the map with a short list of **cross-cutting questions** that serve several sections (for example, key definitions, or the macro context used in the introduction).

Then append the **Source guidance for Research mode** block below to `research_map.md` unchanged, adding only jurisdiction-specific examples for the assigned country/sector where they are obvious (for example the national statistics office or central bank). The block is for the author to paste into Research mode alongside the map; do not use it to search for, select or verify sources here.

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

The map and its source guidance close the planning phase and the skill. Do not search, select or verify sources here; executing the research and building an evidence matrix are the next steps in the report process.

---

# What Not to Do

Never operate as: *"here is a past report, change the country and make me a similar one."* That reskinning workflow copies the original reasoning, retains outdated requirements, carries irrelevant evidence, forces the new findings to resemble the reference, and inherits every weakness it had. It is the exact failure this skill exists to prevent — and it applies equally to a peer sample and to the author's own past work.

Keep the four functions strictly separated:

```
STRUCTURE & DEPTH BENCHMARK → from the reference (appraised, strengths only) or the rubric
REQUIREMENTS                → from the current assignment
EVIDENCE                    → from independent research
CONCLUSIONS                 → from new analysis
```

Do not:

- Treat any reference as authoritative or high-scoring without evidence.
- Copy a reference choice that the appraisal or marker feedback flagged as weak.
- Carry any reference's country/sector claims, statistics, or conclusions into the plan.
- Assume current-assignment marker feedback exists — it will not be back in time; use earlier marked work instead.
- Skip Stage 3 — an unchecked reference smuggles a previous semester's rubric, or a different task's habits, into this one.
- Begin drafting prose. Drafting is out of scope; this skill delivers the plan and stops. (The short direct answers in the Stage 3b answer sheet are part of the plan, not drafting.)
- Finish the plan with any basic question unanswered.

---

# Output and Handoff

Stages 1–3 produce in-context working reasoning — visible in the conversation, not written to disk. The two deliverable files are:

```
report_plan.md   (includes the basic-question answer sheet from Stage 3b)
research_map.md  (research questions plus the source guidance block)
```

Present both files to the user, `report_plan.md` first. Tell the user that `research_map.md`, including its source guidance, is meant to be taken into Research mode to find the sources. The Stage 1–3 reasoning is already in the conversation and inspectable there; it does not need to be bundled into separate files.

Close by summarising what the plan delivers, stating which layer(s) ran and how strong the benchmark is as a result, and flagging any Stage-1 gap (missing rubric, unknown grade, absent or not-yet-returned feedback, no reference material at all) the author should keep in view. Restate plainly that the finished report must satisfy the current assignment brief and rubric above all else: this plan is the structural and analytical benchmark, but the brief is the binding authority, and wherever the two conflict the brief wins. If the author intends to continue with `first-draft` or another drafting approach, carry that same standard forward — but do not assume any particular next step.

---

# Scope and Academic Integrity

This skill produces a **planning aid** built from reference material. Obligations differ slightly by layer.

1. **The reference is a benchmark, not source material.** No sentence, claim, statistic, or conclusion from a *peer* sample may appear in the new report; carrying it forward is plagiarism regardless of paraphrasing. For the author's *own* past work, reuse of their own writing is a different matter, but self-plagiarism policies exist at some institutions and the new report must still meet the current task on its own terms — recycling old content to pad a new submission is neither the goal nor sound. This skill extracts structure and analytical function only.

2. **The plan commits to no unverified evidence.** Every research requirement the plan sets out must be met by independent, verifiable sources during drafting. The plan names what must be found; it never assumes what will be found.

Institutions differ on permitted use of past students' work, reuse of one's own prior submissions, and AI-use disclosure. Check the relevant unit policy and comply. The judgment, the research, and the verification remain the author's.

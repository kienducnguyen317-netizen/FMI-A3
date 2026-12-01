---
name: "course-notebook"
description: "Build one study notebook covering a whole course plus an assignment expectations brief (two Word files) from lecture slides, then add each weekly lecture transcript to both. Fact-checks slides, notes and auto-generated transcripts instead of copying them. Maps every week and outside research to each assignment. Use when the user uploads course slides for notes or a study guide, or a new week's transcript."
---

# Course Notebook

This skill produces and keeps up to date two .docx files for one course:

1. **Notebook** (`<CODE>_Notebook.docx`): a single document covering the whole course, with one chapter per week. It is written week by week as separate chapter files, which are then synced and merged into the one notebook (see "Weekly chapter files" below). Every slide exercise, blank, example and discussion prompt is worked through, so the student can study and write from the notebook alone.
2. **Assignment expectations** (`<CODE>_Assignment_Expectations.docx`): everything the assignment briefs and lecture transcripts reveal about the assessments, with each point traced to its source and graded for how certain it is. It is written up as soon as either a brief or a transcript is available (either one is enough); until then it holds placeholders only (see "Write-up gate" in step 5).

Both files are working inputs for drafting the course assignments (e.g. through report-planner → first-draft). Write them so a later drafting step can lift content, concepts and citations straight out of them.

## What the assignments are expected to show

Three principles run through both documents:

1. **The notebook is the baseline expectation.** At minimum, an assignment must apply the course's knowledge **fluently** to its task. Correct use is not enough. Fluent application means:
   - the concepts are woven into the analysis of the specific case, not defined in one paragraph and then left behind;
   - the course's terms are used precisely and naturally, as an economist or strategist would use them;
   - frameworks are connected to each other across weeks (e.g. a business model linked to network effects and pricing), not listed one by one;
   - every concept used does analytical work: it explains, predicts or justifies something about the case.

   So the notebook is not only revision material. For each assessment it shows which concepts, frameworks and methods the marker will expect to see, and what fluent use of them looks like.
2. **An assignment draws on the whole course, not only the weeks before its due date.** An assignment due in week 4 is not limited to weeks 1 to 4. Since all 12 weeks of slides are available from the start, check every week for content that strengthens each assignment. Concepts taught after the due date count as "read ahead" material: the student studies them early and uses them.
3. **Strong work goes beyond the course, and connects it back.** Assignments are expected to show independent research: theories, evidence and sources from outside the coursework. Listing or summarising an outside source does not meet this expectation. Every outside source must:
   - **connect to the course knowledge and do analytical work**: extend or test a course concept, support or challenge an argument about the case, or inform an evaluation or recommendation;
   - **be evaluated, not only reported**: how strong its evidence is (method, sample, data, date), where its findings apply and where they do not (context, industry, country, period), and how it agrees or conflicts with the course material and other sources.

   Both documents point the student towards that research. They name directions, debates and source types, name specific sources only after verifying them (see "Going further" below), and for each source show how to connect and evaluate it rather than only what it says.

### Opening section of every document

Both .docx files open with the same section, as the first section after the title and table of contents, so the standard is the first thing the student reads in either file. Use this template, filling in the course details. Keep the wording close, but replace the bracketed examples with ones from this course:

```markdown
# What the assignments expect

Every assignment in this course is judged against three expectations.

**1. Apply the course knowledge fluently.** Applying the course concepts is the minimum, and correct use alone is not enough. Fluent application means the concepts are woven into the analysis of the case rather than defined and left behind, the course terms are used precisely and naturally, frameworks are connected across weeks [e.g. linking the business model to network effects and pricing], and every concept does analytical work by explaining, predicting or justifying something about the case.

**2. Draw on the whole course, not only the weeks before the due date.** [Assignment 1, due in week 4,] is not limited to [weeks 1 to 4]. Later weeks marked "Read ahead" in the notebook's assessment-to-week matrix contain material that strengthens it, and should be studied early.

**3. Go beyond the course, and connect it back.** Strong work brings in independent research: original theories, critiques, empirical evidence, industry data and current cases from outside the course materials. Summarising what an outside source says is not enough. Each source must earn its place in the report in two ways. First, it must connect to the course knowledge and do analytical work: extend or test a course concept, support or challenge an argument about the case, or inform an evaluation or recommendation. Second, the source itself must be evaluated: how strong its evidence is, where its findings apply and where they do not, and how it agrees or conflicts with the course material and other sources. The notebook's "Going further" sections and further reading list give verified starting points.
```

This section is fixed: update mode keeps it, and changes it only to refresh the course-specific examples (e.g. when a due week becomes known). Until either a brief or a transcript names an assessment and its due week, keep point 2 general (e.g. "Each assignment can draw on the whole course, not only the weeks taught before its due date") and do not name or describe any assessment.

## How the materials arrive

- **Slides for all weeks are available at the start.** The first run builds the full 12-week notebook from slides alone.
- **Lecture transcripts arrive one week at a time**, after each lecture. Each later run adds that week's transcript to the existing notebook and expectations file and returns updated versions of both.
- A course outline or module list may also be supplied. If so, use it for the official week titles and order. Do not treat its quizzes, activities or dated items as the course's assessments.
- **Assignment briefs and rubrics arrive when they are released**, often after the notebook is built. When one arrives, write up that assessment's section of the expectations file and update the matrix.

Work out which mode applies from what was uploaded:
- **Build mode**: slide decks for many weeks, with no existing notebook. Transcripts already available are included too.
- **Update mode**: one or more new transcripts (sometimes revised slides), plus the previous `<CODE>_Notebook.docx` and `<CODE>_Assignment_Expectations.docx`. If the user sends only a transcript and the previous files are not in this session's working directory, ask them to attach both earlier .docx files. Each session starts empty, so the update has to start from the latest versions.

Courses differ. A quantitative course (econometrics, finance) is mostly formulas, worked calculations and software output. A conceptual course (strategy, digital business) is mostly frameworks, cases and "apply this to your idea" prompts. Others are case-based or essay-driven. Read the material first and shape each chapter to what it contains. Do not force one course's shape onto another.

## Verify, do not transcribe

Slides, course notes and lecture transcripts are sources to check, not text to copy. Slides are often reused across years and carry outdated figures, copy-paste errors and wrong worked answers. Transcripts are usually auto-generated captions, so they contain mishearings, and lecturers speaking without notes sometimes misstate a fact, a number or a causal link. Before anything from these sources goes into either document:

- **Check every factual claim, number and causal statement** against the other course materials (slides against notes, lecture against slides), against the course's own logic, and, for anything about the current world (rates, rankings, rules, institutions, company facts), against a web search. Re-run every calculation, including the lecturer's.
- **Keep the original and show the fix.** Never silently replace what the source says. Record the original wording, the verdict and the correct version with its source, so the student can see what the lecturer or slide said and why it changed.
- **Use one verdict per point:**
  - **[Corrected]**: the source is wrong (a calculation error, an outdated rule or figure, a reversed causal link, a claim the evidence does not support).
  - **[Clarified]**: the source is right in context but would mislead in an assignment (loose or non-standard terminology, a statement true of one measure but not another, a missing qualification).
  - **[Unclear]**: a caption or slide artefact that cannot be resolved; keep it marked and do not let the student cite it as a figure.
  - Points that check out need no label; add verified details where they help (e.g. a date or amount for a company example).
- **Where to record it.** For each week, put the transcript checks in a short table at the end of *Lecture insights* (point as transcribed | verdict | what is correct, and the source) and fix the wording in the chapter text, self-check answers and *Common mistakes* that repeated the point. Fix slide and notes errors at the point where the content appears, mark them [Corrected] or [Clarified] there, and list every correction (slides, notes and lectures) in the **Corrections to course materials** table in the back matter. Add any outside source used for a check to the further reading list in Harvard format.
- **Obvious caption errors** (names, places, technical terms misheard) are fixed from context and listed once in the week's source note; they need no verdict unless the meaning is in doubt.
- **Flag the stakes.** When a corrected point bears on an assessment (for example a risk claim in a report that compares institutions), say so in one sentence in the chapter and in the reply.

The lecturer's emphasis still counts even when a detail is corrected: keep "Stressed in lecture" marks on the concept, and correct only the detail that was wrong.

## The source of truth: markdown masters, built with pandoc

Keep each document as a markdown master (`notebook.md`, `expectations.md`) and build the .docx from it with pandoc. In update mode, rebuild the masters from the previous .docx files with pandoc and edit those. Pandoc converts Word equations to LaTeX and back again, so a weekly round trip keeps equations, tables and headings intact.

```bash
# update mode: recover the masters from last week's files
# (-s keeps the title; sed drops the old table-of-contents heading so --toc does not duplicate it)
pandoc -s <CODE>_Notebook.docx -t markdown --wrap=none | sed '/^# Table of Contents/d' > notebook.md
pandoc -s <CODE>_Assignment_Expectations.docx -t markdown --wrap=none | sed '/^# Table of Contents/d' > expectations.md
# build (both modes)
python3 scripts/make_ref.py ref.docx          # once per session
pandoc notebook.md -o <CODE>_Notebook.docx --reference-doc=ref.docx --toc --toc-depth=2
pandoc expectations.md -o <CODE>_Assignment_Expectations.docx --reference-doc=ref.docx --toc --toc-depth=2
```

**Weekly chapter files.** Split the notebook master into parts: `front.md` (title, opening section, how to use, course map, matrix), one file per week (`w01.md`, `w02.md`, …, each starting `# Week N: <Topic>`), and `back.md` (back matter). Write and edit the parts, then merge them in order into `notebook.md` and build from that:

```bash
cat front.md w*.md back.md > notebook.md        # two-digit week numbers keep the files in order
pandoc wNN.md -o <CODE>_WeekNN.docx --reference-doc=ref.docx --toc --toc-depth=2 -M title="<Course> study notebook: Week NN (draft)"
```

Build a draft .docx for each week as it is finished and send drafts in batches, so the student can review and redirect early. The merged `<CODE>_Notebook.docx` is the authoritative file; say so when sending it, because weekly drafts sent earlier may predate later fixes.

Write math as LaTeX (`$...$` inline, `$$...$$` display) so pandoc produces native Word equations. Put source tags and labels in visible text, never in HTML comments: pandoc drops comments, and the tags must survive every round trip. `make_ref.py` is at the end of this file.

## Build mode

### 1. Inventory and week map

Copy the uploads into the working directory and run the extractor (at the end of this file; save it in a scripts folder outside the input folder):

```bash
python3 -I scripts/extract_course.py ./extracted <all input files>
```

It writes `content.md` per file (slide text, tables, speaker notes, and a `[CONTAINS: ...]` tag for pictures or equations), slide PNGs, contact sheets (`sheet-XX.png`, 6 labelled slides each), and `inventory.md`, which lists the slides that need a visual check.

Map week → topic → files. Watch for:
- **Several versions of one week's slides** (e.g. "Digital Lecture Module 2" and "Reformatted Module 2"). Merge them: take the union of unique slides, keep the fuller version of shared ones, and note which version each item came from.
- **Missing weeks.** Record them in the course map. Do not fill them from general knowledge as if they came from the course. A short outline labelled [Not from course materials] built from the outline's topic title is acceptable.
- **Independent learning or revision weeks**, which may carry readings or exercises instead of a lecture.
- **Assessment due weeks**, only from an assignment brief, a lecture transcript or the user. These set the Core and Read-ahead split for each assessment. If a due week is unknown, record "due: not stated" and leave that column's cells as "Pending brief". Do not infer which items are assessments, or when they are due, from slides, module lists, quizzes or dates in the outline.

Set up a task list with one item per week so a returning user can see progress.

### 2. Look at the slides, not just the text

Text extraction misses equations (OLE objects and images), diagrams, tables shown as pictures, and handwriting. Read the contact sheets for every slide `inventory.md` flags. For quantitative courses, read every sheet. Open a single `s-XX.png`, or re-render it with `pdftoppm -r 120 -f N -l N`, when a sheet is too small to read.

Classify each slide: concept, worked example, solved exercise, unsolved or partly solved exercise, blank or fill-in, discussion prompt or poll, or assessment link (any mention of a task, report, presentation, marks or due dates).

Match every solution slide to its question by checking that the numbers and labels agree. Slides are often reused across years, so a "Solution" slide can belong to a question that is no longer in the deck (e.g. the solution uses x̄ = 1.99 and n = 100 while the exercise before it has n = 25 and a mean of 50). In that case treat the exercise as unsolved, and rebuild the missing question from the solution's working if you can.

### 3. Do the work before writing

Complete every exercise, blank and prompt before writing any chapter:

- **Calculations**: show the formula, the substitution and the result, then **check the numbers by running them** (Python with scipy or statsmodels, or R if the course uses R). Check lecturer solutions too. If a slide answer is wrong or rounded differently (e.g. 1.64 against 1.645), say so and give the correct value.
- **Slide and notes content**: apply "Verify, do not transcribe" to every slide and notes claim, not only to exercises: outdated figures and rules, internal contradictions between slide and notes, wrong directions in diagrams or causal chains, and mislabelled terms. Fix them where they appear and log them in the corrections table.
- **Software tasks**: write the code in the course's tool and style. Run it whenever the data is available; otherwise mark the output as illustrative.
- **Blanks and incomplete tables**: fill them in and mark what you filled.
- **Conceptual or discussion questions**: write a model answer that applies the week's framework fluently to a concrete example, using its terms precisely.
- **"Apply this to your own project" prompts** (e.g. "What is your product?"): do not invent the student's project. Give a worked illustration (the lecturer's example, or a clearly hypothetical one) and a "Your turn" template for the student to complete, and name the assessment it feeds.
- **Polls or activities**: say what the activity was for and what a good response looks like.

Label every answer: **[Lecturer solution]** (from slides or lecture, checked), **[Worked solution]** (produced here), **[Corrected]** (lecturer's answer had an error; show the original), **[Clarified]** (right in context but needs a qualification or the standard term).

### 4. Write the notebook master

Voice: plain academic English, full sentences, precise terms, no filler, no em-dashes. Use bullets only for lists the reader will scan. The notebook's own explanations should model the fluency expected in the assignments: use concepts in context and link them across weeks, rather than only listing definitions.

Structure:

1. **Title**: course code and name, "Study notebook", and the date of the latest update.
2. **What the assignments expect**: the fixed opening section (template above).
3. **How to use this notebook**: a short paragraph plus the label key: [Lecturer solution], [Worked solution], [Corrected], [Clarified], [Unclear], [From lecture], [Not from course materials].
4. **Course map and status**: a table with Week | Topic | Key ideas | Slides | Transcript. The Transcript column reads "Pending" or "Integrated <date>". Update mode depends on this column, so keep it accurate.
5. **Assessment-to-week matrix**: one row per week, one column per assessment (with its due week in the header, or "due: not stated"). Each cell reads **Core** (taught by the due date and directly needed), **Read ahead** (taught after the due date but useful for it), **Supporting** (useful background) or blank. This shows at a glance that, for example, Assignment 1 due in week 4 also draws on weeks 6 and 9. Until either a brief or a transcript is available, use the assessments the user has named (or one placeholder column) and fill every cell with "Pending brief".
6. **One chapter per week** (`# Week N: <Topic>`), with these subsections where the week needs them:
   - *Overview and learning objectives.*
   - *Key concepts*: definitions, frameworks and formulas, with each symbol explained and when to use it.
   - *Worked examples*, written out in full.
   - *Exercises and solutions*: question first, then full working, each with its label.
   - *Lecture insights*: before the transcript arrives, this holds only "Pending: transcript for Week N not yet added." Update mode fills it in.
   - *Using this week in the assignments*: for **every** assessment this week helps, whether due before or after it, say how to apply it. Name the concept and the part of the task it serves. Then show two short contrasts, each version two or three sentences:
     - **Mechanical vs fluent** (course knowledge): a *mechanical* version (defines the term, then lists features of the case) next to a *fluent* version (applies the term to the case to reach an insight, connects it to other course concepts, and uses the vocabulary naturally).
     - **Summarised vs evaluated** (outside source): using one source from this week's *Going further*, a *summarised* version (reports what the source found and stops) next to an *evaluated* version (ties the finding to this week's concept and the case, uses it to support or challenge an argument, and judges its strength and limits, e.g. its sample, context or date, against the course material). Skip this contrast only when the week has no verified outside source yet, and say so.

     Where the assessment is due before this week, mark the content "Read ahead for Assignment N" so the student knows to study it early. Include any "Your turn" templates. Until either a brief or a transcript is available, write one general sentence on how the week could serve the assignments, without describing tasks, weights or due weeks, and keep both contrasts generic.
   - *Going further (beyond the course)*: 2 to 4 directions for independent research that extend this week's content. These can be the original theory behind a slide framework (e.g. the authors who coined a concept the slides mention), a current debate or critique, recent empirical evidence, or real-world data and cases. Name a specific source only after verifying it with a web search (it exists, the author, year and title are right, and it says what you claim). Give it in Harvard format and prefer peer-reviewed work. When a direction has no verified source yet, give search terms and suitable databases instead. Never invent a reference. For each direction or source, give a short **How to use it** note covering:
     - *Connection*: the course concept from this or another week it extends, tests or challenges;
     - *Analytical move*: what it lets the student argue about a case (support a claim, explain a result, question a framework's assumption, back a recommendation);
     - *Evaluation points*: the strength and limits a student should weigh, such as method, sample, context, date or funding, and where it agrees or conflicts with the course material or other sources.

     For a direction without a verified source, give the connection and analytical move, and list the evaluation questions to ask of whatever source the student finds.
   - *Common mistakes.* Include "summarising an outside source without connecting or evaluating it" wherever the week has Going further material.
   - *Self-check*: 3 to 5 questions with answers. Do not add a per-week "Citing this week" section; outside sources are recorded in the further reading list.
   - Source tags throughout, e.g. (W2, slide 21) or (W3 lecture, 23:40).
7. **Back matter**: glossary; formula sheet or framework summary; **corrections to course materials** (every [Corrected] and [Clarified] point from slides, notes and lectures: location, original, correct version, note); gaps; a consolidated **further reading list** of every verified outside source, in Harvard format, each with a one-line note of the course concepts it connects to and its main limitation; **update log** (date, what was added, which sections changed).

Because "Going further" needs web research, do it after the chapters are drafted, one week at a time, so the searches are aimed at what the chapter actually covers. Read enough of each verified source (abstract, method, findings, stated limitations) to write honest evaluation points; do not evaluate a source from its title alone. The further reading list is the record of verified sources, so later updates can reuse those sources and their notes without searching again.

**Sync before merging.** Weeks written separately drift apart, so before merging, read across all the week files and make them cohesive:
- one notation and one convention throughout (symbols, rate conversions, sign conventions), with any course inconsistency flagged once and cross-referenced rather than silently mixed;
- cross-references between weeks point to the right chapter and use the same names and figures (e.g. a value computed in Week 4 and reused in Week 11 matches);
- the same label key, source-tag format, heading pattern and subsection order in every chapter;
- in-text citations formatted the same way everywhere (e.g. "et al." for three or more authors), and every one appears in the further reading list;
- a source used in more than one week carries consistent evaluation points, and its connections note lists every week it serves;
- the corrections table, gaps list and glossary in `back.md` match what the chapters say;
- any change of instruction from the user (e.g. about assessments) applied to every week file, not only the one being edited.

### 5. Write the expectations master

The governing rule: **never state as fact what the materials do not say.** Weights, due dates, word limits and formats appear only when a source states them. Everything else becomes a question for the lecturer.

**Write-up gate.** The only sources for this file are assignment briefs, rubrics, lecture transcripts and what the user states directly. Slides, module lists, practice quizzes and workshop files are not sources for assessment content. Write up an assessment as soon as either a brief or a transcript that covers it is available. Either one alone is enough; when both exist, use both. Until then:

- the file holds the fixed opening section, a status line saying that no brief or transcript is available yet, a summary table with "Not stated" in every column except what the user has stated, and one placeholder section per assessment the user has named (or a single placeholder if none are named);
- each placeholder section keeps the headings below, with "Pending brief" under each, and its evidence log holds only the user's own statements;
- do not write task components, lecturer values, knowledge tiers, suggested structures, open questions, conflicts or other cues for that assessment.

Once either a brief or a transcript arrives, replace the placeholders for the assessments it covers, following the structure below.

1. **What the assignments expect**: the fixed opening section (template above), the first section in the file.
2. **Status line**: which weeks' slides and transcripts this version is based on. Later transcripts often add the most detail about assessments, so the reader needs to know how complete the picture is.
3. **Summary table**: Assessment | What it is | Weight | Due | Length or format | Confidence. Write "Not stated" where the materials are silent.
4. **One section per assessment**, self-contained so a drafting step can use it on its own:
   - *Task components* (e.g. "Part 1: analyse an existing firm's digital business model; Part 2: develop your own start-up idea").
   - *Evidence log*: each cue with its source (week and slide, or week and timestamp), a close paraphrase or short quote, and a confidence level: **Explicit** (stated directly), **Implied** (strongly suggested) or **Inferred** (our reading of a pattern, with the reasoning given).
   - *What the lecturer values*: emphasis, tips, warnings, examples of good and weak work.
   - *Baseline expectation*: one paragraph stating that, at minimum, the work must apply the course knowledge below fluently to the task, meaning integrated into the analysis, precise in its terms, connected across weeks and doing analytical work. The notebook chapters show mechanical and fluent versions side by side.
   - *Knowledge to apply*, drawn from the **whole course** and in three tiers:
     - **Core course knowledge**: concepts taught by the due date that the task directly calls for, each with its notebook chapter.
     - **Read ahead**: concepts from weeks after the due date that would strengthen the work, with the week to study early and what they add. (E.g. an assignment due in week 4 that analyses a business model may gain from a later week on platform competition or pricing.)
     - **Beyond the course**: independent research the task invites, such as related theories, critiques, empirical studies, industry data and current cases. Give verified sources in Harvard format, or search terms where none is verified yet. For each, state: the part of the task it serves; the course concept it connects to; the analytical move it enables (support, challenge, explain, or justify a recommendation); and the evaluation points to raise about it (strength of evidence, limits of context or date, agreement or conflict with the course and other sources). Open the tier with one sentence stating that outside sources are judged on how well they are connected and evaluated, not on how many are cited.
   - *Suggested structure and checklist*, labelled as a suggestion built from the evidence. Show where in the structure each tier of knowledge belongs, so the plan clearly applies course concepts and brings in outside research. Where an outside source is placed, note the course concept it sits beside and where its evaluation goes (in the same paragraph, or in a discussion or limitations section). Include checklist items: "Every outside source is linked to a course concept and does analytical work" and "Every outside source is evaluated, not only summarised."
   - *Open questions* to confirm with the lecturer.
5. **Conflicts and changes**: where sources disagree or a later lecture changed something. Show both versions and say which is newer.
6. **Other cues**: exam hints, participation, software, academic integrity or AI-use rules.
7. **Update log.**

End with a note that the official assessment brief and rubric override this document. When the student starts drafting, those should go to report-planner together with this file.

## Update mode: adding a week's transcript

1. Recover both masters from the previous .docx files with pandoc, then split the recovered notebook at its `# Week` headings back into `front.md`, the week files and `back.md` (the first back-matter heading, e.g. `# Glossary`, starts `back.md`). Check the course map to see which weeks are already integrated. If the uploaded transcript is for an integrated week, ask before integrating it a second time.
2. Extract the transcript. Auto-captions contain mishearings: fix the obvious ones using slide context (e.g. "crab" for Grab, "camera" for Canva, "compliant mentors" for complementors). Where the meaning is unclear, keep the original and mark it [unclear]. Identify the week from the file name, the date, or what was covered. Note in the week's source note whether the transcript is complete, and give the time ranges covered if it has gaps.
3. Integrate it into **that week's chapter**:
   - Fill *Lecture insights*: what the lecturer stressed or repeated, spoken-only examples and cases, intuitions, and answers given to slide questions. Tag each item [From lecture] with a timestamp.
   - Upgrade exercise labels. If the lecturer solved an exercise in class, the answer becomes [Lecturer solution] where it agrees with ours. Where it disagrees, check it again by running the numbers and show both.
   - Mark key concepts the lecturer emphasised as "Stressed in lecture", so the student knows what matters most.
   - Add any lecturer warnings to *Common mistakes*.
   - **Fact-check the lecture** (see "Verify, do not transcribe"): check every factual claim, number, example and causal statement, add the check table to *Lecture insights*, fix any text that repeated a wrong point, and add the corrections to the back-matter corrections table. Do not present a misstatement as course content just because the lecturer said it.
4. Integrate it into **other chapters** where the lecture points backward or forward (e.g. "remember the value net from week 2"). Add short cross-references.
5. Update **the expectations master**. If it still holds placeholders, this transcript passes the write-up gate (step 5 of Build mode): write up each assessment it covers. Otherwise, add new cues to the evidence logs, raise a cue's confidence when it is confirmed, close open questions that are now answered, and log any changes to earlier information under Conflicts and changes. Update the status line. If the lecture reveals or changes a due date, recalculate that assessment's Core and Read-ahead tiers and the matrix. If the lecturer recommends readings or sources, verify them and add them to Beyond the course and to the relevant chapter's Going further section, each with its How to use it note (connection, analytical move, evaluation points). If the lecturer says anything about how outside sources should be used or evaluated, log it in the evidence log and reflect it in the Beyond the course tier.
6. Update the course map (Transcript → "Integrated <date>"), the title date and both update logs. Run the sync pass on the weeks touched, merge, and rebuild both .docx files (and the week's draft file if the student uses them).
7. In the reply, say in a few lines what this transcript changed, especially any assessment detail that is new or different, and list each point marked [Corrected], [Clarified] or [Unclear] with the correct version.

## Check before delivering

- **Structure**: both files open with "What the assignments expect" as their first section; every week in the course map has a chapter, and every flagged exercise slide has a labelled solution.
- **Maths**: re-run every calculation in one script and compare the results with the notebook.
- **Accuracy of sources**: every slide, notes and lecture claim used in the notebook has been checked; each error or misleading statement is fixed in place with its original shown and a [Corrected], [Clarified] or [Unclear] label, every integrated transcript has a check table in its *Lecture insights*, and the back-matter corrections table lists them all.
- **Rendering**: convert to PDF and look at a few pages. LibreOffice previews may leave equations blank, so confirm equations by checking the XML (`unzip -p file.docx word/document.xml | grep -c "m:oMath"`), not by the preview. The table of contents fills when the file is opened in Word (it prompts to update fields); that is expected.
- **Round trip**: run the recovery command on the new .docx and confirm the title, every chapter, the tables and the equations (as `$...$`) come back.
- **Expectations**: every claim has a source and a confidence level, and no weight, date or length lacks a source. If neither a brief nor a transcript has been supplied, the file contains placeholders only, and no assessment content comes from slides, module lists or quizzes.
- **Fluency examples**: every *Using this week in the assignments* section has a mechanical and fluent contrast, and the fluent version genuinely reaches an insight about the case rather than restating the definition in fancier words.
- **Source-use examples**: every week with a verified outside source has a summarised and evaluated contrast, and the evaluated version both connects the source to a course concept and judges its strength or limits, rather than paraphrasing the source at greater length.
- **Coverage**: for each assessment that has been written up, the matrix draws on weeks beyond its due date where relevant (it is not just a diagonal), and the assessment has a Beyond the course tier. Placeholder assessments are exempt.
- **Outside sources**: every named outside source was verified by web search during this or an earlier run, is in Harvard format, appears in the further reading list, and carries a How to use it note with a connection to a named course concept, an analytical move and evaluation points grounded in what the source actually contains. No source appears as a bare listing. If cite-audit is available, its checks apply here too.
- **Cohesion**: the sync pass has been run, the merged notebook is built from the current week files, and the week drafts sent last agree with it (or the reply says which earlier drafts are superseded).
- Send both .docx files. Name them by course code (e.g. `ECON1596_Notebook.docx`) and keep the same names each week, so the latest pair is easy to find.

## Reference doc script (make_ref.py)

```python
import subprocess, sys
from docx import Document
from docx.shared import Pt, RGBColor
out = sys.argv[1]
subprocess.run(["pandoc", "-o", out, "--print-default-data-file", "reference.docx"], check=True)
d = Document(out)
for name, size, color in [("Normal", 11, None), ("Body Text", 11, None), ("First Paragraph", 11, None), ("Compact", 11, None),
                          ("Title", 26, "1F3864"), ("Heading 1", 18, "1F3864"), ("Heading 2", 14, "2E75B6"), ("Heading 3", 12, "2E75B6")]:
    try:
        s = d.styles[name]
    except KeyError:
        continue
    s.font.name = "Calibri"; s.font.size = Pt(size)
    if color: s.font.color.rgb = RGBColor.from_string(color)
d.save(out)
```

## Extraction script

```python
"""Extract every course input into per-file markdown + slide PNGs + contact sheets.
Usage: python3 -I extract_course.py <out_dir> <file> [<file> ...]
"""
import sys, re, subprocess, shutil
from pathlib import Path

FLAG_WORDS = re.compile(r"\b(question|exercise|activity|discussion|solution|answer|example|quiz|task|practice|poll|menti|fill|blank|your turn|try|calculate|compute|find|assess|assignment)\b", re.I)

def run(cmd, timeout=300):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)

def render(path, outdir):
    outdir.mkdir(parents=True, exist_ok=True)
    pdf = path
    if path.suffix.lower() in (".pptx", ".ppt"):
        tmp = outdir / "_pdf"; tmp.mkdir(exist_ok=True)
        src = tmp / ("src" + path.suffix.lower()); shutil.copy(path, src)
        run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(src)], 600)
        pdf = tmp / "src.pdf"
    if pdf.exists():
        run(["pdftoppm", "-r", "60", "-png", str(pdf), str(outdir / "s")], 600)
        sheets(outdir)

def sheets(outdir, per=6, cols=2):
    from PIL import Image, ImageDraw
    pngs = sorted(outdir.glob("s-*.png"), key=lambda q: int(q.stem.split("-")[1]))
    for k in range(0, len(pngs), per):
        ims = [Image.open(q).convert("RGB") for q in pngs[k:k+per]]
        w = max(i.width for i in ims); h = max(i.height for i in ims)
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new("RGB", (cols*w + (cols+1)*8, rows*(h+22) + 8), "white")
        dr = ImageDraw.Draw(sheet)
        for j, im in enumerate(ims):
            x = 8 + (j % cols)*(w+8); y = 8 + (j // cols)*(h+22)
            dr.text((x, y), f"Slide {int(pngs[k+j].stem.split('-')[1])}", fill="red")
            sheet.paste(im, (x, y+14))
        sheet.save(outdir / f"sheet-{k//per+1:02d}.png")

def pptx_md(path):
    from pptx import Presentation
    prs = Presentation(str(path))
    out, flags = [], []
    for i, slide in enumerate(prs.slides, 1):
        texts, tables, cnt = [], [], {"pic": 0, "ole": 0}
        def walk(shapes):
            for sh in shapes:
                st = sh.shape_type
                if sh.has_text_frame and sh.text_frame.text.strip():
                    texts.append(sh.text_frame.text.strip())
                if getattr(sh, "has_table", False) and sh.has_table:
                    tables.append("\n".join(" | ".join(c.text.strip() for c in r.cells) for r in sh.table.rows))
                if st == 13: cnt["pic"] += 1
                if st in (7, 10): cnt["ole"] += 1
                if st == 6: walk(sh.shapes)
        walk(slide.shapes)
        has_math = b"m:oMath" in slide.part.blob
        notes = slide.notes_slide.notes_text_frame.text.strip() if slide.has_notes_slide and slide.notes_slide.notes_text_frame else ""
        body = "\n".join(texts)
        out.append(f"\n## Slide {i}\n{body}")
        if tables: out.append("\n[TABLE]\n" + "\n\n".join(tables))
        if notes: out.append(f"\n[SPEAKER NOTES]\n{notes}")
        meta = [m for m in (f"{cnt['pic']} picture(s)" if cnt["pic"] else "", f"{cnt['ole']} embedded object(s)" if cnt["ole"] else "", "native equations" if has_math else "") if m]
        if meta: out.append(f"\n[CONTAINS: {', '.join(meta)}]")
        why = []
        if len(body) < 120: why.append("little text")
        if meta: why.append("visual/equation content")
        if body and FLAG_WORDS.search(body.split("\n")[0]): why.append("exercise/example/activity title")
        if why: flags.append((i, "; ".join(why)))
    return "\n".join(out), flags

def docx_md(path):
    import docx
    d = docx.Document(str(path))
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        parts.append("\n".join(" | ".join(c.text.strip() for c in r.cells) for r in t.rows))
    return "\n".join(parts), []

def main():
    root = Path(sys.argv[1]); root.mkdir(parents=True, exist_ok=True)
    inv = ["# Inventory"]
    for f in sys.argv[2:]:
        p = Path(f); d = root / re.sub(r"[^A-Za-z0-9_-]+", "_", p.stem)[:60]; d.mkdir(exist_ok=True)
        ext = p.suffix.lower(); flags = []
        try:
            if ext == ".pptx": md, flags = pptx_md(p)
            elif ext == ".docx": md, _ = docx_md(p)
            elif ext == ".pdf": md = run(["pdftotext", "-layout", str(p), "-"]).stdout
            elif ext in (".txt", ".vtt", ".srt", ".md"): md = p.read_text(errors="ignore")
            else: md = f"(unsupported type {ext}: inspect manually)"
        except Exception as e:
            md = f"(extraction failed: {e})"
        (d / "content.md").write_text(f"# {p.name}\n{md}")
        if ext in (".pptx", ".ppt", ".pdf"): render(p, d / "slides")
        inv.append(f"\n## {p.name}\n- folder: {d}\n- chars extracted: {len(md)}")
        if flags: inv.append("- slides to VIEW: " + ", ".join(f"{n} ({w})" for n, w in flags))
        if ext == ".pdf" and len(md.strip()) < 200: inv.append("- almost no text: likely scanned; read the PNGs")
    (root / "inventory.md").write_text("\n".join(inv)); print("\n".join(inv))

if __name__ == "__main__":
    main()
```

Requirements: pandoc, python-pptx, python-docx, Pillow, LibreOffice (`soffice`) and poppler (`pdftoppm`, `pdftotext`). Install any that are missing. If `soffice` is unavailable, extract the text anyway and render slides another way. Never skip the visual check.
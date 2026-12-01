---
name: humanize
description: "Run a staged voice-rewrite pass over a document — varied rhythm, concrete detail, real stance, no filler — while preserving every fact, argument, and citation. Use ONLY when the user explicitly asks for this pass by name: 'humanize', '/humanize', 'run the humanize skill', or a direct request to do a voice pass on a specific document. Do NOT use proactively. Do NOT trigger merely because a draft sounds robotic, generic, stiff, or AI-written, or because the user asks to edit, polish, improve, reword, or rewrite something — handle those directly instead. Do NOT invoke as a follow-on stage of any other skill or workflow, and never chain into it automatically after drafting or refining."
---

# Humanizer

## Invocation

**This skill is manual-only.** It runs when the user names it and not otherwise.

Do not start this pipeline because a document happens to read as flat or templated, because the user asked for editing or polishing help, or because another skill has just finished. Ordinary editing requests get handled directly, in the normal way, without this skill. If a user's draft would clearly benefit from a full voice pass, it is fine to mention in one line that the skill exists — then wait to be asked.

Once invoked, run the whole pipeline. Do not carry it over into later turns: when the pass is finished, the skill is finished.

---

## Purpose

Take a document that is **structurally fine but tonally dead** — accurate, organized, on-topic, and unmistakably machine-shaped — and rewrite it so it reads as though a competent human wrote it deliberately.

The core insight: the things that make text read as AI-generated are, almost without exception, **also just bad writing**. Uniform sentence rhythm. Abstraction where a specific belongs. Hedging that commits to nothing. Summary sentences that repeat what was just said. Words chosen for register rather than meaning. Fixing these does not disguise the writing — it improves it. That is the whole job.

This skill does not generate content. It assumes the ideas, evidence, and structure are already there and works purely on **how they are expressed**.

---

## Scope

This is a prose-quality skill. It works by making writing genuinely better, not by gaming a classifier.

It therefore **does not** insert invisible or look-alike Unicode characters, deliberate typos, broken grammar, or randomized noise to shift statistical metrics. Those tricks degrade a real document, are trivially stripped or spotted, and don't survive a human reader. They also aren't necessary: prose with real rhythm and real specifics reads as human because it *is* better written.

Where a document is being submitted somewhere that has rules about AI assistance or authorship disclosure, complying with those rules is the author's call and outside what this skill does.

---

# Inputs Required Before Starting

Confirm you have (or can reasonably infer):

1. **The document** — the full current text.
2. **The register** — academic, business, technical, journalistic, personal, marketing. This sets how formal the output should stay. Getting this wrong is the most common failure: "humanizing" a legal memo into chat is not a win.
3. **The voice target** — one of:
   - **A writing sample from the user** (best case — see *Stage 0*),
   - **A described voice** ("plain and direct", "warm but authoritative", "dry and technical"),
   - **Default** — plain, specific, confident, unshowy.
4. **Hard constraints** — word limit, required structure, referencing style, terminology that must not change.
5. **Fixed elements** — quotations, citations, defined terms, data, names, legal or technical phrasing that must survive untouched.

If something's missing, make a clearly labelled assumption and proceed rather than stalling — but flag any constraint that could force a re-do, especially a word limit.

---

# Non-Negotiables

These bound every stage. Violating them turns an improvement into damage.

**Preserve meaning exactly.** Every claim, qualification, and logical relationship in the source must survive. If the original says a result was partial, the rewrite does not say it was conclusive. Rhythm is never worth a changed fact.

**Never invent specifics.** The strongest de-AI move is replacing abstraction with concrete detail — and the strongest temptation is to *fabricate* that detail. Do not. Pull specifics from the source document, the user's supplied materials, or the cited references. If a sentence is limp because it lacks a number, a date, or a name that genuinely isn't available, either leave it general or mark it `[NEED: specific figure]` for the user to fill. A fabricated statistic is a far worse defect than a flat sentence.

**Keep citations bound to their claims.** When sentences are split, merged, or reordered, each citation must stay attached to the proposition it actually supports. Re-check every citation after any structural edit. This is the single most common way a voice pass silently breaks an academic document.

**Don't add errors.** No introduced typos, no deliberate grammatical mistakes, no misused words. Human writing isn't characterized by errors; it's characterized by rhythm, specificity, and stance.

**Don't fake a person.** No invented anecdotes, no fictional first-person experience, no "when I worked at…" unless the user has actually supplied that material.

**Match register, don't universally casualize.** Contractions, sentence fragments, and second person are tools, not requirements. In a formal academic report, voice comes from rhythm, precision, and commitment — not from sounding chatty.

---

# The Pipeline

Run in order: **Calibrate → Diagnose → Restructure → Re-rhythm → De-inflate → Verify.**

Each stage has a distinct job. Doing them at once produces a mushy single rewrite where the model fixes the obvious words, leaves the paragraph shapes untouched, and declares victory — the most common failure mode of this task.

**Output the diagnosis table (Stage 1) to the user, then run Stages 2–4 silently without pausing.** The diagnosis is worth reading on its own — it tells the user which habits to watch for in future drafts. The intermediate restructure, re-rhythm, and de-inflate passes are process, not deliverables; surface only the final rewritten document and the change report from Stage 5.

---

## Stage 0 — Calibrate

Establish the target voice before touching anything.

**If the user supplied a writing sample**, analyse it explicitly and write down what you find, because you will be matching it deliberately for the rest of the pipeline:

- Average sentence length, and the *range* — do they write 8-word sentences? 45-word ones?
- Paragraph length and whether it varies.
- Do they use contractions? First person? Rhetorical questions? Fragments?
- Punctuation habits — semicolons, dashes, parentheses, colons.
- Vocabulary level, and any words they clearly favour or avoid.
- How they open and close paragraphs. Do they signpost, or just move?
- Level of hedging — do they commit to claims or qualify heavily?

Report this profile back as a short list. It becomes the spec.

**If no sample exists**, state the default target plainly so the user can correct it: plain, direct, specific, varied in rhythm, willing to commit to a claim, formal enough for the register.

---

## Stage 1 — Diagnose

Read the document and mark what makes it read as machine-written. **Do not fix anything yet.** Separating diagnosis from repair is what stops the rewrite from being a light word-swap.

Consult `tells.md` in this skill's directory for the full catalogue with before/after examples. Work through it systematically rather than from memory — the structural tells (paragraph shape, section symmetry, summary-sentence disease) are the ones most often missed, and they matter more than the vocabulary ones.

Produce a table:

| # | Location | Tell | Evidence (quote) | Severity |
|---|----------|------|------------------|----------|

Severity is High / Medium / Low. Rate **structural and rhythmic tells above vocabulary tells** — a document where every paragraph has the identical topic-support-support-summary shape reads more mechanical than one containing the word "leverage".

Then add three summary metrics, since they drive Stage 3:

- **Sentence length**: mean, and the spread (shortest / longest). AI prose typically clusters at 15–25 words with almost nothing outside it. Human prose swings.
- **Paragraph shape**: how many paragraphs follow the same template.
- **Commitment**: how many claims are hedged, and whether the hedging is doing real epistemic work or is just padding.

A diagnosis that finds only vocabulary problems is an incomplete diagnosis. Re-read for structure.

---

## Stage 2 — Restructure

Fix the shape before the sentences. This is the stage most often skipped and it does the heaviest lifting.

- **Break paragraph uniformity.** Vary length deliberately. A one-sentence paragraph after three long ones lands hard and is something the templated draft will never do on its own.
- **Delete summary sentences.** The closing sentence that restates the paragraph's point is the most reliable AI fingerprint in the entire document, and cutting it almost always improves the prose. Trust the reader.
- **Kill the signpost scaffolding.** "Furthermore", "Moreover", "Additionally", "In conclusion" — most can go entirely. Where a genuine logical link exists, carry it in the sentence's content rather than announcing it.
- **Break section symmetry.** If every section runs to the same length with the same subheading depth, let the important ones run longer and the minor ones stop early. Real documents are lumpy because real arguments are lumpy.
- **Un-perfect the lists.** If every bullet has identical grammatical shape and near-identical length, vary them. Better still, ask whether the list should be prose — AI reaches for bullets to avoid writing transitions.
- **Front-load the point.** Where a paragraph winds up before arriving, move the claim to the first sentence.

Re-check citations after every move.

---

## Stage 3 — Re-rhythm

Now the sentences. **This is the stage that most determines whether the output reads human**, because rhythm is what readers register before they register word choice.

- **Force variance.** Deliberately write some very short sentences (3–8 words) and some long ones (35+). Aim for a spread, not an average. A useful check: read three consecutive sentences aloud; if they have the same shape and length, break one.
- **Vary sentence openings.** If a run of sentences all open with subject-verb, restructure one to open with a subordinate clause, a prepositional phrase, or a conjunction.
- **Cut the antithesis reflex.** "It's not just X, it's Y", "not only… but also", "more than X, it is Y" — these are structurally addictive to AI drafts. Keep at most one per document, where it earns its place.
- **Break the tricolon habit.** Three-item lists where the third item adds nothing ("clear, concise, and compelling") should become two items, or one precise one.
- **Restore active agency.** "The implementation of the framework facilitates improved coordination" → "The framework helps teams coordinate." Give sentences human subjects doing things where the meaning permits.
- **Make it specific.** Replace abstraction with detail *drawn from the source* — a number, a date, a name, a mechanism. This does more than any other single edit. See the fabrication rule above.
- **Commit.** Strip hedges that aren't doing epistemic work. "may potentially indicate a possible relationship" → "suggests a relationship". Keep hedging where the evidence genuinely is uncertain — selective hedging reads far more credible than uniform hedging, and it's *how* real researchers write.

---

## Stage 4 — De-inflate

Word-level cleanup. Quick pass, real gains.

- **Deflate register-inflated vocabulary** where a plain word means the same thing: utilize → use, facilitate → help/enable, leverage → use, underscore → show, delve into → examine, myriad → many, robust → strong/reliable, navigate → handle, comprehensive → full/complete.
- **Cut throat-clearing**: "It is important to note that", "It is worth mentioning that", "It should be emphasized that". The sentence after the throat-clearing is the actual sentence. Start there.
- **Cut hollow openers**: "In today's rapidly evolving landscape", "In an era of", "As technology continues to advance".
- **Retire the vogue nouns**: landscape, realm, tapestry, testament, cornerstone, beacon, journey, ever-evolving, game-changer, pivotal, crucial (when it means "important"), delve, myriad.
- **Fix intensifier inflation**: "significantly", "substantially", "dramatically" attached to claims that aren't sized. Either give the size or drop the intensifier.
- **Watch the punctuation tic**: the parenthetical em-dash pair every third sentence. Em-dashes are fine — the *metronomic regularity* is the tell. Vary with commas, colons, parentheses, or a full stop.

Do not run this as a find-and-replace. Some of these words are the right word in context; "crucial" in a risk analysis may be precisely correct.

---

## Stage 5 — Verify

Check the rewrite didn't cost anything.

1. **Meaning integrity** — go claim by claim against the original. Anything strengthened, weakened, or dropped? Restore it.
2. **Citation integrity** — every citation still attached to the claim it supports, every reference still in the list, style still consistent.
3. **No fabrication** — every specific in the rewrite traceable to the source. Any `[NEED: …]` markers listed for the user.
4. **Constraint check** — word limit, required structure, terminology.
5. **Register check** — did casualizing overshoot? Any sentence that now sounds glib in a formal document gets pulled back.
6. **Read-aloud test** — read it through. Where you stumble, a sentence is wrong. Where you get bored, a paragraph is still templated.
7. **Rhythm re-measure** — recompute mean sentence length and spread from Stage 1. The spread should be visibly wider. If it isn't, Stage 3 didn't happen properly; go back.

Then report to the user: what changed, what you deliberately left alone and why, any `[NEED: …]` gaps, and the before/after rhythm numbers.

---

# Output Format

Deliver in two moments:

1. **The diagnosis table** (Stage 1) with the three metrics — output this first and proceed immediately without waiting.
2. **The rewritten document** (after Stages 2–4 complete silently), as a file when it's longer than a screen or two, followed by a **change report** — the significant edits, anything intentionally preserved, and open `[NEED: …]` items.

Keep the original intact and separate. Voice edits are subjective and the user may want to revert individual moves.

---

# When It's Worth Invoking

This skill is standalone and never runs itself. The notes below are for the **user** deciding when to call it — not licence to trigger automatically.

Best results come from running it on a document that is otherwise finished. If the argument is still moving, a voice pass is premature — rewriting sentences that are about to be cut wastes the effort. Compression also re-flattens rhythm, since trimming to a word limit strips exactly the varied-length sentences and concrete asides this pass adds. So if a document is going to be cut down, cut it first and run this afterwards.

None of that should be read as a pipeline. Nothing here hands off to this skill, and this skill hands off to nothing.

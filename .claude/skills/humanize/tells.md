# Catalogue of AI Writing Tells

Reference for Stage 1 (Diagnose). Work through the categories in order — they are listed roughly by how much they affect a reader's sense that text is machine-written.

Structural and rhythmic tells matter most. A document can contain zero flagged vocabulary and still read unmistakably synthetic if every paragraph has the same shape. The reverse is rarely true.

**Contents**
1. Structural tells
2. Rhythmic tells
3. Syntactic tells
4. Stance and epistemic tells
5. Lexical tells
6. Texture tells
7. What is *not* a tell

---

## 1. Structural tells

### 1.1 The uniform paragraph
Every paragraph runs topic sentence → two or three supporting sentences → summary sentence. Four to six sentences, every time.

Human paragraphs are uneven. Some make a point and stop. Some run long because the idea needed room.

**Fix:** vary length deliberately. Let one paragraph be a single sentence.

### 1.2 Summary-sentence disease
The most reliable single fingerprint. Each paragraph closes by restating what it just said.

> Before: *The 2019 restructure reduced approval layers from five to two. Median turnaround fell from eleven days to three. Staff reported less duplication of effort. Overall, the restructure delivered meaningful improvements in efficiency.*

> After: *The 2019 restructure reduced approval layers from five to two. Median turnaround fell from eleven days to three, and staff reported less duplication of effort.*

The last sentence added nothing the reader hadn't assembled. Cutting it also cuts three of the four flagged words.

### 1.3 Section symmetry
Every section the same length, same subheading depth, same internal shape. Real arguments are lumpy: the load-bearing section should be visibly longer than the throat-clearing one.

### 1.4 Announced structure
> *This section will examine three factors. First, … Second, … Third, … In summary, this section has examined three factors.*

Announcing, delivering, then recapping triples the scaffolding. Deliver the content; let the headings do the navigation.

### 1.5 Bullets standing in for prose
AI reaches for lists to avoid writing transitions. If the items have a logical relationship — cause, sequence, tension — prose carries it better. Keep lists for genuinely parallel, non-sequential items.

### 1.6 Perfect parallelism
Every bullet the same grammatical shape and near-identical length:

> - Improving operational efficiency across departments
> - Enhancing customer satisfaction through service
> - Reducing overall costs within the organization

Real lists are ragged. Vary length and structure, and cut the padding words that force each line to the same width.

---

## 2. Rhythmic tells

### 2.1 Length clustering
**The strongest tell in the whole catalogue.** AI sentences cluster at 15–25 words with almost nothing outside it. Human writing swings from four words to fifty.

Measure it. Report mean *and* spread.

> Before: *The findings indicate a strong correlation between the two variables. This relationship remained consistent across all three test conditions. These results align with previous research conducted in similar contexts.* (three sentences: 12, 12, 13 words)

> After: *The two variables correlate strongly, and the relationship held across all three test conditions — including the low-sample condition, where the earlier Vasquez study had found nothing. That last result is the interesting one.* (two sentences: 32, 6)

### 2.2 Uniform sentence openings
Six consecutive sentences opening subject-verb. Break the run: open one with a subordinate clause, one with a prepositional phrase, one with a conjunction.

### 2.3 The metronomic em-dash
Em-dashes are not an AI tell. A *parenthetical pair every third sentence* is. Vary the punctuation carrying the aside — commas, parentheses, colons, or split into two sentences.

### 2.4 Transition-word scaffolding
Furthermore. Moreover. Additionally. Consequently. In conclusion.

Most can be deleted with no loss — the logical relationship is usually already visible in the content. Where it isn't, carry it in the sentence rather than badging it.

---

## 3. Syntactic tells

### 3.1 The antithesis reflex
> *It's not just a tool — it's a philosophy.*
> *This is more than a policy change; it is a cultural shift.*
> *Not only does it reduce cost, but it also improves morale.*

Structurally addictive to AI drafts and immediately recognizable. At most one per document, where the contrast is genuinely the point.

### 3.2 The reflexive tricolon
Three items where two would do, and the third adds nothing:

> Before: *a clear, concise, and compelling argument*
> After: *a tight argument*

Watch for the third item that is a near-synonym of the second.

### 3.3 Abstract-noun subjects
Nominalization drains the agency out of a sentence.

> Before: *The implementation of the new framework facilitates enhanced coordination between departments.*
> After: *The new framework helps departments coordinate.*

Look for subjects ending in *-tion*, *-ment*, *-ance*, *-ity*.

### 3.4 Passive-by-default
Passive voice is correct in plenty of academic contexts — methods sections, where the actor is genuinely irrelevant. It is a tell when it is *uniform*, hiding actors throughout a document that has actors.

### 3.5 Participial-phrase stacking
> *Building on this foundation, leveraging existing infrastructure, and drawing on stakeholder input, the team developed a solution.*

Three front-loaded participial phrases before reaching the subject. One is fine.

---

## 4. Stance and epistemic tells

### 4.1 Uniform hedging
> *This may potentially suggest a possible relationship that could indicate some degree of influence.*

Four hedges on one claim. The effect is the opposite of caution — it reads as having no position at all.

> After: *This suggests the two are related, though the sample is too small to say how strongly.*

One hedge, and it names the actual limitation. **Selective hedging reads more credible than uniform hedging**, and it's how real researchers write: confident where the evidence is solid, explicitly cautious where it isn't.

### 4.2 The both-sides non-landing
Presenting two positions with perfect symmetry and never committing. Where the source material supports a conclusion, state it. Where the balance is genuinely the finding, say *that* — as a claim.

### 4.3 Compulsory balance
Every criticism immediately softened, every claim followed by "however, it is important to consider…". Sometimes a thing is just a weakness.

### 4.4 The manufactured caveat
Limitations sections listing generic caveats that apply to all research and none of it specifically. A real limitation is specific: which claim it undercuts and by how much.

---

## 5. Lexical tells

### 5.1 Register inflation
Long word where a plain one means the same thing:

| Inflated | Plain |
|---|---|
| utilize | use |
| facilitate | help, enable, allow |
| leverage (verb) | use |
| underscore | show, highlight |
| delve into | examine |
| myriad | many |
| robust | strong, reliable |
| navigate (abstract) | handle, deal with |
| comprehensive | full, complete |
| endeavour | try |
| commence | start |
| prior to | before |
| in order to | to |
| a number of | some, several |

Not a find-and-replace list. Sometimes the long word is the right word.

### 5.2 Vogue nouns and adjectives
landscape · realm · tapestry · testament · cornerstone · beacon · journey · ecosystem (non-biological) · game-changer · paradigm · pivotal · crucial (meaning "important") · vital · seamless · ever-evolving · multifaceted · nuanced · holistic

### 5.3 Throat-clearing
> It is important to note that… · It is worth mentioning that… · It should be emphasized that… · One must consider that…

The sentence after the throat-clearing is the sentence. Start there.

### 5.4 Hollow openers
> In today's rapidly evolving landscape… · In an era of unprecedented change… · As technology continues to advance… · Since the dawn of…

Delete and begin with the actual first point.

### 5.5 Unsized intensifiers
*significantly, substantially, dramatically, considerably* attached to unquantified claims. Give the size or drop the word.

> Before: *Costs were reduced significantly.*
> After: *Costs fell 18%.* — or just *Costs fell.*

### 5.6 The verb "ensure"
Appears constantly in AI drafts, and usually overclaims — few measures *ensure* anything. Usually means "helps", "makes more likely", or "is intended to prevent".

---

## 6. Texture tells

### 6.1 Specificity vacuum
The deepest tell, and the hardest to fix honestly. AI writes *"significant delays in the approval process"*; a human who was there writes *"the approvals sat with legal for six weeks"*.

**Fix by drawing specifics from the source material — never by inventing them.** If the number genuinely isn't available, leave the sentence general or mark `[NEED: specific figure]`. A fabricated detail is a much worse defect than a flat sentence.

### 6.2 Frictionless narrative
Everything proceeds smoothly, every framework applies cleanly, every finding aligns with prior work. Real work is messier. Where the source shows a method that partly failed, evidence that conflicts, or a framework that fits awkwardly — say so. Acknowledged friction is one of the most human things prose can do, and in academic writing it earns marks rather than losing them.

### 6.3 Uniform coverage
Every subtopic given equal weight regardless of importance. Human writers dwell on what interests them and skate over what doesn't.

### 6.4 The absent reader
No anticipation of objection, no address to the reader's likely doubt. Real argumentative writing knows someone is pushing back.

---

## 7. What is *not* a tell

Don't "fix" these — flagging them wastes effort and damages the document.

- **Em-dashes.** Fine punctuation. Only the metronomic pairing is a tell.
- **Formal register.** Academic and legal writing is supposed to be formal. Voice comes from rhythm, precision, and commitment — not from contractions.
- **Correct grammar.** Never introduce errors. Human writing isn't defined by mistakes.
- **The word "however".** Ordinary connective. Only a problem in a stack of scaffolding.
- **Passive voice in methods sections.** Often the correct choice.
- **Technical jargon that is the precise term.** Deflate register inflation, not domain vocabulary. A "robust standard error" is not a "strong standard error".
- **Structure and headings.** A well-organized document is not a suspicious one.
- **Consistent terminology.** Academic writing should call the same thing by the same name every time. Do not introduce elegant variation for its own sake — it creates ambiguity.

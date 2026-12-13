# Writing Method (Sections 3-8, 11)

Part of the `report-instructions` skill. Rule IDs match `Report_Writing_Method.docx`; evidence for each rule is in `Report_Writing_Method_Evidence.docx`. The process (Section 1), Tier 1 rules (Section 2) and the pre-submission gate (Section 3) are in `SKILL.md`. Section numbers 3-8 and 11 below are kept from the combined source so rule references stay stable.

## 3. Argument structure and cohesion (TEEL + question-led)

TEEL (Topic, Explanation, Evidence, Link) governs the shape of the argument at report and section level. The question-led rules (R02, R16) make TEEL concrete.

### 3.1 Whole report (mandatory)
- **Topic:** the Introduction gives two or three sentences of context, then the question(s), the thesis, the decision-maker and a one-sentence roadmap (R02, R11).
- **Explanation and Evidence:** body sections build and support the thesis in a logical order, each answering part of the question.
- **Link:** the Conclusion answers each question in order, states how robust each answer is, ranks what matters most and says what cannot be concluded (R19). Recommendations, if any, follow from the findings (Section 6).

The Introduction and Conclusion do not need their own internal TEEL cycle.

### 3.2 Main body sections (mandatory)
Each top-level body section follows TEEL across its paragraphs:
- **Topic:** opens with the question the section answers and the earlier finding it builds on (R16). Title the section with its finding, not its topic (R08), when the brief allows.
- **Explanation:** interprets results (R14) and explains mechanisms (R15).
- **Evidence:** cited data, research, analysis, tables and figures that measure the outcome claimed (R03, R29).
- **Link:** closes with a one-sentence answer and how it feeds the next section or the thesis.

### 3.3 Subsections (mandatory minimum)
Open with a topic sentence stating what the subsection contributes; close with a link sentence. Do not pad a short subsection to fit TEEL.

### 3.4 Paragraphs (minimum standard)
Every prose paragraph opens with a clear topic sentence, makes one main point (split any paragraph carrying two), and cites every factual claim.

When drafting, reviewing or refining, check structure in this order: report level, then each main section, then each subsection's opening and closing sentences, then the paragraph standard. Fix any structure that skips or reorders a mandatory TEEL step as standard practice.

### 3.5 Cohesion rules
- **R16 Link sections.** Each section names the earlier finding it builds on and flags findings used later. Descriptive findings justify later choices (for example, the industry highlighted in descriptive statistics becomes the industry dummy). Evidence a main claim depends on stays in the body, not the appendix.
- **R09 Trace actions to causes.** Keep the chain visible: case event → cause → objective → action → outcome measure.
- **R18 Prose carries reasoning.** Tables hold numbers; every table and figure is referred to in the text and followed by a paragraph stating what it shows, the pattern that matters and its implication. No reasoning inside table cells or bullet points unless the brief asks for a list.
- **E1 Connect findings.** Add one paragraph showing how the findings reinforce or qualify each other.

### 3.6 Executive Summary and other parts
The Executive Summary (only if the brief requires one), glossary, appendices, recommendation lists, tables, figures, captions, cover sheet, table of contents and reference list are not bound by TEEL. The Executive Summary leads with the answer and its implication, then the data and method, then the main limitation; it never lists results. Write it last and keep within any word cap.

---

## 4. Analysis and interpretation

### 4.1 Analysis sequence
For each important result: **Claim → Evidence → Interpretation (R14) → Mechanism (R15) → Evaluation (reliability, alternatives) → Implication for the decision-maker (R11) → Link to the question (R02).** For minor supporting results, Claim → Evidence → Interpretation → Link is enough.

### 4.2 Rules
- **R14 Four elements** for every result (SKILL.md Section 2).
- **R29 Select numbers for the argument** (SKILL.md Section 2). Report only descriptive features that matter later (skew, outliers, clustering) and say how they affect the analysis.
- **R15 Explain by mechanism.** After every "X happened / failed / is high", explain why: the behaviour or channel involved. For failures, test at least two candidate causes and say which the evidence supports. Check the mechanism against how the variable is measured (level vs rate vs per unit). Describing which cases are high or low is not an explanation.
- **R10 Reliability.** Keep one place that states what the evidence can and cannot support, and test every later claim and recommendation against it. **E2:** assess evidence quality immediately before each conclusion.
- **R23 Limitations.** State each limitation once, in place, with the conclusion it weakens and the direction. No pre-emptive excuses before results are shown; do not repeat the same limitation across sections.
- **R20 Choices from the question.** Choose what to test, model, compare or recommend because the question needs it, never because a result came out significant.
- **R24 Rank lists.** Assets, risks, KPIs, options and findings are ranked or tiered with stated criteria. **E5:** say which matters most and why.
- **R25 Outcome measures.** Every objective has at least one measure that would move only if the problem improved; activity measures are labelled as leading indicators.
- **R26 Data handling.** When removing, imputing or transforming data, test whether the affected observations differ systematically and report it; justify transformations from the descriptive evidence.
- **E3 Frameworks.** Where frameworks are used, say what each shows about the case and which is more useful here; do not only fill them in.
- **E4 Reason, do not report.** Every output is followed by its meaning and mechanism.

### 4.3 Known failure modes (check while drafting)

| You wrote | Do instead |
|---|---|
| Evidence for a different outcome (exports for productivity; reach for effectiveness; R&D for outputs; legal design for outcomes) | Find an outcome measure or a labelled proxy |
| A number with no meaning ("R² = 0.0002") | Add what it implies for the question |
| A number with no claim (exhaustive descriptives; a figure mixing indicators from different periods) | Attach a claim or move it to an appendix |
| "X failed" or "X is high" with no "because" | Mechanism; two candidate causes for failures |
| A limit instead of an answer ("no evaluation exists") | Best proxy, then the limit |
| An outcome credited to a policy that started after the trend | Timing check; write "coincides with" |
| A pre-emptive excuse before results | One limitation, in place, with its effect |
| A section that ignores what the previous one found | Link back; use the earlier finding to justify the choice |
| A figure shown but not discussed | Interpretation paragraph |

---

## 5. Evidence and referencing

- **R03 Evidence match.** During research, keep a claim-evidence table: claim | outcome asserted | evidence and source | what the evidence measures | match? | proxy and label. Prefer evidence over time for claims of change.
- **R04 Workings shown** for every calculated figure.
- **R21 Sources.** Cite a source only for what it concludes. Check its type (empirical vs review), topic fit, direction of finding and date. "Research consistently shows" needs several studies. A transferred example states why it applies and where it does not.
- Every number in text, tables and slides carries its source.
- Every in-text citation appears in the reference list, and every reference-list entry is cited in the text.
- Claims about the writer's own process (AI use, robustness checks, verification) point to the log, appendix or table that shows them.
- **R12 Reproduce.** Regenerate every reported number from the final code or source; the report must match the code.
- Projections are labelled as projections; the evidence period matches the period the question asks about.
- Citation and reference entry format: `referencing.md`. Reference list layout: `formatting.md` Section 9.10.

---

## 6. Recommendations, implications and conclusions

- **R17 Full specification, exact count.** Give exactly the number the brief asks for. Each recommendation states the action, owner, resources or cost, timeline, outcome measure, main trade-off and its mitigation, and a feasibility note. If the count is ambiguous, develop one fully and mention any others in a sentence.
- **R05 Evidence tag.** Each recommendation names the finding that supports it; promised outcomes (margin, returns, growth) must be measured by that finding.
- **R30 Decision-maker level, phased.** Pitch recommendations at the decision-maker named in the task (Board, management team, policy unit) with phases, milestones, owners and checkpoints.
- **R11 Implications are actions.** Write each implication as what a named decision-maker should do differently, not as a warning.
- Where evidence is only correlational, recommend a test (trial, pilot, holdout) with a success metric set in advance.
- **R19 Conclusion.** Answer each question in order; state robustness; rank what matters; state what can and cannot be concluded.
- Keep the strength that already works: a recommendation that names its own downside and redesigns itself around it.

---

## 7. Voice and language

- **Register:** formal academic, third person by default ("This report examines…"). First person only in reflective sections required by the brief: "I" for individual work, "we" for group work.
- No contractions. Plain formal vocabulary. No filler transitions ("moreover", "furthermore", "it is important to note that"). No em-dashes; use full sentences with commas, semicolons and full stops. Prose over bullets except where the brief asks for a list.
- **R13 Define or delete.** Define every technical term on first use. No coined shorthand ("coverage vs informativeness"), vague referents ("that evidence", "the rationale", "this") or metaphors standing in for reasoning ("the CLT offers weak protection"). One idea per sentence; write out the full reasoning chain.
- **Select first, then compress (R07, R33).** Cut weaker points and filler and move description, raw data and workings to appendices first (reasons stay in the body, R36); then compress the wording of what remains into plain, direct sentences. Spell each term out at first use in the body even when an abbreviations table exists ("the Official Cash Rate (OCR)"), then use the short form (R39). State a figure once: if a body table shows it, cite the table and keep in the prose only the figure the argument turns on. Never drop an explanation, a mechanism or a qualification to save words, and check every compressed sentence for meaning that has gone vague or wrong (R33).
- **R34 Name the comparator.** Every comparison, verb and quantity says what it refers to: "pay depositors more", not "pay more"; "NZD 389.99 more than the 6+6 option", not "NZD 389.99 more"; "the gaps between the banks' rates", not "the gaps"; "the chance of needing the funds at month six", not "an early need"; "a smaller share of deposits", not "fewer deposits" when a share is meant. Use "fits", "leads" or "the lead" only where the sentence says what is fitted or led.
- **Plain and complete, not dense (R36, R39).** Withdrawn in v1.8: a dry, dense voice that states conclusions without their reasons. A marked report written that way was called "too abstract" and lost marks on every analytical criterion. Write plain sentences of claim, reason, evidence and meaning; to fit the limit, move optional extras (extra scenarios, figures, side checks, secondary sources) whole to an appendix with their reasoning, never a basic question, a rubric element or the reason behind it. Precision (R13, R34) still applies.
- **R22 Calibrated, not hedged.** State findings directly. No absolutes (ensure, eliminate, zero, 100%, all, prove, demonstrably, would have prevented) unless definitional. Associative verbs (is associated with, coincides with) for observational evidence; causal verbs only for causal designs. Superlatives need comparative evidence. Figure titles claim only what the figure shows. Flag real uncertainty plainly, once, with its effect.
- **Units:** state them precisely (percentage points vs per cent; currency; per unit).

---

## 8. Course-nature modules

Apply Sections 1-7 first, then every module that fits the task.

### 8.1 Analytics and data reports (AN)
Markers reward a decision question, justified cleaning with tested consequences, visuals that each answer a question, interpretation for management, claims within the data, and recommendations framed as tests where evidence is correlational.
- **AN1** Each visual answers one stated question; chart settings (bins, scales, labels) chosen deliberately; caption numbers match in-text references.
- **AN2** Match methods to the task's scope; methods beyond it only when a stated question requires them, and say why.
- **AN3** The report matches the code: every methods claim is reproduced by the submitted script; seed and software versions stated.
- **AN4** Correlational evidence → recommend a trial or holdout with a pre-specified success metric.
- **R26** Compare removed or imputed rows with retained rows and report the result.
- Do not carry heavy inferential detail into a descriptive brief without a question that needs it.
- Module gate: every figure tied to a question; methods justified by a question; methods claims match the script; tests proposed for correlational findings; dropped rows compared.

### 8.2 Economics and econometrics reports (EC)
Markers reward "strong econometric reasoning rather than simply reporting R output": every coefficient interpreted for sign, magnitude, significance and economic meaning; theory-based expectations; diagnostics with consequences.
- **EC1** Interpret the main variable first, then significant, then insignificant variables. For each: sign; magnitude in percentage points or natural units over a meaningful change (e.g. interquartile range); significance; economic meaning; consistency with theory or prior studies.
- **EC2** Derive expected signs from theory, including competing mechanisms and the expected net sign; hypotheses in plain language; equations in standard notation.
- **EC3** Report each diagnostic as: why test, which test, hypotheses, result, consequence for the main estimates, remedy and its limits.
- **EC4** Compare models in one paragraph: coefficient change, significance change, adjusted R² change and why adjusted R² is used, reason, decision on the final model.
- **EC5** Judge economic size against a benchmark (policy targets, prior estimates).
- **EC6** Organise literature by finding (agreement, conflict, reason), ending with the gap and what this study adds; use only empirical studies when the brief asks for them.
- **EC7** Endogeneity: mechanism in econometric terms (feedback, omitted variable, measurement), direction of bias, instrument relevance and exclusion conditions.
- **EC8** Policy recommendations only from significant, robust results; research advice such as "use panel data" is a limitation, not a policy.
- **EC9** When the word limit binds, prefer dense, plain sentences to polished prose (Section 7): each sentence carries a claim, a figure or a reasoning step, and every comparison names its comparator (R34).
- Interpret first, qualify second.
- Module gate: every coefficient complete; signs argued from theory; every diagnostic states its consequence; model comparison ends in a decision; policy recommendations rest only on robust results.

### 8.3 Governance, strategy and risk reports (GV)
Markers reward diagnosis of the case to an organisational root cause, correct framework use, analysis at the level the task asks for, a traceable and feasible strategy, outcome metrics, and board-level phased implementation.
- **GV1** Trace the case incident from event to failed control to root cause through technical, management and governance layers (accountability, incentives, expertise, normalised risk).
- **GV2** Show how risks interact as a chain before treating them separately.
- **GV3** Hold the governance level; technical controls go to standards or appendices.
- **GV4** Map each control to the threat or attack stage it interrupts.
- **GV5** Check framework codes and method names against the primary standard.
- **GV6** Two-tier metrics, labelled and ranked: governance-process indicators (is oversight working?) and risk-outcome indicators (is risk falling?). Never activity indicators alone.
- **GV7** Test SMART targets for feasibility (resources, dependencies, capability); phase ambitious ones.
- **GV8** Ground leadership recommendations in a named theory and the duty owed to the least powerful stakeholder.
- Module gate: root cause reaches the governance layer; risks shown as a chain; level held; controls mapped to threat stages; codes verified; two-tier metrics; targets feasibility-tested.

### 8.4 Policy and business analysis reports (PO)
Markers reward realised effects evidenced with indicators and trends, disciplined attribution, like-for-like comparison, concepts applied to the firm's or country's own data, and one well-supported recommendation.
- **PO1** For "improved productivity, innovation or inclusion", use measures of that outcome over time; inputs, reach and legal design are context only.
- **PO2** Before crediting a policy or technology: did the change start before it? Is there a comparison group? What else changed? Otherwise write "coincides with".
- **PO3** Use the same indicators for every compared case; derive criteria from the question's outcome words.
- **PO4** When effectiveness is asked, choose a policy or case old enough to have outcome evidence.
- **PO5** Apply concepts to the firm's or country's own numbers; market statistics count only when linked to them.
- **PO6** Match the evidence period to the question's period; label projections.
- Candour about missing evidence never substitutes for a proxy.
- Module gate: every effect claim uses an outcome measure over time or a labelled proxy; every attribution checked; compared cases share indicators; evidence period matches the question.

### 8.5 Reflective sections (any course)
- **R27** Specific episode → what went wrong and why → what I did → evidence (prompt, output, log) → what changed → why it matters to me. Back every claim about your own process with the record.

---

## 11. Open hypotheses and maintenance

Test these on future marked work; do not enforce them as rules.
- Methods beyond a task's stated scope may be penalised unless a question justifies them (one course rewarded them, another did not).
- Depth on fewer points may beat breadth at the word ceiling.
- Unnamed internal inconsistencies may lower "organisation" scores.
- Governance markers may differ on process versus outcome KPIs (GV6 covers both).
- Whether labelled proxy evidence moves policy-analysis criteria from Credit to Distinction.

When a newly marked assignment returns, run `/assignment-audit` in maintenance mode, then update this file and the user guide together, keeping rule IDs stable and incrementing the version.

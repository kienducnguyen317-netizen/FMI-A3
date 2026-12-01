---
name: cite-audit
description: "Audit every citation and sourced claim in a draft before it is refined: verify each source exists, is accessible, and actually supports the claim attached to it; check quotes are exact and page references correct; check in-text citations and the reference list agree; and grade each source's credibility, preferring peer-reviewed sources wherever a stronger one exists. Sources that are relevant but locked behind a subscription, paywall, or login are not silently passed or dropped — they are routed back to the user to retrieve. Use after first-draft and before refine, or any time a draft's citations need verifying against the sources they cite. Do NOT use to write new content or to format a document."
---

# Citation & Claim Auditor

## Purpose

Take a draft that already has citations in it — typically the output of the `first-draft` skill, complete with its `[Citation Needed]` placeholders — and verify, one citation at a time, that **the sourcing is real and the claims are true to their sources** before any refining happens.

This skill answers, for every citation in the draft, four questions:

1. **Does the source exist?** — catch fabricated, hallucinated, or garbled references.
2. **Does the cited source actually support the claim it is attached to?** — catch overreach, page-drift, misattribution, and evidence that says something weaker or different from what the draft claims.
3. **Are quotations exact and references precise?** — catch misquotes, wrong page numbers, and paraphrases that have drifted into distortion.
4. **Is this the right *kind* of source, and the best available?** — prefer peer-reviewed, credible sources, and flag where a stronger one should replace a weaker one.

It sits **between** `first-draft` and `refine`. The reason for the ordering is simple: refining polishes prose and tightens arguments, and there is no point polishing a paragraph built on a citation that turns out to be wrong, weak, or invented. Fix the foundation first, then refine what stands on it.

This skill **verifies and diagnoses. It does not rewrite.** It produces an audit, an annotated draft, and a list of things the user must retrieve — not a corrected report. Corrections happen in `refine`, informed by this audit.

An unverified reference that turns out to be non-existent or misattributed is a serious academic offence regardless of intent. This skill exists to make that failure mode visible **before** submission, not after.

---

# Inputs Required Before Starting

Before auditing, confirm you have (or can reasonably infer):

1. **The draft** — the full current version, with its in-text citations and reference list.
2. **The reference list / bibliography** — as it currently stands, even if incomplete.
3. **Referencing style** — needed to parse in-text citations and match them to entries; default **RMIT Harvard** unless the draft or brief specifies otherwise.
4. **Any source materials the user already has** — uploaded PDFs, datasets, screenshots, saved articles. These are the highest-value input: a source the user has supplied can be verified directly instead of hunted for.
5. **The recency window and any required source types**, if the brief specifies them (e.g. "peer-reviewed sources from the last five years", "at least three empirical studies").

If the draft has no citations and no reference list at all, there is nothing to audit — say so, and point the user back to `first-draft` or to sourcing the claims first. If the referencing style is unclear, make a labelled assumption and continue; it affects parsing, not the substance of the audit.

---

# What Counts as a Claim Requiring a Source

Audit every point in the draft that rests on a source, not only the sentences that happen to have a citation bracket. The absence of a citation on a factual claim is itself an audit finding. Sourced claims include:

- numerical data, statistics, and figures
- statements about industry conditions, trends, benchmarks, or events
- definitions of theories, models, and frameworks attributed to their originators
- statements about what other authors argue, found, or concluded
- direct quotations
- claims presented as established fact that a marker would expect to be evidenced

Original analysis, interpretation, and the author's own reasoning do **not** require a source — but the evidence they build on does. Where the draft blurs the two (analysis stated as if it were sourced fact, or sourced fact presented as the author's own insight), flag it.

---

# The Audit Loop

Work through the draft's citations **one at a time**. For each, produce a single audit record with a verdict. Do not batch verdicts or summarise impressionistically — every citation gets its own record, so the user can see exactly what was checked and what was found.

For each citation, run these checks in order. Stop early only when a check produces a terminal verdict (e.g. NOT FOUND makes the support check moot).

### Step 1 — Resolve the reference

Match the in-text citation to its reference-list entry. Note immediately if:

- the in-text citation has **no matching entry** (orphan in-text) → verdict **ORPHAN**;
- the entry exists but is **incomplete** (missing author, year, title, journal, volume/issue, pages, DOI/URL as the style requires) → record the gap; it may still be verifiable, but the entry must be completed before submission.

Also, once per audit, scan for the reverse orphan: **reference-list entries that are never cited** anywhere in the body. List them — they are either a citation dropped during drafting or padding, and `refine` needs to know which.

### Step 2 — Establish existence and access

Determine whether the source is real and whether its content can actually be read to verify the claim. Use the user's uploaded materials first; then web search and fetch for open sources, publisher pages, DOIs, official statistics, and repositories.

Three outcomes:

- **Accessible** — the full text (or the specific passage cited) can be read. Proceed to Step 3.
- **Exists but locked** — the source plausibly exists and looks relevant, but the full text or dataset needed to verify the claim is behind a **subscription, paywall, institutional login, or purchase**. Do **not** guess whether it supports the claim, and do **not** discard it. Verdict **UNVERIFIABLE (LOCKED)** → route to the user (see *Handling Locked Sources* below).
- **Not found** — after a genuine search (title, authors, DOI, quoted phrases), there is no evidence the source exists as described. Verdict **NOT FOUND**. Treat as critical: this is the signature of a fabricated or hallucinated reference. Do not quietly "fix" it by substituting a different source — report it.

Never resolve a locked source by inventing what it probably says, and never resolve a not-found source by assuming a good-faith typo unless the correct source is then actually located and verified. A plausible-looking citation that cannot be confirmed is not a pass.

### Step 3 — Verify support (the substance check)

For an accessible source, read the cited passage and compare it to the claim the draft attaches to it. Assign one verdict:

- **VERIFIED** — the source says what the draft says it says, at the strength the draft states it, on the page/section cited.
- **PARTIAL** — the source supports a **weaker or narrower** version of the claim than the draft makes. The draft over-claims. Record what the source actually supports, so `refine` can soften the claim to match.
- **MISMATCH** — the source does **not** support the claim, supports something materially different, or is about a different context that doesn't transfer. The claim is currently unsupported.
- **CONTRADICTED** — the source actually says the **opposite** of, or seriously undercuts, the claim. The most damaging finding; surface it prominently.

### Step 4 — Verify precision (quotes and locators)

- **Direct quotations** must be word-for-word exact. Any deviation → **MISQUOTE**, with the correct wording recorded. (Respect copyright: record only the minimum wording needed to show the discrepancy, not long passages.)
- **Page/paragraph references** must point to where the material actually appears. Wrong locator → **BAD LOCATOR**, with the correct one if found.
- **Paraphrases** must not distort. A paraphrase that changes the meaning, strips a necessary qualifier, or states as general what the source stated as specific → treat as **PARTIAL** or **MISMATCH** per the substance check.

### Step 5 — Grade the source (credibility & the peer-review preference)

Independently of whether the source supports the claim, grade *what kind* of source it is. Prefer credible, peer-reviewed sources, and **flag any case where a stronger source should replace a weaker one.**

Assign a tier:

1. **Peer-reviewed** — journal articles, peer-reviewed conference papers, scholarly books from academic presses. **Preferred; the default target for any academic claim.**
2. **Authoritative non-peer-reviewed** — official statistics agencies, regulators, standards bodies, central banks, primary legal/government sources. Appropriate and often *required* for the facts they own (a regulator on a regulatory point beats a journal paraphrasing it).
3. **Reputable secondary** — established reports from recognised institutions, quality long-form journalism, textbooks. Acceptable in support, rarely sufficient alone for a core analytical claim.
4. **Grey / weak** — blogs, wikis, content-marketing pages, undated or anonymous web pages, predatory-journal articles. **Flag for replacement.**

Then apply the preference rule:

> For any claim currently resting on a Tier 3 or Tier 4 source, ask whether a Tier 1 (or, for facts it owns, Tier 2) source exists for the same point. **If one plausibly exists, flag the claim for upgrade** and, where you can, name or locate the stronger source so `refine` can swap it in. Where the stronger source is itself locked, route it to the user per *Handling Locked Sources*.

Also flag, against the brief's requirements where they exist:

- sources **outside the recency window** without a foundational-source justification (a seminal 1970s theory paper is fine; a 2005 statistic presented as current is not);
- **predatory or non-indexed journals** masquerading as peer-reviewed;
- over-reliance on a single source, or on non-scholarly sources where the brief demands scholarly ones.

A source can be **VERIFIED on substance yet still flagged on credibility** — the claim is true to the source, but the source isn't good enough for the band. Both facts go in the record.

---

# Handling Locked Sources (Subscription / Paywall / Login)

This is a first-class outcome of the audit, not an error. Many of the *best* sources — journal articles, paid datasets, standards documents — sit behind subscriptions. A locked source must never be silently dropped in favour of a weaker open one, and must never be marked verified on the basis of an abstract, a snippet, or a guess.

When a source is **UNVERIFIABLE (LOCKED)**:

1. **Record what is known from open metadata** — title, authors, year, journal, abstract, DOI. Enough for the user to locate it instantly.
2. **State precisely what is needed** — the full text, or the specific pages/table/figure/dataset that the claim depends on. Don't ask for the whole article if only one figure is load-bearing.
3. **Ask the user to retrieve it**, if they can — via their institutional library, an existing subscription, interlibrary loan, or the author's copy. Many students have library access that reaches straight past these paywalls.
4. **Say what you'll do once they provide it** — verify the specific claim against the retrieved text and update the verdict from LOCKED to VERIFIED / PARTIAL / MISMATCH accordingly.
5. **If it genuinely cannot be retrieved**, present the honest options rather than papering over the gap: keep the claim flagged as unverified for the author to check, soften it to what an accessible source *can* support, or replace the source — and let the user decide.

Collect every locked source into a single **Retrieval Requests** list at the end of the audit (see Output Format), so the user has one actionable to-do list rather than requests scattered through the record. Prioritise it: sources carrying load-bearing or high-risk claims first, starting with those behind the locked answers to the brief's basic questions (the Credit baseline set in planning), then those behind the evaluation and interpretation that lift the report toward High Distinction.

Do not let a paywall lower the bar. The correct response to "I can't read it" is "please retrieve it," not "I'll assume it's fine."

---

# Verdict Reference

Every citation ends with exactly one **support verdict** and, where relevant, one or more **flags**.

**Support verdicts:**

| Verdict | Meaning | Severity |
|---|---|---|
| `VERIFIED` | Source exists, is accessible, and supports the claim as stated. | — |
| `PARTIAL` | Source supports a weaker/narrower claim than made; draft over-claims. | Medium |
| `MISMATCH` | Source doesn't support the claim / is about something else. | High |
| `CONTRADICTED` | Source says the opposite of, or undercuts, the claim. | Critical |
| `UNVERIFIABLE (LOCKED)` | Plausibly real and relevant, but full text is paywalled → user retrieval. | Route to user |
| `NOT FOUND` | No evidence the source exists → likely fabricated. | Critical |
| `ORPHAN` | In-text citation with no reference entry (or entry never cited). | High |

**Flags (can attach to any verdict):**

- `MISQUOTE` — direct quote not exact.
- `BAD LOCATOR` — wrong page/paragraph reference.
- `INCOMPLETE ENTRY` — reference-list entry missing required fields.
- `WEAK SOURCE` — Tier 3/4 where a stronger source is expected.
- `UPGRADE AVAILABLE` — a peer-reviewed/authoritative source exists for this claim and should replace the current one.
- `OUT OF WINDOW` — outside the required recency window without justification.
- `PREDATORY` — source appears to be from a predatory or non-indexed venue.
- `UNCITED CLAIM` — factual claim in the draft with no citation at all.

---

# Output Format and Handoff

The run produces **two things**, delivered in chat.

## 1. The audit report

The full, inspectable record. Organised by section, then by claim, so it maps onto the draft the way the user reads it.

For each citation, a record:

```
### [Section] — claim
Claim (as drafted): "..."
Citation: Author (Year), p. X
Reference entry: [complete / incomplete — missing: ...]
Source tier: [1 Peer-reviewed / 2 Authoritative / 3 Reputable secondary / 4 Grey]
Access: [Accessible / Locked / Not found] — [how checked]
Verdict: [VERIFIED / PARTIAL / MISMATCH / CONTRADICTED / UNVERIFIABLE (LOCKED) / NOT FOUND / ORPHAN]
Flags: [MISQUOTE / WEAK SOURCE / UPGRADE AVAILABLE / ...]
What the source actually supports: [for PARTIAL / MISMATCH / CONTRADICTED]
Action for refine: [soften to X / replace with Y / cut / retrieve / add citation / none]
```

End with a **summary table** of every citation and its verdict, and a **counts line** (e.g. "24 citations: 15 VERIFIED, 3 PARTIAL, 1 MISMATCH, 1 NOT FOUND, 3 LOCKED, 1 ORPHAN; 4 additional flags"). Order findings by severity: `NOT FOUND` and `CONTRADICTED` first, then `MISMATCH` and `ORPHAN`, then `PARTIAL` and flags, then the clean `VERIFIED` list last.

## 2. The retrieval requests — a clear, actionable list

Every `UNVERIFIABLE (LOCKED)` source and every locked upgrade candidate, gathered into one prioritised list the user can work straight down: what the source is, what specifically is needed from it, why it matters (which claim depends on it), and how they might get it. This is the one part of the output that asks something of the user directly — make it easy to act on.

## Handoff to refine

State plainly what must happen before the draft is submission-ready, framed as inputs to the `refine` pipeline: claims to soften (PARTIAL), claims to re-source or cut (MISMATCH / CONTRADICTED / NOT FOUND), sources to upgrade (WEAK / UPGRADE AVAILABLE), orphans to reconcile, entries to complete, and sources to retrieve (LOCKED). `refine`'s Stage 2 (refiner) and Stage 4 (reference integrity) are where these get actioned — this audit is the checklist they work from.

---

# Cross-Cutting Principles

- **Verification, not correction.** This skill finds and reports; it does not rewrite claims or swap sources. That is `refine`'s job, done with this audit in hand. The one thing it must never do is "fix" a bad citation by quietly inventing a better-looking one.
- **A locked source is a request, not a failure.** Paywalled ≠ unusable. Route it to the user; never downgrade to a weaker open source by default, and never mark it verified on an abstract.
- **Prefer peer-reviewed, always.** Where a Tier 1 source exists for a claim, a Tier 3/4 source is a flag even if it happens to be accurate. Credibility and substance are graded separately and both reported.
- **Absence of a citation is a finding.** Unsourced factual claims are audited too, not skipped because there's no bracket to check.
- **No fabrication, ever.** Not a source, not a page number, not a "probably says." Where something can't be verified, the honest verdict is LOCKED or NOT FOUND, not a hopeful VERIFIED.
- **Respect copyright while verifying.** Quote only the minimum wording needed to demonstrate a misquote or support a verdict; summarise sources rather than reproducing them.
- **Every verdict is inspectable.** One record per citation, with how it was checked, so the user can audit the audit.

---

# Success Criteria

A successful audit run:

- assigns exactly one support verdict to **every** citation in the draft, plus any flags, each in its own inspectable record;
- catches every fabricated or unlocatable reference (`NOT FOUND`) and every case where the source contradicts or fails to support the claim (`CONTRADICTED` / `MISMATCH`);
- distinguishes claims the source fully supports from claims it only partially supports, recording what the weaker supportable version is;
- verifies direct quotes are exact and locators are correct;
- reconciles in-text citations against the reference list in both directions, and flags incomplete entries;
- grades every source by credibility tier and flags every Tier 3/4 source for which a peer-reviewed or authoritative source should be substituted;
- routes every relevant-but-locked source into a single prioritised retrieval list addressed to the user, without downgrading or fabricating around it;
- produces an audit report and a retrieval list — neither of which alters the draft's wording — and hands a clear action checklist to `refine`;
- invents nothing: no source, locator, quotation, or verdict is asserted beyond what was actually checked.

---

# Scope and Academic Integrity

This skill is a **verification aid**, not a clearance certificate.

- A `VERIFIED` verdict means the source was checked and found to support the claim **at the time of the audit, on the material available** — it does not transfer the author's own obligation to have read and stood behind every source they cite.
- Every `LOCKED` and `NOT FOUND` verdict is a claim the author must resolve personally before submission. A locked source left unretrieved is an unverified source; submitting on it is the author's risk to weigh.
- This skill does not add, write, or launder citations. If a claim has no valid source, the honest outcomes are: find a real one, soften the claim to what a real source supports, or cut it — all of which happen in `refine`, not here.

Institutions differ on permitted AI use and on disclosure. Check the unit's policy and comply with it. The judgment, the sources, and the verification ultimately remain the author's.

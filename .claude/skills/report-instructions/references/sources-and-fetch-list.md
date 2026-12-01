# Sources and the fetch list

Part of the `report-instructions` skill. This file governs which outside sources a report uses, how they are ranked, how recent they must be, and what happens when a source cannot be fetched. It sets rule R35. How a citation is written is in `referencing.md`; what a source must do in the argument (connect and evaluate) is R32 in SKILL.md.

Read this file when planning the outside sources (pipeline step 1), running the exemplar review (step 2), checking sources (cite-audit) and whenever a source cannot be reached.

A worked example is in `references/examples/fetch-list-example.md`.

---

## 1. Core rules (R35)

1. **Choose by rank and fit, not by ease of access.** The best source for a claim is the highest-ranked one that measures what the claim asserts (R03). A source is not chosen because it was the first one that loaded.
2. **Prioritise peer-reviewed and credible sources.** Peer-reviewed research and official reports sit at the top (Section 2). Everything below them is used only for what they cannot supply.
3. **Keep to the age limits.** Prefer sources from the last five years; research and findings may be up to ten years old when nothing newer measures the claim; only base or common knowledge may be older, as a recorded age exception (Section 3). For data, use the latest release.
4. **If a source cannot be fetched, add it to the fetch list and ask the user to fetch it.** Do not replace it with a lower-ranked source and carry on as if nothing happened.
5. **Replace a source only when both Claude and the user cannot obtain it.** The user confirms they cannot (or tells Claude to substitute). Only then is a substitute chosen (Section 5).
6. **Nothing is cited, quoted or evaluated until it has been read** (see Integrity in SKILL.md). A search snippet, abstract or headline is a lead, not a read source.

---

## 2. Source ranks

The ranks decide which source wins when two sources could support the same claim.

| Rank | Type | Typical use |
|---|---|---|
| 1 | **Peer-reviewed research** (journal articles, with the strongest being recent, well-cited and from respected journals) **and official or primary reports** (government, regulator, central bank, statistics office, intergovernmental bodies such as the IMF, World Bank, OECD, and national audit offices; legal texts on government databases; a company's own audited filings and annual reports; the banks' own rate pages) | Rank 1 is one shared rank. Peer-reviewed research carries theory, mechanisms and causal evidence. Official and primary sources carry facts, figures, rules and rates. |
| 2 | **Professional analysis**: Big Four and consultancy reports, broker research, working papers, think tanks, industry bodies, development banks, data providers and datasets | Interpretation, estimates and context, stated as estimates (R04) |
| 3 | **News and aggregators**: quality press, trade press, data websites | A pointer to a rank 1 or 2 source. Cited only when nothing higher exists, and labelled as such. |
| 4 | **Not citable**: blogs, content farms, essay-mill samples, unsourced wikis, AI summaries, forum posts | Used only to find leads. Never cited. |

### 2.1 Set the lean for each assignment

Rank 1 is shared, so the assignment decides which kind of source leads. Choose one lean at planning, state it in the fetch list header, and tell the user in one line.

| Lean | When to use it | Order of fetching and weight |
|---|---|---|
| **Official-led** | Banking, finance, debt, valuation, company analysis, regulation, tax, macroeconomics, public policy: briefs that need current facts, rates, rules and figures | Official and primary sources first (they settle the facts), peer-reviewed research second (theory and mechanisms) |
| **Research-led** | Econometrics, behavioural and organisational theory, marketing theory, HR, literature reviews, any brief that asks for "theory", "evidence from studies" or a minimum number of journal articles | Peer-reviewed research first, official sources second (context and data) |
| **Balanced** | Case analysis, strategy, governance and risk reports that need both theory and current facts | Fetch both together; each claim takes the source type that fits it |

If the brief names a requirement (for example "at least five peer-reviewed articles"), the brief overrides the lean. Within a claim, the claim type decides: a figure, rate, date or legal rule comes from the official source; a mechanism or an effect size comes from research.

Inside rank 1, prefer the more recent, the more directly on topic, and the more rigorous source. Never rank a source higher only because of its type: a weak, old or off-topic journal article does not beat a current official report, and the reverse also holds.

---

## 3. Recency and age limits

Count back from the submission date. For a report due in 2026, the preferred window is 2021 onward and the ceiling is 2016 onward.

| Band | Applies to | Rule |
|---|---|---|
| **Preferred: up to 5 years old** | Every source | Published or last updated within five years. This is always the first choice. |
| **Ceiling: up to 10 years old** | Research and findings: empirical studies, estimated effects, survey and market findings, and any claim that newer evidence could change | Allowed only when no source within five years measures the claim. Say in the text that the evidence is older (for example, "a 2018 study of Vietnamese banks"), and cite newer findings alongside it where they exist. Nothing older than ten years is used as research evidence. |
| **Age exception: any age** | Base or common knowledge: foundational theory, established concepts and definitions, standard models and methods, and seminal works the field still teaches (for example, a founding article on market efficiency or the pecking order) | Recorded in the fetch list as `Age exception: base knowledge, <what>`. Cited for the concept only, never as evidence about current conditions. |

**Data and rules** are always the latest release (a data series) or the current consolidated version (a law in force), whatever the original date.

**Handling the limits.**
- A source that breaks the limits is not chosen. This is a selection decision made at planning, so it is not the "substitute" case in Section 5.
- If no source within ten years measures a claim, say so in the report and write the claim at the strength the evidence supports (R03, R05). Tell the user. This is not an age exception.
- If the brief or the course requires a specific older source, the brief wins. Record `Age exception: required by brief`.
- Where base knowledge is paired with a claim about current conditions, add a current source for that claim.

---

## 4. Fetch protocol

1. **Look in the available places first:** the course files and readings, the user's uploads, then web search and fetch tools.
2. **If the source cannot be fetched** (host unreachable, paywall, login, blocked network, scanned PDF without a text layer, truncated file):
   - do not replace it;
   - add it to the fetch list with its rank, URL, save-as name and what it settles (Section 6), status `TO FETCH`;
   - tell the user which items to fetch and where to save them;
   - carry on with the parts of the work that do not depend on it, and mark the dependent claims `[EVIDENCE NEEDED: what and why]` or `[SOURCE NOT READ: evaluation pending]`.
3. **When the user uploads a file,** read it in full, update the status to `RECEIVED` then `READ`, and record the findings in the notes and the assumptions or evidence sheet. For a scanned PDF, read page by page only for the pages needed.
4. **Never complete missing details from memory.** An unconfirmed DOI, year, page or author is written "to be confirmed on retrieval" in the fetch list and marked for the user in the draft (see Integrity in SKILL.md).
5. **Update the list at every stage.** Planning creates it; the exemplar review adds exemplars; cite-audit adds anything newly needed; refine checks that every cited source is `READ`.

---

## 5. When a substitute is allowed

A source may be replaced only when **both** conditions hold:
- Claude has tried and cannot fetch it; and
- the user has tried and cannot fetch it, or says to substitute.

Then:
1. Choose the closest substitute at the **same rank** and on the same claim first. Move down a rank only if no same-rank source exists.
2. Check the substitute against the age limits (Section 3) and the fit rule (R03).
3. Record the change in the fetch list under "Replaced or unreachable": the original, the substitute, the reason, and any change of rank or age.
4. Tell the user in the next reply, naming any claim that is now supported by a lower-ranked or older source, and say so in the report where the weaker source affects the strength of the claim (R23).

The user may also opt out of a source or a whole priority group (for example, "skip professional estimates"). Record `OPTED OUT` with the date and state the consequence (for example, a value stays a stated placeholder).

---

## 6. Fetch list format

One file per assignment, kept with the evidence (for example `FETCH_LIST.md`, with files saved to `evidence/sources/`). If the session has no file system, give the list in the chat in the same format.

**Header (always first):**
- Title and date prepared.
- The assignment in a few words and the **lean** chosen (Section 2.1), with one line saying why.
- Which hosts or sources this session could not reach, and that the user fetches each item and saves it under the given file name.
- The rank table (Section 2) as it applies to this assignment, and the age limits with the two cut-off years (preferred and ceiling).
- A reminder that nothing is cited or evaluated until read in full.

**Body.** Group items in priority groups (A, B, C, and so on), ordered by how much of the answer depends on them and by the lean. Each group has a one-line status (for example "RECEIVED 13 Nov 2026" or "TO FETCH") and a table:

| # | Item | URL or where to find it | Save as | What it settles or is used for |
|---|---|---|---|---|

- `#` is a stable ID (A1, B2, C3) that never changes, so notes and the draft can point to it.
- `Item` gives author, year, title and publisher or journal. Leave unconfirmed details as "to be confirmed on retrieval".
- `Save as` follows `evidence/sources/<ID>_<short-name>.<ext>`.
- `What it settles` names the claim, number or section the source supports, and its rank.
- Add `Age exception: base knowledge, <what>` (or `required by brief`) for a source older than the ceiling. For research between five and ten years old, add `Age: <year>; no source within five years measures <claim>`.

**Status words:** `TO FETCH`, `RECEIVED`, `READ` (findings recorded in a named file), `UNREACHABLE` (both Claude and the user failed), `REPLACED` (see Section 5), `OPTED OUT`, `NOT NEEDED`.

**Closing sections:** "Already retrieved" (data or files obtained by other routes, with the cross-check they need) and "Replaced or unreachable" (Section 5 records).

**Exemplars (R31)** go in their own priority group and are marked "structure only, not evidence". If one is also used as evidence, it moves into the evidence groups and is cited.

---

## 7. Blank template

```
# Fetch list: sources to retrieve

Prepared <date>. Assignment: <short description>.
Lean: <official-led | research-led | balanced>, because <one line>.
This session cannot reach: <hosts>. The student fetches each item and saves it under
`evidence/sources/` with the file name given. Claude reads it and updates the notes.
Nothing is cited or evaluated until it has been read in full.

Ranks: 1 = peer-reviewed research and official/primary reports (shared) | 2 = professional
analysis | 3 = news and aggregators (pointer only) | 4 = not citable.
Age limits: preferred <year> or later (5 years); research ceiling <year> (10 years, only when nothing newer measures the claim); base-knowledge exceptions recorded per item.

## Priority A: <group name> (rank <n>): <STATUS>

| # | Item | URL or where to find it | Save as | What it settles |
|---|---|---|---|---|
| A1 | | | `evidence/sources/A1_<name>.pdf` | |

## Already retrieved
## Replaced or unreachable
```

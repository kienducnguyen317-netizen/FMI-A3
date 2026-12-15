# draft/: versions, audits and refine cycles

Every draft and every refine step is saved here, so each change can be traced, compared with the previous version and undone.

## How the folder works

- **A new version is made only for a big change:** the first draft, a trim, applying a critique, a major restructure of the body or appendices, or a change of similar scale. It is saved as `{{ASSIGNMENT}}_draft_vN.md`, with a banner line under the title: `**DRAFT vN (what changed). NOT FOR SUBMISSION**`.
- **Small changes go into the latest version:** wording, typos, single-figure or citation fixes. Note each round in one line in the notes and commit it, so git keeps the earlier text. Earlier versions are never edited. (If the repository keeps a separate working copy that the build reads, it always equals the latest version minus the banner.)
- **Every refine step leaves a record** that names the version it read and the version it produced.
- **`{{ASSIGNMENT}}_notes.md` is the running note between versions.** Its "Current state" block stays true; each new version adds a section.
- **Commit at the end of every stage** with the file names in the message, so `git log draft/` reads as the history.

## File names

| Pattern | What it is | Written by |
|---|---|---|
| `{{ASSIGNMENT}}_draft_vN.md` | Full report at version N (takes small edits while it is the latest) | first-draft, refine Stage 2, trims, major restructures |
| `{{ASSIGNMENT}}_trimming_guide.md` | Ranked list of the points that must survive the trim to the word limit | first-draft and every refine step; read by the word-count optimiser |
| `{{ASSIGNMENT}}_notes.md` | Running note: current state, then a section per version (what changed from the previous version, word count by section, where the locked answers sit, corrections, open items carried forward) | every stage |
| `{{ASSIGNMENT}}_cite_audit_vN.md` | Cite-audit of draft vN: one verdict per citation, retrieval list, handoff to refine | cite-audit |
| `{{ASSIGNMENT}}_refine_cN_critique.md` | Refine Phase A, cycle N, Stage 1: critique with item IDs | refine critic |
| `{{ASSIGNMENT}}_refine_cN_stage2.md` | Stage 2 record for cycle N: each critique item and its outcome (applied, declined, deferred), with the version produced | refine refiner |
| `{{ASSIGNMENT}}_refine_vN_trim.md` | Phase B trim record: words before and after by section, what was cut or moved to an appendix, the R33 compression check | word-count optimiser |
| `{{ASSIGNMENT}}_refine_phaseB_stage3_4.md` | Phase B compliance check before the Word build | refine Stage 4 |
| `{{ASSIGNMENT}}_humanize_vN.md` | Voice pass on vN, only if the author asks for it by name | humanize |

## Version log

| Version | Date | Stage | Counted words | Record |
|---|---|---|---|---|

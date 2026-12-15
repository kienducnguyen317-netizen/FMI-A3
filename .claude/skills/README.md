# Bundled Claude skills (copied 1 December 2026)

Nguyen Duc Kien's own report skills, copied from his claude.ai account so that every team member's Claude Code session in this repository loads the same rules. Claude Code reads project skills from `.claude/skills/<name>/SKILL.md`.

| Skill | Use in ASM3 |
|---|---|
| report-instructions | Load at every report stage: writing method, RMIT layout, RMIT Harvard, source ranking and fetch list (v1.9.2, copied 13 December 2026: R36 to R39 from the ASM1 marking; optional extras move whole to an appendix instead of being cut) |
| report-planner | Stage 1: requirement checklist, answer sheet, outline, word budget (done; see `docs/ASM3_report_plan.md`) |
| first-draft | Stage 3: full draft from the plan |
| cite-audit | Stage 4: check every source and citation (verifies only; fixes go to refine) |
| refine | Stage 5: Phase A critique loop, Phase B trim and compliance check, build |
| report-to-presentation | Only if a presentation is needed |
| fx-ta-analysis | Trading: card check, zones from FRED and TradingView, trade plan and risk check, position review (master copy in `trading/skill/`) |
| humanize | Only when asked by name; never chained automatically |
| assignment-repo-package | How this repository was built (scaffold, tools); version of 15 Dec 2026 adds the ranked trimming guide (`docs/ASM3_trimming_guide.md`) |
| course-notebook | How `brief/BAFI3182_notebook` and the expectations brief were built |
| assignment-audit | How the personal writing method was derived |

**Rules**
- These are read-only copies. Change a personal skill in the claude.ai account, then copy it here again in one commit. Exception: `fx-ta-analysis` is the team's own skill; its master copy is `trading/skill/fx-ta-analysis/SKILL.md`: edit that file and copy it here in the same commit.
- Anyone running a Claude session here should still say which member they are (see `docs/TEAM_SYNC.md`).
- Anthropic's built-in skills (docx, pdf, xlsx, pptx and others) are not copied: every Claude session has them already.
- The skills carry the author's personal method (built from his own marked work). The team may use them for this report; ask before reusing them elsewhere.

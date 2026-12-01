# ai-evidence/ (only when the brief requires AI use)

The AI interactions are evidence the **author** produces, in tools the author uses. Claude (including Claude Code working in this repository) never generates, paraphrases, tidies or "reconstructs" a prompt, transcript, screenshot, date, output or reflection experience. It may structure, compare and check what the author supplies, and it marks gaps `[EVIDENCE NEEDED]`.

| File or folder | Content |
|---|---|
| `prompts/` | One file per prompt version (`tool1-v1.md`, `tool1-v2.md`, `tool2-v1.md` …) from `prompts/_template.md` |
| `transcripts/` | The full chat for each tool, pasted unedited, from `transcripts/_template.md` |
| `screenshots/` | PNG screenshots named `tool1-01.png` …, with the date visible where the tool shows it |
| `comparison.md` | The tools' outputs side by side, figures exactly as stated |
| `validation-log.md` | Each AI claim checked against theory, data or a source: held, wrong or unverifiable |
| `reflection-notes.md` | The author's own notes, written as things happen; any reflection section is drafted only from these |

**Declare Claude's own use.** Claude Code is an AI tool used on the assignment. The AI-use statement must name it and every purpose it served (planning, data scripts, drafting support, checking), and the author confirms the unit permits it.

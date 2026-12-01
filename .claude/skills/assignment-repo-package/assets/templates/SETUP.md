# Running {{ASSIGNMENT}} in Claude Code cloud sessions

## One-time setup
1. **Add your files.** Put the brief, rubric and any addenda in `brief/`; data, templates and screenshots in `data/`.
2. **Create a private GitHub repository** (course files and drafts must not be public). Do not add a README.
3. **Upload this folder's contents** (CLAUDE.md, SETUP.md, STATUS.md and the folders) and commit.
4. **Check the dot-folders after uploading.** GitHub's web upload can silently drop folders and files whose names start with a dot. Confirm that `.gitignore` (and `.claude/`, if the repository carries its own skills or commands) are in the repository; if not, upload them separately or push from a session.
5. **Connect GitHub to Claude** at claude.ai/code and authorise the Claude GitHub App for the repository.
6. **Check your skills.** In a new session type `/` and confirm report-instructions, report-planner, first-draft, cite-audit and refine are listed.
7. **Set up the cloud environment's network access.** The Default environment blocks most sites. Ask the first session to create a personal environment for this repository that allows the official sites the assignment needs (for example the central bank, statistics office, regulator and journal hosts). Record below which hosts work and which fail, so no session wastes time on them.

## Network access (fill after the first session)

| Host | Status | Used for |
|---|---|---|
| | works / times out / refuses automated requests (403) / login | |

Some hosts will still fail inside an allowed environment: many data portals time out for cloud IP addresses, and many publishers and intergovernmental sites refuse automated requests. Those items go on `docs/fetch_list.md` for you to download; they are never replaced by a weaker source.

## One session per stage
Open claude.ai/code, select the repository, and start a new session for each stage in `docs/WORKFLOW.md`. Every session reads CLAUDE.md, STATUS.md and `draft/{{ASSIGNMENT}}_notes.md` first, so each stage starts from the same rules and numbers. A long session works too, as long as each stage ends with a commit.

## Getting the files out
At the end of a stage, open the repository on github.com, switch to the session's branch and download from `output/`, or ask the session to send the files.

## Keeping things consistent
- Start a fresh session per stage; review each draft yourself before the next stage.
- The final report must be your own work, and the cover page must declare the AI use accurately, including Claude Code.

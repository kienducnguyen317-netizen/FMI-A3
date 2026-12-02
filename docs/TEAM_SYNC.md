# Working as a team of four (with Claude sessions)

## What "sync" means here
Git does not sync live. Work reaches everyone through **main** on GitHub: each person (or Claude session) works on a branch, pushes it, and merges to main through a pull request; everyone then pulls main. Claude cloud sessions follow the same path: a session works on its own branch, pushes at the end of each stage, and sees only what has been merged to main (or what its branch contains). Two rules make this reliable: **one writer per file**, and **pull main before you start**.

## One-time set-up (on GitHub, by the integrator)
1. Create one private repository and upload this folder (check `.gitignore` and `.gitattributes` are present; the web upload can drop dot-files).
2. Settings, Collaborators: add the other three members.
3. Settings, Branches: protect `main` (require a pull request; no force pushes). One person, the **integrator**, merges.
4. Each member connects GitHub to Claude at claude.ai/code and authorises the repository, so each can start their own sessions.

## Branches
| Branch | Who | Lifetime |
|---|---|---|
| `main` | Integrator merges pull requests | Always the agreed state |
| `kien/trading`, `tung/trading`, `nam/trading`, `phuong/trading` | One member each (created 2 December) | Long-lived: pull main into it every day; pull request into main at least daily and after every class |
| `<name>/<topic>` (optional, for a side task) | One member | Merge the same day |
| `claude/...` (created by a Claude session) | The member who started the session | Open a pull request at the end of the stage; the member who ran it checks it before merging |

Trading window (2 to 8 December, ending with our Week 7 class): merge each member's trade log to main at least once a day and at the end of every class.

## Who writes which file (one writer per file)
| File or folder | Writer | Others |
|---|---|---|
| `trade-log/<initials>.csv` | That member, append only | Read |
| `draft/inputs/<initials>_<section>.md` | That member | Read |
| `trading/analysis/ta_log_<initials>.csv`, `trading/analysis/ta/` reports | That member, append only | Read |
| `cards/<initials>_<PAIR>.md` | That member (owner of the pair); append-only change log | Read. ASM2 files are not stored here: each member's ASM2 stays in their own repository |
| `draft/ASM3_draft_vN.md`, `STATUS.md`, `CLAUDE.md`, `docs/ASM3_report_plan.md` | Integrator (or the Claude session the integrator runs) | Propose changes in a pull request comment |
| `docs/decisions_log.md` | Anyone adds rows at the end through a pull request; a team decision needs a line saying who agreed | |
| `docs/fetch_list.md`, `sources/` | Anyone; name files by fetch-list row (for example `r12_goldman.pdf`) so names never clash | |
| `data/` (exports) | Integrator, once, when trading ends: one account means one export set | Screenshots: anyone, named `<initials>_<yyyymmdd_hhmm>_<what>.png` |
| `docs/ai_use_ledger.md` | Anyone adds a row for each AI use | |

Trade logs are separate files per member and `.gitattributes` sets a union merge for them, so two members logging on different branches do not conflict.

## Daily routine (terminal or GitHub Desktop)
```
git checkout main && git pull
git checkout kien/trading         # your branch (already created); then: git pull origin main
# ...edit your own files...
git add -A && git commit -m "kn: trades 2 Dec"
git push                          # then open a pull request kien/trading -> main on GitHub
```
If a merge shows a conflict, do not force-push. Keep both versions, tell the integrator, and resolve in the pull request.

## Working with Claude sessions
- Start each session with: "Read CLAUDE.md and STATUS.md. Fetch and merge origin/main first. I am member <initials>."
- Give Claude only your own data to log. It never creates or edits a trade-log line from memory and never touches another member's files.
- Do not run two Claude sessions on the same file at once. The integrator runs the draft stages (first-draft, cite-audit, refine); members run research and logging sessions on their own files.
- End the session with "Commit and push, and tell me the branch name", then open the pull request.
- Claude sessions read the repository as pushed, so work that is not pushed is invisible to teammates and to their sessions.

## The one shared account
The team uses one platform account, so trades from all four members land in one history. Before placing an order, post in the team chat which pair and thesis you are trading, so orders do not conflict (FAQ Q7), then log it in your own file immediately after the fill.

## What this cannot do
It cannot update anyone's branch automatically, and it cannot stop two people trading at once on the account. Those are habits: pull before you start, merge daily, and say what you are trading.

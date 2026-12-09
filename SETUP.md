# Running ASM3 in Claude Code cloud sessions

## One-time setup
1. **Add your files.** The brief, rubric, trading case and course notes are already in `brief/`. Add the platform exports (Trade Notes, Transaction history) and screenshots to `data/` when trading ends.
2. **Create a private GitHub repository** (course files and drafts must not be public). Do not add a README.
3. **Upload this folder's contents** (CLAUDE.md, SETUP.md, STATUS.md and the folders) and commit.
4. **Check the dot-folders after uploading.** GitHub's web upload can silently drop folders and files whose names start with a dot. Confirm that `.gitignore` (and `.claude/`, if the repository carries its own skills or commands) are in the repository; if not, upload them separately or push from a session.
5. **Connect GitHub to Claude** at claude.ai/code and authorise the Claude GitHub App for the repository.
6. **Check your skills.** The skills are bundled in `.claude/skills/`. In a new session type `/` and confirm report-instructions, report-planner, first-draft, cite-audit, refine and fx-ta-analysis are listed.
7. **Set up the cloud environment's network access.** The Default environment blocks most sites. Ask the first session to create a personal environment for this repository that allows the official sites the assignment needs (for example the central bank, statistics office, regulator and journal hosts). Record below which hosts work and which fail, so no session wastes time on them.
8. **Set up the trading tools on your own laptop** (R, RStudio, the zone finder app, TradingView, a free Alpha Vantage key from https://www.alphavantage.co/support/#api-key kept outside the repository): team plan Appendix D.1. Clone the repository with GitHub Desktop rather than downloading a ZIP, so files you save reach GitHub.

## Network access (fill after the first session)

| Host | Status | Used for |
|---|---|---|
| www.federalreserve.gov, www.bls.gov | Blocked (CONNECT 403) from the setup workspace, 1 Dec 2026; retest in the repository's own environment | FOMC calendar and statements; US employment report and CPI release schedule |
| www.ecb.europa.eu, www.bankofengland.co.uk, www.rba.gov.au | Blocked (CONNECT 403) from the setup workspace, 1 Dec 2026; retest | ECB, BoE and RBA meeting calendars and decisions |
| www.boj.or.jp | Blocked (CONNECT 403) from the setup workspace, 1 Dec 2026; retest | BoJ meeting schedule, FX list, policy statements |
| www.pbc.gov.cn, www.chinamoney.com.cn | Blocked (CONNECT 403) from the setup workspace, 1 Dec 2026; retest (likely to time out or refuse even when allowed) | PBoC statements, CNY central parity (fixing) |
| www.bis.org, www.imf.org, www.nber.org | Blocked (CONNECT 403) from the setup workspace, 1 Dec 2026; retest (intergovernmental sites often refuse automated requests) | BIS Triennial Survey, outlooks, Rey (2015) working paper |
| fred.stlouisfed.org | Works from the personal environment FMI-A3 (created 9 Dec 2026; also allows www.federalreserve.gov); blocked from the Default environment; works from members' laptops (the zone finder app's FRED button) | Daily H.10 exchange rates for the zone tools and the report's rate figures |
| edu.stocktrak.com | Blocked from the setup workspace; needs a login in any case | RMIT Vietnam Global Financial Markets Platform: the author exports Trade Notes and Transaction history by hand |

Some hosts will still fail inside an allowed environment: many data portals time out for cloud IP addresses, and many publishers and intergovernmental sites refuse automated requests. Those items go on `docs/fetch_list.md` for you to download; they are never replaced by a weaker source.

**Hosts to allow in the personal environment:** fred.stlouisfed.org, federalreserve.gov, bls.gov, ecb.europa.eu, bankofengland.co.uk, rba.gov.au, boj.or.jp, pbc.gov.cn, chinamoney.com.cn, bis.org, imf.org, nber.org, plus news and rates sources the team names (for example Reuters or investing/market calendars, if the lecturer accepts them as credible). WebSearch and WebFetch can still reach public pages when the shell cannot.

**Trading data never comes from a website.** The Trade Notes and Transaction history are exported by the team from the platform (Excel) and uploaded to `data/` untouched. Screenshots of the platform go in `data/screenshots/` with the date and time visible.

## One session per stage
Open claude.ai/code, select the repository, and start a new session for each stage in `docs/WORKFLOW.md`. Every session reads CLAUDE.md, STATUS.md and `draft/ASM3_notes.md` first, so each stage starts from the same rules and numbers. A long session works too, as long as each stage ends with a commit.

## Getting the files out
At the end of a stage, open the repository on github.com, switch to the session's branch and download from `output/`, or ask the session to send the files.

## Keeping things consistent
- Start a fresh session per stage; review each draft yourself before the next stage.
- The final report must be your own work, and the cover page must declare the AI use accurately, including Claude Code.

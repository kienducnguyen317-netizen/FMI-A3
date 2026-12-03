# Daily forecast reviews

One file per review: `ASM3_daily_review_<yyyymmdd>.md` (a second review the same day: `ASM3_daily_review_<yyyymmdd>_<hhmm>.md`). Written each morning before 08:30 ICT by the reviewer for the group (KN), with the prompt at the top of `docs/ASM3_pair_outlook_20261202.md`. A file is never edited after it is pushed: a later view is a new file. The latest file's verdicts override the outlook's table until a new outlook is written.

Each file contains:
1. Header: date and time (ICT), reviewer, inputs used (fixing and estimate, releases against consensus, headlines, prices with their source and time).
2. Per-pair table: pair; forecast status (Holds / Weakened / Invalidated); reason with a dated source; nearest trigger and how close it is; verdict and the app option (step 4); what the team holds in it (from `trading/trade-log/`).
3. Today's events (ICT) with consensus.
4. Required purchases still missing (log checker).
5. Which option to select in the app (step 4): a table with columns App pair, Verdict today, Select (the exact wording of the app option).
6. Forecast cards for today: one short card per pair (verdict and confidence, direction, drivers, window range and 3-month level, what would prove it wrong, catalysts with ICT times, team holdings), written so a member can paste it as the forecast item of the trade prompt.
7. Five-line summary for the team chat.

Anything unverified is marked; no figure is invented. If a verdict changes, each member adds a dated line to their own card's change log before trading on it.

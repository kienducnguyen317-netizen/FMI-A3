# Trade log (the team's running record of every transaction)

One CSV per member: copy `_template.csv` to `trading/trade-log/<initials>.csv` (for example `trading/trade-log/kn.csv`) and add one line per transaction **at the time of trading**. Only you edit your file. Lines are appended, never rewritten, so merges between members do not conflict (`.gitattributes` also sets a union merge).

The platform's Trade Notes and Transaction history exports are the authority for fills, prices, fees and P&L. This log holds the reasoning the report needs (macro driver, ASM2 link, trigger, stop, target) and lets the team check the rules while trading. At the end, the log is reconciled line by line against the exports.

| Column | Meaning |
|---|---|
| id | Your initials and a sequence number, unique across the team (for example KN-001) |
| date_ict, time_ict | Date (YYYY-MM-DD) and time of the fill in Vietnam time |
| member | Who placed the order on the shared account |
| tag | PRIMARY (case 5: EUR reserve of at least USD 250,000, CNY 1,000,000, JPY 50,000,000) or SPEC (speculative) |
| thesis | SPEC only: the thesis label (T1, T2, T3) the order belongs to |
| pair, side | For example USD/JPY, and BUY or SELL (no SHORT or COVER: buy and sell only, decision of 2 December 2026). **The side refers to `deal_ccy`**: `BUY` with `deal_ccy` JPY means you bought yen (sold USD). The app's Positions tab reads it this way |
| deal_ccy, amount | The currency the deal limit applies to and the deal amount in that currency. StockTrak's yuan is CNH: write CNH (or CNY); the checker counts both towards the CNY 1,000,000 payment and the CNY deal limits |
| price | Executed price (not the on-screen estimate) |
| usd_value | USD value of the ticket as shown by the platform |
| fee_usd | Commission charged |
| asm2_link | Which ASM2 section and conclusion the trade rests on (SPEC: required) |
| macro_driver | The macro driver (PRIMARY: the reason for the timing) |
| trigger_source | Dated trigger and its source (SPEC: required) |
| expectation_priced | What the market already priced at entry (SPEC: required) |
| stop, target | Exit levels (SPEC: required) |
| size_pct_account | Share of the USD 5,000,000 account |
| technical_zone | The buy or sell zone, the tools that agree (S/R, Fibonacci, EMA), ATR and the chart screenshot file (SPEC: expected; see team plan section 6.5) |
| status | OPEN or CLOSED |
| closes_id | The id of the trade this order closes, if any |
| platform_ref | The platform's confirmation or order number |
| note | Anything else, including an adjustment and its reason |

## Platform trade note
Every transaction (PRIMARY, SPEC entry, and every close) also gets a trade note on the platform at the time of trading: the Trade Notes export is one of the three submitted files. Use the format in `trading/skill/fx-ta-analysis/SKILL.md` (Trade note); the log row and the note must say the same thing.

## Check the log

```
python3 output/tools/tradelog_check.py
```

It reports required fields, deal limits, duplicate ids, the speculative count (and how many are opening orders), the primary task progress (EUR reserve of at least 5% of the account, CNY 1,000,000, JPY 50,000,000) and fees by member. It checks and counts only what you entered.

Rules: never log a trade you did not make; never back-fill a rationale after seeing the result (record the adjustment as a new line with its date and reason); Claude never creates or edits a log line from memory.

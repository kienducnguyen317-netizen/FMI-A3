# Trade reviews: <initials> (<full name>)

Copy this file to `trading/analysis/<initials>_trade_reviews.md` (for example `kn_trade_reviews.md`). One writer per file.

**What goes here.** Every trade placed (PRIMARY or SPEC, entries and exits) gets an entry. A decision **not** to trade gets an entry only when it matters: a planned trade or required purchase you chose to delay, a chase you avoided, a position held or skipped around a release (payrolls, the RBA), or a forecast that was weakened or invalidated. Routine Wait verdicts need no entry here, because every verdict, Wait included, is already recorded as one row in `ta_log_<initials>.csv` by the skill. Entries are written at the time and never edited afterwards; a later view is a new dated entry. Newest entry at the bottom.

Fills come from the platform (confirmation or export); levels come from the zone report named in the entry. Never fill a field from memory: leave it as `n/a` or `[to confirm]`.

---

## <yyyy-mm-dd hh:mm ICT>: <PAIR> <decision> (<tag: PRIMARY / SPEC / NO TRADE>)

| Field | Entry |
|---|---|
| Decision | Enter / Wait / Skip / Stay out / Close / Take profit / Trim / Move stop / Add / Hold |
| Action taken | What was placed on StockTrak (side, currency, amount, fill, time, order number, trade-log id), or **No trade** |
| Purpose | Required purchase (EUR reserve / CNY supplier / JPY lease) / speculative / review of an open position |
| Forecast (card or pair note) | Card ID or outlook verdict, and whether it still holds (Holds / Weakened / Invalidated) |
| Price used | Current price, source and time (StockTrak quote, app step 5 live rate, TradingView) |
| Zone and tools | Zone low to high; tools that agree (Fibonacci, old turning point, EMA); trend (EMA20 against EMA50) |
| Levels | Entry / stop / target; reward to risk; risk in USD |
| Checks | Confluence (yes/no); reward to risk at least 1.5 (yes/no); RSI(14) value and stretched (yes/no); release within 30 minutes (yes/no) |
| Zone report | `trading/analysis/ta/<initials>_<PAIR>_<yyyymmdd_hhmm>.md` |
| Screenshot | `data/screenshots/<initials>_<yyyymmdd_hhmm>_<pair>.png` |

**Why this decision.** Two to four sentences: the macro reason (the forecast's driver), what the zone and checks showed, and why that led to this action or to no action. For no trade, say what would have to happen to trade (for example: "price back inside 6.6728 to 6.6881", "after payrolls if below 50K").

**Departure from the plan (if any).** What differed from the team plan or the card (size, timing, a ticket bought early or late) and its cost or benefit in USD where it can be computed.

**Next check.** When and what to look at next (the next fixing, a release, a price level), and who watches it.

---

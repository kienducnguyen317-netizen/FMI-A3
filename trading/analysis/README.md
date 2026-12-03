# Analysis records

- `ta/`: zone reports from the app or `fx_ta.py` (`<initials>_<PAIR>_<yyyymmdd_hhmm>.md/.json/.png`, initials first so members never write the same file). One report per decision is enough; it backs the `technical_zone` field of a trade-log row.
- `<initials>_trade_reviews.md`: dated assessments of a member's own decisions (template: `_trade_reviews_template.md`): every trade placed, plus no-trade decisions that matter (a delayed purchase, an avoided chase, a release held or skipped, a forecast weakened). One writer per file, new dated entry for a later view.
- Routine Wait verdicts are recorded only as `ta_log` rows (below), so every verdict leaves a trace without a written review.
- `ta_log_<initials>.csv`: one row per pair reviewed (append only, one writer per file), written by the `fx-ta-analysis` skill or by hand. Columns: `date_ict,time_ict,member,pair,card_id,view,data_file,last_bar,last_close,trend,atr14,rsi14,zone_low,zone_high,tools,entry,stop,target,rr,verdict,report_file,note`
- `daily/ASM3_trading_day_<yyyymmdd>.md`: the end-of-day digest, built by `python3 output/tools/daily_digest.py <yyyy-mm-dd>`: every trade, zone report, verdict, forecast review, trade-review entry (including important non-trade decisions), decision-log row and the team review for that day, each with its source file. Generated: rerun the script, never edit it.

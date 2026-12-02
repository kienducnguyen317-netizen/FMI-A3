# Analysis records

- `ta/`: zone reports from the app or `fx_ta.py` (`<initials>_<PAIR>_<yyyymmdd_hhmm>.md/.json/.png`, initials first so members never write the same file). One report per decision is enough; it backs the `technical_zone` field of a trade-log row.
- `<initials>_trade_reviews.md`: dated assessments of a member's own trades (entry quality, why PRIMARY or SPEC, departures from the plan), one writer per file, new dated entry for a later view.
- `ta_log_<initials>.csv`: one row per pair reviewed (append only, one writer per file), written by the `fx-ta-analysis` skill or by hand. Columns: `date_ict,time_ict,member,pair,card_id,view,data_file,last_bar,last_close,trend,atr14,rsi14,zone_low,zone_high,tools,entry,stop,target,rr,verdict,report_file,note`

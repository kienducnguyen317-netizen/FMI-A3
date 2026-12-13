# Price exports for the zone finder

Free sources: FRED (links in `trading/README.md`) and Alpha Vantage FX_DAILY (app step 3 or `fx_ta.py --recent`, saved as `<PAIR>_AV-FX_DAILY_daily_<yyyymmdd>.csv`: the last 100 daily bars, zones only, not cited).
Raw CSV exports, untouched once saved. Name: `<PAIR>_<daily|4h>_<yyyymmdd>.csv` and add one line to this table: file, source (TradingView, Investing.com, platform), exported by, date and time (ICT).

| File | Source | Exported by | When (ICT) |
|---|---|---|---|
| USDCNY_FRED-DEXCHUS_daily_20261123.csv | FRED series DEXCHUS (Federal Reserve H.10, noon buying rates in New York; close only, blank rows are US holidays) | Nguyen Duc Kien (uploaded 1 Dec 2026) | 1 Dec 2026, 17:38; last value 23 Nov 2026 |
| USDJPY_FRED-DEXJPUS_daily_20261213.csv | FRED series DEXJPUS (Federal Reserve H.10; close only), saved by the zone app | Claude Code session for Nguyen Duc Kien (app run for the Appendix H screenshots, after the window) | 13 Dec 2026, about 10:28; last value 4 Dec 2026 |
| USDJPY_AV-FX_DAILY_daily_20261213.csv | Alpha Vantage FX_DAILY, last 100 daily bars (open, high, low, close), saved by the zone app; zones only, never evidence | Claude Code session for Nguyen Duc Kien (same run) | 13 Dec 2026, about 10:28; last bar 11 Dec 2026 |

# Price exports for the zone finder

Free sources: FRED (links in `trading/README.md`) and Alpha Vantage FX_DAILY (app step 1b or `fx_ta.py --recent`, saved as `<PAIR>_AV-FX_DAILY_daily_<yyyymmdd>.csv`: the last 100 daily bars, zones only, not cited).
Raw CSV exports, untouched once saved. Name: `<PAIR>_<daily|4h>_<yyyymmdd>.csv` and add one line to this table: file, source (TradingView, Investing.com, platform), exported by, date and time (ICT).

| File | Source | Exported by | When (ICT) |
|---|---|---|---|
| USDCNY_FRED-DEXCHUS_daily_20261123.csv | FRED series DEXCHUS (Federal Reserve H.10, noon buying rates in New York; close only, blank rows are US holidays) | Nguyen Duc Kien (uploaded 1 Dec 2026) | 1 Dec 2026, 17:38; last value 23 Nov 2026 |

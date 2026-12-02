# fx_ta.py: zone report from the command line

Python twin of the RStudio app (`trading/app/`), for Claude sessions and anyone without R. Same rules, same numbers (checked by `trading/app/tests_parity.R`).

```
python3 trading/fx_ta/fx_ta.py --csv trading/charts/USDJPY_daily_20261202.csv --pair USDJPY --view foreign_up --out trading/analysis/ta --png
```
`--view foreign_up` means the non-USD currency strengthens (EUR/USD up, or USD/JPY down). Options: `--recent` (fill FRED's gap with Alpha Vantage FX_DAILY bars; keys from `ALPHAVANTAGE_API_KEY`, `~/.alphavantage_key` (one per line) or `--av-key k1,k2`, the next used when one reaches its limit; for example `--fred --recent`), `--recent-csv <file>` (merge a saved Alpha Vantage file), `--entry`, `--price` (today's price), `--live` (the live Alpha Vantage rate as today's price), `--closes "2026-11-24 6.6600;2026-11-25 6.6550"` (the daily closes after FRED's last date: FRED updates on Mondays with about a week's lag; CNH/USD prices are flipped), `--fixing` (USD/CNY), `--k`, `--lookback`, `--json`. Output: a Markdown report, JSON and a chart PNG named `<PAIR>_<yyyymmdd_hhmm>`.

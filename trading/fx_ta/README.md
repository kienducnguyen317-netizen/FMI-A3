# fx_ta.py: zone report from the command line

Python twin of the RStudio app (`trading/app/`), for Claude sessions and anyone without R. Same rules, same numbers (checked by `trading/app/tests_parity.R`).

```
python3 trading/fx_ta/fx_ta.py --csv trading/charts/USDJPY_daily_20261202.csv --pair USDJPY --view foreign_up --out trading/analysis/ta --png
```
`--view foreign_up` means the non-USD currency strengthens (EUR/USD up, or USD/JPY down). Options: `--entry`, `--fixing` (USD/CNY), `--k`, `--lookback`, `--json`. Output: a Markdown report, JSON and a chart PNG named `<PAIR>_<yyyymmdd_hhmm>`.

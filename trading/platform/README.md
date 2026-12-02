# Platform fills (transcribed)

`transaction_history.csv` holds every fill exactly as the StockTrak **Transaction History screen** shows it, one row per trade, transcribed from a dated screenshot in `data/screenshots/` (named in `source`). Append only; never edit a row (a correction is a new row with a note in `source`).

Why the screen and not the Excel export: the export rounds prices (the 1 Dec export gives EUR/USD 1.0853 for a 1.08527 fill), and the screen shows the price to 5 decimals and the exact USD amount. The Excel exports are still submitted (missing either costs 20%) and are kept unchanged in `data/exports/`.

- `trade_date_ny`: as shown on the platform, **New York time** (US Eastern). `output/tools/team_log.py` converts it to ICT (Asia/Ho_Chi_Minh; +12 h while New York is on standard time).
- `price_paid`: as shown (5 decimals). For JPY/USD the screen rounds to 0.00620, so the exact rate is |amount| / qty, which the script computes.
- `amount`: USD, before the commission (USD 10 per trade, shown separately).

# Trading toolkit (ASM3)

Everything the team uses to analyse and place trades, in one folder. Step-by-step guide: team plan Appendix D (`docs/ASM2_ASM3_team_plan.docx`).

| Folder | What it is |
|---|---|
| `app/` | **FX zone finder**, RStudio Shiny app: one-click FRED download, zones, stops, targets, money per ticket. Open `app/app.R` in RStudio and click Run App |
| `fx_ta/` | `fx_ta.py`, the same rules from the command line (for Claude sessions and anyone without R) |
| `skill/fx-ta-analysis/` | The Claude skill that runs the analysis (also copied to `.claude/skills/` so every session loads it) |
| `charts/` | Raw price files (FRED downloads), untouched once saved; list each in `charts/README.md` |
| `analysis/` | Zone reports (`analysis/ta/`) and each member's analysis log (`ta_log_<initials>.csv`) |

## FRED data pages (free)

| Pair | FRED series | Quoted as | Page (click **Download**, CSV) |
|---|---|---|---|
| USD/CNY | `DEXCHUS` | Chinese yuan per 1 US dollar | https://fred.stlouisfed.org/series/DEXCHUS |
| USD/JPY | `DEXJPUS` | Japanese yen per 1 US dollar | https://fred.stlouisfed.org/series/DEXJPUS |
| EUR/USD | `DEXUSEU` | US dollars per 1 euro | https://fred.stlouisfed.org/series/DEXUSEU |
| GBP/USD | `DEXUSUK` | US dollars per 1 pound | https://fred.stlouisfed.org/series/DEXUSUK |
| AUD/USD | `DEXUSAL` | US dollars per 1 Australian dollar | https://fred.stlouisfed.org/series/DEXUSAL |

All five are Federal Reserve H.10 noon buying rates in New York, daily, updated weekly (Mondays). Cite as: Board of Governors of the Federal Reserve System (US), <series title> [<ID>], retrieved from FRED, Federal Reserve Bank of St. Louis.

Related folders outside `trading/`: `cards/` (each member's view card, written before trading) and `trading/trade-log/` (each member's trades, logged at the time of trading).

**Rules in one line each:** the card decides the direction; the zone decides the price; every trade is against USD; FRED updates on Mondays with about a week's lag (30 Nov update ends 23 Nov), so fill the gap automatically from Alpha Vantage (free key; app step 3, `fx_ta.py --recent`), or type the closes by hand ("Only if step 3 fails" box), and check today's price; TradingView is never scraped; nothing in `app/demo/` is real data.

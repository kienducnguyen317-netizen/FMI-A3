# Trading toolkit (ASM3)

Everything the team uses to analyse and place trades, in one folder. Step-by-step guide: team plan Appendix D (`docs/ASM2_ASM3_team_plan.docx`).

| Folder | What it is |
|---|---|
| `app/` | **FX zone finder**, RStudio Shiny app: one-click FRED download, zones, stops, targets, money per ticket. Open `app/app.R` in RStudio and click Run App |
| `fx_ta/` | `fx_ta.py`, the same rules from the command line (for Claude sessions and anyone without R) |
| `skill/fx-ta-analysis/` | The Claude skill that runs the analysis (also copied to `.claude/skills/` so every session loads it) |
| `charts/` | Raw price files (FRED downloads), untouched once saved; list each in `charts/README.md` |
| `analysis/` | Zone reports (`analysis/ta/`) and each member's analysis log (`ta_log_<initials>.csv`) |

Related folders outside `trading/`: `cards/` (each member's view card, written before trading) and `trade-log/` (each member's trades, logged at the time of trading).

**Rules in one line each:** the card decides the direction; the zone decides the price; every trade is against USD; FRED data are a week old at most, so check today's price on TradingView or the platform; nothing in `app/demo/` is real data.

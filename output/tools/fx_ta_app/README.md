# FX zone finder (RStudio app)

Finds buy and sell zones, stops and targets for one pair, in the direction the member's view card says (team plan section 6.5; beginner guide in Appendix C). It describes past prices. It is not a forecast and never chooses the direction.

![demo](screenshot_demo.png)

## Run it
1. Install once in RStudio: `install.packages(c("shiny", "plotly", "DT"))`
2. Open `output/tools/fx_ta_app/app.R` and click **Run App** (or `shiny::runApp("output/tools/fx_ta_app")`).
3. Load a CSV, pick the pair, choose what the card says. Read the verdict, then the Plan tab.

## Getting a CSV
- **TradingView:** daily chart of the pair, chart menu, *Export chart data*.
- **Investing.com:** the pair's *Historical Data* page, daily, *Download*.
- Anything with a date or time column and high, low, close (or price) columns works. At least 60 bars; about 200 daily bars is ideal.
- Save it as `data/charts/<PAIR>_<daily|4h>_<yyyymmdd>.csv` (never edit it afterwards). Use daily bars for zones and the ATR stop; 4-hour bars only to time the entry.

## Verdicts
| Verdict | Meaning |
|---|---|
| Enter: buy X / sell X | Price is inside a zone where at least two tools agree, reward to risk at least 1.5, RSI not stretched. "(half size)" if the trend filter disagrees |
| Wait for zone | The setup is valid but the price is not in the zone yet |
| Wait | No valid setup (no leg, too few tools agree, reward to risk too low, or RSI stretched) |

## Tabs
Chart (save a PNG with the camera icon for the trade note), Plan (levels, money per ticket, warnings, and a checker for your own entry, stop and target), Zones, Report (download a .md and copy the `technical_zone` line for the trade log), Help.

## Files
| File | Role |
|---|---|
| `app.R` | The app |
| `ta_core.R` | The rules (base R). Same rules as `output/tools/fx_ta/fx_ta.py`: change both together |
| `tests_parity.R` | Checks that R and Python give identical numbers on the demo files |
| `demo/` | **Synthetic** price files for practice only. Never cite or trade from them |

Assumptions to confirm: USD 10 fee per ticket each way; one ticket = the case's maximum deal size; USD 10,000 loss limit per thesis.

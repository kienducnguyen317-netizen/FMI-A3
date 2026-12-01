# FX zone finder (RStudio app)

**Optional.** Members draw zones directly on TradingView's free charts (built-in Fibonacci retracement tool, horizontal lines, EMA, RSI, ATR). This app is a second check: it applies the team rules the same way every time and works out the money per ticket, when a full CSV export (about 200 daily bars) is available. It also reads semicolon files with a title line (for example chart-scan exports) and flips inverted quotes (CNH/USD 0.14 becomes USD/CNH 7.06) automatically for USD/JPY and USD/CNY.

Finds buy and sell zones, stops and targets for one pair, in the direction the member's view card says (team plan section 6.5; beginner guide in Appendix C). It describes past prices. It is not a forecast and never chooses the direction.

![demo](screenshot_demo.png)

## Run it
1. Install once in RStudio: `install.packages(c("shiny", "plotly", "DT"))`
2. Open `output/tools/fx_ta_app/app.R` and click **Run App** (or `shiny::runApp("output/tools/fx_ta_app")`).
3. Load a CSV, pick the pair, choose what the card says. Read the verdict, then the Plan tab.

## Getting a CSV (free sources)
| Source | Cost | Notes |
|---|---|---|
| **Dukascopy** Historical Data Export (Swiss bank) | Free | First choice: daily and 4-hour OHLC for all six currencies; choose Bid, daily (or 4-hour), CSV. The file's "Gmt time" column is read as is |
| **Stooq** (stooq.com, the pair's historical data page) | Free | Daily OHLC, "Download data in csv file" at the bottom; good for cross-checking Dukascopy |
| **Investing.com** Historical Data | Free; may ask you to sign in | Daily OHLC; prices with commas are read correctly |
| TradingView Export chart data | Paid plans only | Not needed |
| Yahoo Finance download | Paid (Gold) only | Not needed |
| FRED or Fed H.10 | Free | One rate per day, no high or low: fine for the report's macro figures, not for this app |

- At least 60 bars; about 200 daily bars is ideal. Use the **same source for the whole team**, so zones match.
- Save it as `data/charts/<PAIR>_<daily|4h>_<yyyymmdd>.csv` (never edit it afterwards) and add a line to `data/charts/README.md`. Use daily bars for zones and the ATR stop; 4-hour bars only to time the entry.
- Prices differ slightly between sources and from the trading platform. Fills always come from the platform; check one zone level against the platform price before trading.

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

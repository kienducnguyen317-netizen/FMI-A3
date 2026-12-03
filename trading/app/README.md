# FX zone finder (RStudio app)

**Optional.** Members draw zones directly on TradingView's free charts (built-in Fibonacci retracement tool, horizontal lines, EMA, RSI, ATR). This app is a second check: it applies the team rules the same way every time and works out the money per ticket, from FRED's free daily rates or any CSV export. It also reads semicolon files with a title line (for example chart-scan exports) and flips inverted quotes (CNH/USD 0.14 becomes USD/CNH 7.06) automatically for USD/JPY and USD/CNY.

Finds buy and sell zones, stops and targets for one pair, in the direction the member's view card says (team plan section 6.5; beginner guide in Appendix C). It describes past prices. It is not a forecast and never chooses the direction.

![USD/CNY example: labelled buy zone, entry, stop and target](screenshot_demo.png)

## Run it
1. Install once in RStudio: `install.packages(c("shiny", "plotly", "DT"))`
2. Open `trading/app/app.R` and click **Run App** (or `shiny::runApp("trading/app")`).
3. In the sidebar, in order: **1** choose the pair, **2** Download from FRED, **3** Get the recent daily prices, **4** what the view card says, **5** current price (click **Get the current price now**: the live Alpha Vantage rate, with bid, ask and time; click again just before trading). Read the verdict, then the Plan tab.

**Copy button:** RStudio's viewer window can block the clipboard. The button then selects the whole block and shows "Selected: press Ctrl+C"; press Ctrl+C (Cmd+C on a Mac). For one-click copying, click **Open in Browser** at the top of the app window.

## Getting data (free: FRED plus Alpha Vantage)

**StockTrak view (yuan and yen).** For USD/CNY and USD/JPY the box **Show the chart and levels as on StockTrak** (ticked by default) draws the chart in CNH/USD or JPY/USD, so the line goes **up** when the yuan or yen strengthens, as on the platform. The banner adds an "On StockTrak" line, and the Report block an `on_stocktrak` line, with the zone, entry, stop, target and price used in the platform's quote. The analysis itself still runs in market convention (USD/CNY, USD/JPY), so the rest of the block is unchanged.

**Yuan: CNH chart.** FRED's USD/CNY is the onshore rate. After step 3, tick **Use only the recent prices from step 3** to analyse the last 100 days of offshore USD/CNH (real open, high, low and close), the rate StockTrak trades. 100 days is enough for the 10 to 40 day leg, EMA 50, ATR and RSI. `fx_ta.py` does the same with `--av-only --recent`.

Leave **File is quoted the other way round** unticked for FRED and Alpha Vantage: USD/JPY and USD/CNY are detected from their scale, and Alpha Vantage bars are matched to the file's scale automatically. The box is only for an EUR, GBP or AUD file quoted per US dollar.
FRED gives the long official history (close only, about a week behind). Alpha Vantage fills the last week with real daily open, high, low and close (free key). TradingView's export needs a paid plan, and its terms forbid automated collection, so the tools never read TradingView.

**Step 3, Alpha Vantage (once per pair per session):** click **Get the recent daily prices**. The app uses one pool of keys, tried in turn: a typed key, the `ALPHAVANTAGE_API_KEY` variable, your saved key, then the five team keys in `trading/alphavantage_keys.txt` (shared by the author's decision; about 125 requests a day in total), so no setup is needed. A key that reports its daily limit is noted in `~/.alphavantage_spent.txt` and skipped until the next day (UTC). To use your own free key (https://www.alphavantage.co/support/#api-key), type it in the optional key box (several keys separated by commas; the next is used when one reaches its daily limit) and tick **Remember my key(s) on this computer** (saved as `~/.alphavantage_key` in your home folder, never in the repository). The app adds every bar after FRED's last date (USD/CNH for the yuan, falling back to CNY), saves the file as `trading/charts/<PAIR>_AV-FX_DAILY_daily_<yyyymmdd>.csv`, and shows how many bars were added. Each key allows 25 requests a day and 5 a minute and returns the last 100 daily bars. Alpha Vantage data set the zones only; FRED stays the source cited in the report.

- **In the app:** step 1, choose the pair; step 2, click **Download the pair's daily history from FRED**. The file is saved to `trading/charts/` when the app runs inside the repository; add a line to `trading/charts/README.md`.
- **By hand:** open the pair's page below, click **Download**, choose CSV, and load the file in the app.

| Pair | FRED series | Quoted as | Page (click **Download**, CSV) |
|---|---|---|---|
| USD/CNY | `DEXCHUS` | Chinese yuan per 1 US dollar | https://fred.stlouisfed.org/series/DEXCHUS |
| USD/JPY | `DEXJPUS` | Japanese yen per 1 US dollar | https://fred.stlouisfed.org/series/DEXJPUS |
| EUR/USD | `DEXUSEU` | US dollars per 1 euro | https://fred.stlouisfed.org/series/DEXUSEU |
| GBP/USD | `DEXUSUK` | US dollars per 1 pound | https://fred.stlouisfed.org/series/DEXUSUK |
| AUD/USD | `DEXUSAL` | US dollars per 1 Australian dollar | https://fred.stlouisfed.org/series/DEXUSAL |

All five are Federal Reserve H.10 noon buying rates in New York, daily, updated weekly (Mondays). Cite as: Board of Governors of the Federal Reserve System (US), <series title> [<ID>], retrieved from FRED, Federal Reserve Bank of St. Louis.

- **Command line:** `python3 trading/fx_ta/fx_ta.py --fred --pair USDJPY --view foreign_up`

**Limits of FRED data, and how the tools handle them**
- One rate per day (noon New York), no high or low: the app runs in close-only mode, so ATR is the average daily close-to-close move, swings use closes, and the stop buffer is 1.0 ATR instead of 0.5.
- Updated weekly on Mondays with about a week's lag (the Monday 30 November update ends on 23 November), so the last value is up to two weeks old: the app warns when the last bar is more than 3 days old. **Step 3 fills the gap automatically** (above). If it fails, fill it in the box "Only if step 3 fails": type each trading day's close after FRED's last date (YYYY-MM-DD price, one per line, from TradingView's daily chart or StockTrak; CNH/USD prices are flipped), so recent swings count in the zone. Added days are close-only and are reported as `added_closes` in the Report block. Check today's price on TradingView's free live chart or on the platform, and draw the final zone there with TradingView's Fibonacci tool.
- FRED is an official source (Federal Reserve), so the same file can back rate figures in the report (log them in `docs/ASM3_evidence_log.md`).

The loader also reads full OHLC files (Dukascopy, Stooq, Investing.com, TradingView exports) if one becomes available.

## Verdicts
| Verdict | Meaning |
|---|---|
| Enter: buy X / sell X | Price is inside a zone where at least two tools agree, reward to risk at least 1.5, RSI not stretched. "(half size)" if the trend filter disagrees |
| Wait for zone | The setup is valid but the price is not in the zone yet |
| Wait | No valid setup (no leg, too few tools agree, reward to risk too low, or RSI stretched) |

## Tabs
Chart (save a PNG with the camera icon for the trade note), Plan (levels, money per ticket, warnings, and a checker for your own entry, stop and target), **Positions** (review a position you hold, typed in or loaded from your trade-log file: Hold, Add, Trim, Take profit, Move stop to entry or Close, with the reason and the action), Zones, Report (every figure by section, the `technical_zone` line for the trade log, a download, and a **block to copy into Claude**: the fx-ta-analysis skill interprets it automatically), Help. Click **Get the current price now** (step 5), or type the price, so the verdict and the position review use it instead of FRED's last close.

## Files
| File | Role |
|---|---|
| `app.R` | The app |
| `ta_core.R` | The rules (base R). Same rules as `trading/fx_ta/fx_ta.py`: change both together |
| `tests_parity.R` | Checks that R and Python give identical numbers on the demo files |
| `demo/` | **Synthetic** price files for practice only. Never cite or trade from them |

Assumptions to confirm: USD 10 fee per ticket each way; one ticket = the case's maximum deal size; USD 10,000 loss limit per thesis.

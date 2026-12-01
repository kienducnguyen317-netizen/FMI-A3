# Run from output/tools/fx_ta_app: Rscript tests_parity.R
# Checks that ta_core.R and ../fx_ta/fx_ta.py give identical numbers on the demo files.
py <- function(csv, pair, view, out) system2("python3", c("../fx_ta/fx_ta.py", "--csv", csv, "--pair", pair, "--view", view, "--json"), stdout = out)
py("demo/DEMO_SYNTHETIC_USDJPY_daily.csv", "USDJPY", "foreign_up", "/tmp/py_up.json")
py("demo/DEMO_SYNTHETIC_USDJPY_daily.csv", "USDJPY", "foreign_down", "/tmp/py_down.json")
py("demo/DEMO_SYNTHETIC_EURUSD_investing_style.csv", "EURUSD", "foreign_up", "/tmp/py_eur.json")
source("ta_core.R")
library(jsonlite, quietly=TRUE)
chk <- function(csv, pair, view, js) {
  r <- analyse(load_ohlc(csv), pair, view); p <- fromJSON(js)
  a <- c(r$last_close, r$ema20, r$ema50, r$atr14, r$rsi14, r$fib_zone, r$plan$entry, r$plan$stop, r$plan$target, r$plan$rr, r$plan$loss_t, nrow(r$zones), length(r$tools))
  b <- c(p$last_close, p$ema20, p$ema50, p$atr14, p$rsi14, p$fib_zone, p$plan$entry, p$plan$stop, p$plan$target, p$plan$reward_to_risk, p$plan$loss_per_ticket_usd, nrow(p$zones), length(p$tools_agreeing))
  cat(pair, view, "max abs diff:", max(abs(a-b)), " verdicts:", r$verdict, "|", p$verdict, "\n")
}
chk("demo/DEMO_SYNTHETIC_USDJPY_daily.csv","USDJPY","foreign_up","/tmp/py_up.json")
chk("demo/DEMO_SYNTHETIC_USDJPY_daily.csv","USDJPY","foreign_down","/tmp/py_down.json")
chk("demo/DEMO_SYNTHETIC_EURUSD_investing_style.csv","EURUSD","foreign_up","/tmp/py_eur.json")

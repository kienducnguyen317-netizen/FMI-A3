# ta_core.R: FX technical analysis rules (team plan section 6.5).
# R twin of trading/fx_ta/fx_ta.py. Same rules, same numbers: change both together.
# Base R only, so the app needs just shiny, plotly and DT.

PAIRS <- list(
  EURUSD = list(foreign = "EUR", usd_base = FALSE, max_ticket = 50000,    pip = 0.0001),
  GBPUSD = list(foreign = "GBP", usd_base = FALSE, max_ticket = 50000,    pip = 0.0001),
  AUDUSD = list(foreign = "AUD", usd_base = FALSE, max_ticket = 100000,   pip = 0.0001),
  USDJPY = list(foreign = "JPY", usd_base = TRUE,  max_ticket = 15000000, pip = 0.01),
  USDCNY = list(foreign = "CNY", usd_base = TRUE,  max_ticket = 500000,   pip = 0.0001)
)
FEE <- 10; LOSS_LIMIT <- 10000; MIN_RR <- 1.5
FRED <- c(USDCNY = "DEXCHUS", USDJPY = "DEXJPUS", EURUSD = "DEXUSEU", GBPUSD = "DEXUSUK", AUDUSD = "DEXUSAL")
fred_url <- function(pair) sprintf("https://fred.stlouisfed.org/graph/fredgraph.csv?id=%s", FRED[[pair]])

num <- function(x) suppressWarnings(as.numeric(gsub("[^0-9.eE-]", "", gsub(",", "", as.character(x)))))

read_any <- function(path) {
  lines <- readLines(path, warn = FALSE, encoding = "UTF-8")
  lines <- sub("^\ufeff", "", lines)
  h <- head(lines, 5)
  sep <- if (sum(lengths(regmatches(h, gregexpr(";", h)))) > sum(lengths(regmatches(h, gregexpr(",", h))))) ";" else ","
  hit <- which(grepl("time|date|observation_date|timestamp", tolower(head(lines, 10))) & grepl(sep, head(lines, 10), fixed = TRUE))
  start <- if (length(hit)) hit[1] else 1
  title <- trimws(paste(head(lines, start - 1), collapse = " "))
  df <- utils::read.csv(text = paste(lines[start:length(lines)], collapse = "\n"), sep = sep, check.names = FALSE, stringsAsFactors = FALSE)
  list(df = df, title = title)
}

load_ohlc <- function(path, pair = NULL, invert = NA) {
  ra <- read_any(path); df <- ra$df
  nm <- tolower(trimws(gsub('"', "", names(df))))
  pick <- function(...) { for (n in c(...)) { i <- match(n, nm); if (!is.na(i)) return(i) }; NA }
  ti <- pick("time", "date", "datetime", "timestamp", "timestamp utc", "date/time", "gmt time", "local time", "data", "observation_date")
  ci <- pick("close", "price", "last", "adj close", "zamkniecie")
  hi <- pick("high", "najwyzszy"); li <- pick("low", "najnizszy"); oi <- pick("open", "otwarcie")
  if (!is.na(ti) && is.na(ci) && ncol(df) == 2) ci <- setdiff(1:2, ti)   # one value per day (FRED, Fed H.10)
  if (is.na(ti) || is.na(ci)) stop("Need a time column and a close (or single value) column; found: ", paste(names(df), collapse = ", "))
  close_only <- is.na(hi) || is.na(li)
  if (close_only) { hi <- ci; li <- ci; oi <- ci }
  raw <- df[[ti]]
  if (is.numeric(raw)) {
    tm <- as.POSIXct(if (max(raw, na.rm = TRUE) > 1e11) raw / 1000 else raw, origin = "1970-01-01", tz = "UTC")
  } else {
    raw <- sub("\\s*GMT[+-]\\d{4}$", "", as.character(raw))
    fmts <- c("%d.%m.%Y %H:%M:%OS", "%Y-%m-%dT%H:%M:%OSZ", "%Y-%m-%dT%H:%M:%OS", "%Y-%m-%d %H:%M:%OS", "%Y-%m-%d %H:%M",
              "%Y-%m-%d", "%m/%d/%Y %H:%M", "%m/%d/%Y", "%d/%m/%Y", "%b %d, %Y", "%d.%m.%Y")
    tm <- NULL
    for (f in fmts) { t2 <- as.POSIXct(sub("([+-]\\d\\d:?\\d\\d)$", "", raw), format = f, tz = "UTC"); if (mean(!is.na(t2)) > 0.9) { tm <- t2; break } }
    if (is.null(tm)) stop("Could not read the date column (try ISO dates, YYYY-MM-DD)")
  }
  out <- data.frame(time = tm, high = num(df[[hi]]), low = num(df[[li]]), close = num(df[[ci]]))
  out$open <- if (!is.na(oi)) num(df[[oi]]) else c(out$close[1], head(out$close, -1))
  out <- out[stats::complete.cases(out[, c("time", "high", "low", "close")]), ]
  out <- out[order(out$time), c("time", "open", "high", "low", "close")]
  rownames(out) <- NULL
  if (is.na(invert)) invert <- !is.null(pair) && isTRUE(PAIRS[[pair]]$usd_base) && stats::median(out$close) < 1
  if (invert) {
    o <- 1 / out$open; h <- 1 / out$low; l <- 1 / out$high; c <- 1 / out$close
    out$open <- o; out$high <- h; out$low <- l; out$close <- c
  }
  attr(out, "close_only") <- close_only; attr(out, "inverted") <- invert; attr(out, "title") <- ra$title
  out
}

ema <- function(x, n) {
  out <- rep(NA_real_, length(x)); if (length(x) < n) return(out)
  a <- 2 / (n + 1); prev <- mean(x[1:n]); out[n] <- prev
  if (length(x) > n) for (i in (n + 1):length(x)) { prev <- a * x[i] + (1 - a) * prev; out[i] <- prev }
  out
}

atr <- function(h, l, c, n = 14) {
  m <- length(c)
  tr <- c(h[1] - l[1], pmax(h[-1] - l[-1], abs(h[-1] - c[-m]), abs(l[-1] - c[-m])))
  out <- rep(NA_real_, m); if (m < n) return(out)
  prev <- mean(tr[1:n]); out[n] <- prev
  if (m > n) for (i in (n + 1):m) { prev <- (prev * (n - 1) + tr[i]) / n; out[i] <- prev }
  out
}

rsi <- function(c, n = 14) {
  m <- length(c); out <- rep(NA_real_, m); if (m <= n) return(out)
  d <- diff(c); g <- pmax(d, 0); ls <- pmax(-d, 0)
  ag <- mean(g[1:n]); al <- mean(ls[1:n])
  out[n + 1] <- if (al == 0) 100 else 100 - 100 / (1 + ag / al)
  if (m > n + 1) for (i in (n + 2):m) {
    ag <- (ag * (n - 1) + g[i - 1]) / n; al <- (al * (n - 1) + ls[i - 1]) / n
    out[i] <- if (al == 0) 100 else 100 - 100 / (1 + ag / al)
  }
  out
}

pivots <- function(h, l, k = 3) {
  ph <- data.frame(i = integer(), p = numeric()); pl <- ph
  if (length(h) <= 2 * k) return(list(ph = ph, pl = pl))
  for (i in (k + 1):(length(h) - k)) {
    wh <- h[(i - k):(i + k)]; wl <- l[(i - k):(i + k)]
    if (h[i] == max(wh) && sum(wh == h[i]) == 1) ph <- rbind(ph, data.frame(i = i, p = h[i]))
    if (l[i] == min(wl) && sum(wl == l[i]) == 1) pl <- rbind(pl, data.frame(i = i, p = l[i]))
  }
  list(ph = ph, pl = pl)
}

sr_zones <- function(ph, pl, a, last_close, start_i, max_zones = 6) {
  pts <- sort(c(ph$p[ph$i >= start_i], pl$p[pl$i >= start_i]))
  if (!length(pts)) return(data.frame())
  grp <- cumsum(c(1, diff(pts) > 0.5 * a))
  z <- do.call(rbind, lapply(split(pts, grp), function(g) {
    mid <- mean(g); half <- max(0.125 * a, (max(g) - min(g)) / 2)
    data.frame(low = mid - half, high = mid + half, mid = mid, touches = length(g),
               kind = ifelse(mid < last_close, "support", "resistance"))
  }))
  z <- z[order(-z$touches, abs(z$mid - last_close)), ]
  z <- head(z, max_zones)
  z <- z[order(z$mid), ]; rownames(z) <- NULL
  z
}

latest_leg <- function(ph, pl, closes, a, base_up, window = 40, min_atr = 1.5) {
  ends <- if (base_up) ph else pl; starts <- if (base_up) pl else ph
  if (!nrow(ends)) return(NULL)
  for (r in nrow(ends):1) {
    e_i <- ends$i[r]; e_p <- ends$p[r]
    cand <- starts[starts$i >= e_i - window & starts$i < e_i, ]
    if (!nrow(cand)) next
    j <- if (base_up) which.min(cand$p) else which.max(cand$p)
    s_i <- cand$i[j]; s_p <- cand$p[j]
    if (abs(e_p - s_p) < min_atr * a || (base_up && s_p >= e_p) || (!base_up && s_p <= e_p)) next
    btw <- ends$p[ends$i > s_i & ends$i < e_i]
    if ((base_up && any(btw > e_p)) || (!base_up && any(btw < e_p))) next
    later <- if (e_i < length(closes)) closes[(e_i + 1):length(closes)] else numeric()
    if ((base_up && any(later < s_p)) || (!base_up && any(later > s_p))) next
    return(list(start_i = s_i, start = s_p, end_i = e_i, end = e_p))
  }
  NULL
}

usd_value <- function(pair, amt, rate) if (PAIRS[[pair]]$usd_base) amt / rate else amt * rate
pnl_usd <- function(pair, amt, side, entry, exit) side * (usd_value(pair, amt, exit) - usd_value(pair, amt, entry))
dp <- function(pair) if (PAIRS[[pair]]$pip == 0.01) 3 else 5
fmt <- function(x, pair) formatC(x, format = "f", digits = dp(pair))

analyse <- function(df, pair, view, entry = NA, k = 3, lookback = 120, fixing = NA, band = 0.02) {
  P <- PAIRS[[pair]]; if (is.null(P)) stop("Unknown pair")
  foreign_up <- view == "foreign_up"
  base_up <- foreign_up != P$usd_base
  side <- if (foreign_up) 1 else -1
  h <- df$high; l <- df$low; c <- df$close; n <- length(c)
  e20 <- ema(c, 20); e50 <- ema(c, 50); a14 <- atr(h, l, c); r14 <- rsi(c)
  A <- a14[n]
  if (n < 60 || is.na(A)) stop("Need at least 60 bars; got ", n, ". Load more history before exporting (about 200 daily bars is ideal).")
  pv <- pivots(h, l, k)
  zones <- sr_zones(pv$ph, pv$pl, A, c[n], max(1, n - lookback + 1))
  leg <- latest_leg(pv$ph, pv$pl, c, A, base_up)
  res <- list(pair = pair, foreign = P$foreign, view = view, base_up = base_up,
              screen_direction = if (base_up) "number up" else "number down",
              bars = n, first_bar = df$time[1], last_bar = df$time[n],
              last_close = c[n], ema20 = e20[n], ema50 = e50[n], atr14 = A, rsi14 = r14[n],
              zones = zones, leg = leg, warnings = character(),
              ema20_series = e20, ema50_series = e50, rsi_series = r14,
              generated = format(Sys.time(), "%Y-%m-%d %H:%M %Z"))
  ttl <- toupper(if (is.null(attr(df, "title"))) "" else attr(df, "title"))
  if (isTRUE(attr(df, "inverted"))) res$warnings <- c(res$warnings, sprintf("The file was quoted the other way round (%s); prices were inverted (1/price, high and low swapped) to %s/%s.",
                                                       if (nzchar(ttl)) attr(df, "title") else "inverse quote", substr(pair, 1, 3), substr(pair, 4, 6)))
  if (grepl("CNH|OFFSHORE", ttl)) res$warnings <- c(res$warnings, "Offshore yuan (CNH) data: close to, but not the same as, the onshore CNY the platform trades. Check levels against the platform price.")
  if (isTRUE(attr(df, "close_only"))) { res$close_only <- TRUE
    res$warnings <- c(res$warnings, "Close-only data (one rate per day, FRED or Fed H.10): ATR is the average daily close-to-close move and swings use closes, so zones are rougher and the stop buffer is 1.0 ATR instead of 0.5. Draw the final levels on the live TradingView chart.") }
  age <- as.integer(floor(as.numeric(difftime(Sys.time(), df$time[n], units = "days"))))
  res$data_age_days <- age
  if (age > 3) res$warnings <- c(res$warnings, sprintf("The last bar is %d days old (FRED and the Fed H.10 update weekly). Check the live price on TradingView or the platform before trading; the verdict uses the last bar, not today's price.", age))
  tu <- e20[n] > e50[n] && c[n] > e50[n]; td <- e20[n] < e50[n] && c[n] < e50[n]
  res$trend <- if (tu) "up" else if (td) "down" else "mixed"
  res$trend_agrees <- (tu && base_up) || (td && !base_up)
  if (is.null(leg)) {
    res$warnings <- c(res$warnings, "No valid leg in the card's direction (none at least 1.5 ATR long, or price has gone back beyond its start): no Fibonacci zone. Wait.")
    res$verdict <- "Wait"; return(res)
  }
  R <- abs(leg$end - leg$start); sg <- if (base_up) 1 else -1
  lvl <- function(f) leg$end - sg * f * R; ext <- function(f) leg$start + sg * f * R
  res$fib <- c(`38.2` = lvl(0.382), `50.0` = lvl(0.5), `61.8` = lvl(0.618))
  res$fib_zone <- sort(c(res$fib[["38.2"]], res$fib[["61.8"]]))
  res$targets <- c(t1 = leg$end, t2 = ext(1.272), t3 = ext(1.618))
  zl <- res$fib_zone[1]; zh <- res$fib_zone[2]
  tools <- "Fibonacci 38.2-61.8%"
  if (nrow(zones)) {
    hit <- zones[zones$high >= zl & zones$low <= zh, ]
    if (nrow(hit)) tools <- c(tools, sprintf("%s zone %s-%s (%d touches)", if (base_up) "support" else "resistance",
                                             fmt(hit$low[1], pair), fmt(hit$high[1], pair), hit$touches[1]))
  }
  if (e20[n] >= zl && e20[n] <= zh) tools <- c(tools, paste("EMA20", fmt(e20[n], pair)))
  if (e50[n] >= zl && e50[n] <= zh) tools <- c(tools, paste("EMA50", fmt(e50[n], pair)))
  res$tools <- tools; res$confluence_ok <- length(tools) >= 2
  e <- if (is.na(entry)) res$fib[["50.0"]] else entry
  buf <- if (isTRUE(attr(df, "close_only"))) 1.0 else 0.5
  stop_ <- res$fib[["61.8"]] - sg * buf * A; tgt <- leg$end
  rr <- abs(tgt - e) / abs(e - stop_)
  loss_t <- -pnl_usd(pair, P$max_ticket, side, e, stop_) + 2 * FEE
  gain_t <- pnl_usd(pair, P$max_ticket, side, e, tgt) - 2 * FEE
  res$plan <- list(entry = e, stop = stop_, target = tgt, rr = rr, ticket = P$max_ticket, buf = buf,
                   ticket_usd = usd_value(pair, P$max_ticket, e), loss_t = loss_t, gain_t = gain_t,
                   tickets = if (loss_t > 0) max(0, min(4, floor(LOSS_LIMIT / loss_t))) else 0)
  res$in_zone <- c[n] >= zl && c[n] <= zh
  if ((base_up && c[n] > leg$end) || (!base_up && c[n] < leg$end))
    res$warnings <- c(res$warnings, "Price is already beyond the end of the leg: the move has extended; wait for a new swing before using these levels.")
  rsi_block <- (base_up && r14[n] > 70) || (!base_up && r14[n] < 30)
  if (rsi_block) res$warnings <- c(res$warnings, sprintf("RSI %.0f is stretched in the trade's direction: no new entry.", r14[n]))
  if (!res$trend_agrees) res$warnings <- c(res$warnings, "Trend filter disagrees with the card: half size or wait.")
  if (rr < MIN_RR) res$warnings <- c(res$warnings, sprintf("Reward to risk %.2f is below %.1f: no trade at this entry.", rr, MIN_RR))
  if (!is.na(fixing)) {
    res$fixing <- list(fixing = fixing, lo = fixing * (1 - band), hi = fixing * (1 + band), pct = (c[n] / fixing - 1) * 100)
    if (pair == "USDCNY") res$warnings <- c(res$warnings, "USD/CNY is managed around the fixing: judge zones by distance from the fixing first.")
  }
  res$verdict <- if (!res$confluence_ok || rr < MIN_RR || rsi_block) "Wait" else if (res$in_zone)
    paste0(if (foreign_up) "Enter: buy " else "Enter: sell ", P$foreign, if (!res$trend_agrees) " (half size)" else "") else "Wait for zone"
  res
}

report_md <- function(r) {
  f <- function(x) fmt(x, r$pair)
  L <- c(sprintf("# %s zone report (%s)", r$pair, r$generated), "",
         sprintf("Data: %d bars, %s to %s. Describes past prices; not a forecast.", r$bars, format(r$first_bar), format(r$last_bar)), "",
         sprintf("- Card view: %s %s (screen: %s)", r$foreign, if (r$view == "foreign_up") "stronger" else "weaker", r$screen_direction),
         sprintf("- Last close %s; EMA20 %s; EMA50 %s; trend %s (%s with the card)", f(r$last_close), f(r$ema20), f(r$ema50), r$trend, if (r$trend_agrees) "agrees" else "does not agree"),
         sprintf("- ATR14 %s; RSI14 %.1f", f(r$atr14), r$rsi14))
  if (!is.null(r$leg)) {
    p <- r$plan
    L <- c(L, sprintf("- Latest leg: %s to %s", f(r$leg$start), f(r$leg$end)),
           sprintf("- Fibonacci zone (38.2 to 61.8%%): %s to %s; 50%% %s", f(r$fib_zone[1]), f(r$fib_zone[2]), f(r$fib[["50.0"]])),
           sprintf("- Tools agreeing (%d): %s", length(r$tools), paste(r$tools, collapse = "; ")),
           sprintf("- Price in zone: %s", if (r$in_zone) "yes" else "no"), "",
           "## Plan (one ticket = max deal size)",
           sprintf("- Entry %s; stop %s (%s ATR beyond 61.8%%); target %s (extensions %s, %s)", f(p$entry), f(p$stop), format(p$buf), f(p$target), f(r$targets[["t2"]]), f(r$targets[["t3"]])),
           sprintf("- Reward to risk %.2f", p$rr),
           sprintf("- Ticket %s %s (about USD %s); loss at stop USD %s, gain at target USD %s per ticket incl. USD 20 fees (assumed)",
                   format(p$ticket, big.mark = ",", scientific = FALSE), r$foreign, format(round(p$ticket_usd), big.mark = ","),
                   format(round(p$loss_t), big.mark = ","), format(round(p$gain_t), big.mark = ",")),
           sprintf("- Tickets within the USD 10,000 thesis limit: %d", p$tickets))
  }
  if (!is.null(r$fixing)) L <- c(L, sprintf("- Fixing %s; band %s to %s; close %+.2f%% from fixing", f(r$fixing$fixing), f(r$fixing$lo), f(r$fixing$hi), r$fixing$pct))
  L <- c(L, "", "## Zones (support and resistance)")
  if (nrow(r$zones)) for (i in seq_len(nrow(r$zones))) L <- c(L, sprintf("- %s: %s to %s (%d touches)", r$zones$kind[i], f(r$zones$low[i]), f(r$zones$high[i]), r$zones$touches[i]))
  if (length(r$warnings)) L <- c(L, "", "## Warnings", paste("-", r$warnings))
  L <- c(L, "", sprintf("**Verdict: %s**", r$verdict), "", paste("Trade-log `technical_zone` field:", trade_log_field(r)))
  paste(L, collapse = "\n")
}

trade_log_field <- function(r) {
  if (is.null(r$leg)) return("no zone")
  f <- function(x) fmt(x, r$pair); p <- r$plan
  sprintf("zone %s-%s; tools: %s; ATR %s; stop %s; target %s; RR %.2f", f(r$fib_zone[1]), f(r$fib_zone[2]),
          paste(sub(" .*", "", r$tools), collapse = " + "), f(r$atr14), f(p$stop), f(p$target), p$rr)
}

# ---------------- position review (Hold / Add / Trim / Take profit / Move stop to entry / Close) ----------------
# side: +1 = bought the foreign currency (long foreign), -1 = sold it. r = analyse() result for the same pair.
review_position <- function(r, side, entry, stop, target, tickets, price, card_valid = TRUE, stop_at_entry = FALSE) {
  pair <- r$pair; P <- PAIRS[[pair]]
  sg <- if (side == 1) (if (P$usd_base) -1 else 1) else (if (P$usd_base) 1 else -1)   # favourable screen direction
  risk_pts <- sg * (entry - stop)
  R <- if (risk_pts > 0) sg * (price - entry) / risk_pts else NA
  per <- function(a, b) pnl_usd(pair, P$max_ticket, side, a, b)
  open_pnl <- tickets * per(entry, price) - tickets * 2 * FEE
  loss_stop <- tickets * (-per(entry, stop)) + tickets * 2 * FEE
  hit_stop <- sg * (price - stop) <= 0
  hit_target <- sg * (price - target) >= 0
  base_up <- sg == 1
  stretched <- (base_up && isTRUE(r$rsi14 > 70)) || (!base_up && isTRUE(r$rsi14 < 30))
  view_side <- if (r$view == "foreign_up") 1 else -1
  f <- function(x) fmt(x, pair)
  out <- function(v, why, act, new_stop = stop) list(verdict = v, reason = why, action = act, R = R, open_pnl = open_pnl,
                                                     loss_at_stop = loss_stop, new_stop = new_stop)
  if (!card_valid || view_side != side)
    return(out("Close", "The card no longer supports this position (invalidated, or its direction differs from the position).",
               sprintf("Close all %d ticket(s). Record the reason in the card's change log.", tickets)))
  if (hit_stop) return(out("Close", sprintf("Price %s has reached the stop %s.", f(price), f(stop)),
                           sprintf("Close all %d ticket(s) now; never move the stop further away.", tickets)))
  if (hit_target) return(out("Take profit", sprintf("Price %s has reached the target %s.", f(price), f(target)),
                             sprintf("Close %d of %d ticket(s) (about half) and move the stop on the rest to entry %s.",
                                     max(1, ceiling(tickets / 2)), tickets, f(entry)), entry))
  if (stretched && isTRUE(R >= 1)) return(out("Trim", sprintf("In profit (%.1fR) and RSI %.0f is stretched in your favour: a pause or reversal is more likely.", R, r$rsi14),
                                            sprintf("Close %d of %d ticket(s) (about a third) and move the stop to entry %s.",
                                                    max(1, floor(tickets / 3)), tickets, f(entry)), entry))
  if (isTRUE(R >= 1) && !stop_at_entry) return(out("Move stop to entry", sprintf("Price has moved %.1fR in your favour.", R),
                                                   sprintf("Keep the %d ticket(s); move the stop from %s to entry %s so the trade can no longer lose.", tickets, f(stop), f(entry)), entry))
  if (!is.null(r$leg) && isTRUE(r$confluence_ok) && isTRUE(r$plan$rr >= MIN_RR) && !stretched &&
      price >= r$fib_zone[1] && price <= r$fib_zone[2] && isTRUE(R > -0.5) && tickets < 4) {
    add_loss <- loss_stop + (-per(price, stop)) + 2 * FEE
    if (add_loss <= LOSS_LIMIT)
      return(out("Add", sprintf("Price %s is back inside the %s zone (%s to %s), the card still holds and the stop is unchanged.",
                                f(price), zone_word_core(r), f(r$fib_zone[1]), f(r$fib_zone[2])),
                 sprintf("Add 1 ticket at about %s (planned scaling, not averaging down); keep the stop at %s. Loss at the stop for the whole thesis becomes about USD %s.",
                         f(price), f(stop), format(round(add_loss), big.mark = ","))))
  }
  out("Hold", sprintf("Stop %s and target %s not reached; %s.", f(stop), f(target),
                      if (is.na(R)) "check the stop is on the losing side of the entry" else sprintf("%.1fR so far", R)),
      sprintf("Keep the %d ticket(s); stop stays at %s.", tickets, f(stop)))
}
zone_word_core <- function(r) sprintf("%s %s", if (r$view == "foreign_up") "buy" else "sell", r$foreign)

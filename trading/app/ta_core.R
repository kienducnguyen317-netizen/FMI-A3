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

# ---- Alpha Vantage (free key, FX_DAILY): fills FRED's one-week gap with real daily open/high/low/close ----
# Free keys: 25 requests a day, 5 a minute, last 100 daily bars (outputsize=compact). The key is kept outside
# the repository: environment variable ALPHAVANTAGE_API_KEY or the file ~/.alphavantage_key.
AV_KEY_FILE <- file.path(path.expand("~"), ".alphavantage_key")
av_symbols <- function(pair) {
  b <- substr(pair, 1, 3); q <- substr(pair, 4, 6)
  if (pair == "USDCNY") list(c("USD", "CNH"), c("USD", "CNY")) else list(c(b, q))   # StockTrak trades CNH
}
av_url <- function(from, to, key) sprintf("https://www.alphavantage.co/query?function=FX_DAILY&from_symbol=%s&to_symbol=%s&outputsize=compact&datatype=csv&apikey=%s", from, to, key)
# Several keys may be given (typed separated by commas or spaces, one per line in the key file, or comma-separated in
# the environment variable); the next key is tried when one reaches its daily limit.
split_keys <- function(x) { x <- x[!grepl("^\\s*#", x)]; k <- trimws(unlist(strsplit(paste(x, collapse = ","), "[,;[:space:]]+"))); unique(k[nzchar(k)]) }
# Team keys shared in the repository (author decision, 2 Dec 2026). All keys form one pool, tried in order:
# typed in the app, the environment variable, the key saved on this computer, then the team file.
AV_TEAM_FILES <- c("../alphavantage_keys.txt", "trading/alphavantage_keys.txt", "../../trading/alphavantage_keys.txt")
AV_SPENT_FILE <- file.path(path.expand("~"), ".alphavantage_spent.txt")   # "yyyy-mm-dd key" lines: keys at their daily limit
av_key <- function(typed = "") {
  k <- character()
  if (nzchar(trimws(typed))) k <- c(k, split_keys(typed))
  e <- Sys.getenv("ALPHAVANTAGE_API_KEY"); if (nzchar(e)) k <- c(k, split_keys(e))
  if (file.exists(AV_KEY_FILE)) k <- c(k, split_keys(readLines(AV_KEY_FILE, warn = FALSE)))
  for (f in AV_TEAM_FILES) if (file.exists(f)) { k <- c(k, split_keys(readLines(f, warn = FALSE))); break }
  unique(k)
}
AV_IP_MSG <- "Alpha Vantage: two keys in a row are at their daily limit, so this network (IP address) has probably used its free quota; more keys from the same connection will not help. Use today's saved file (step 3 reuses it automatically), type the price from StockTrak in step 5, or try from another network (for example a phone hotspot)."
av_today <- function() format(as.POSIXct(Sys.time(), tz = "UTC"), "%Y-%m-%d")
av_spent <- function() {
  if (!file.exists(AV_SPENT_FILE)) return(character())
  x <- readLines(AV_SPENT_FILE, warn = FALSE); x <- x[startsWith(x, av_today())]
  sub("^\\S+\\s+", "", x)
}
av_mark_spent <- function(key) try(cat(av_today(), " ", key, "\n", sep = "", file = AV_SPENT_FILE, append = TRUE), silent = TRUE)
av_is_limit <- function(msg) grepl("rate limit|requests per day|per minute|premium|higher API call frequency|Thank you for using", msg, ignore.case = TRUE)
av_order <- function(keys) { keys <- split_keys(keys); sp <- av_spent(); c(keys[!keys %in% sp], keys[keys %in% sp]) }   # spent keys last
# A reply that is JSON instead of CSV carries the service's message (rate limit, bad key, unknown symbol).
av_check <- function(path) {
  first <- trimws(paste(readLines(path, n = 6, warn = FALSE), collapse = " "))
  if (!startsWith(first, "{")) return(NULL)
  m <- regmatches(first, regexec('"(Note|Information|Error Message)"\\s*:\\s*"([^"]*)', first))[[1]]
  if (length(m) == 3) m[3] else first
}
av_fetch <- function(pair, keys, dest) {
  keys <- av_order(keys)
  if (!length(keys)) stop("No Alpha Vantage key: get a free one at https://www.alphavantage.co/support/#api-key")
  msg <- NULL; lim <- 0
  for (ki in seq_along(keys)) {
    if (lim >= 2) stop(AV_IP_MSG, " Last reply: ", msg)
    for (sy in av_symbols(pair)) {
      utils::download.file(av_url(sy[1], sy[2], keys[ki]), dest, quiet = TRUE, mode = "wb")
      msg <- av_check(dest)
      if (is.null(msg)) return(list(path = dest, symbol = paste0(sy[1], "/", sy[2]), key_no = ki, keys_n = length(keys)))
      if (av_is_limit(msg)) { av_mark_spent(keys[ki]); lim <- lim + 1; break }   # this key is at its limit: next key
      if (!grepl("Invalid API call|symbol", msg, ignore.case = TRUE)) break  # bad key: next key
    }
    if (!av_is_limit(msg) && grepl("Invalid API call|symbol", msg, ignore.case = TRUE) && !grepl("apikey", msg, ignore.case = TRUE)) break  # symbol not served
  }
  stop("Alpha Vantage (", length(keys), " key(s) tried, all at their limit or refused): ", msg)
}
# Live rate (Alpha Vantage CURRENCY_EXCHANGE_RATE): one request; returns the rate in the pair's market convention
# (USD/CNH for the yuan, falling back to CNY), with bid, ask and the time it was last refreshed (UTC).
av_live_url <- function(from, to, key) sprintf("https://www.alphavantage.co/query?function=CURRENCY_EXCHANGE_RATE&from_currency=%s&to_currency=%s&apikey=%s", from, to, key)
parse_live <- function(txt) {
  g <- function(k) { m <- regmatches(txt, regexec(sprintf('"[0-9]+\\. %s"\\s*:\\s*"([^"]*)"', k), txt))[[1]]; if (length(m) == 2) m[2] else NA }
  rate <- suppressWarnings(as.numeric(g("Exchange Rate")))
  if (is.na(rate)) return(NULL)
  list(rate = rate, bid = suppressWarnings(as.numeric(g("Bid Price"))), ask = suppressWarnings(as.numeric(g("Ask Price"))),
       time = g("Last Refreshed"), tz = g("Time Zone"))
}
av_live <- function(pair, keys) {
  keys <- av_order(keys); if (!length(keys)) stop("No Alpha Vantage key")
  msg <- NULL; lim <- 0
  for (ki in seq_along(keys)) for (sy in av_symbols(pair)) {
    if (lim >= 2) stop(AV_IP_MSG, " Last reply: ", msg)
    f <- tempfile(fileext = ".json"); utils::download.file(av_live_url(sy[1], sy[2], keys[ki]), f, quiet = TRUE, mode = "wb")
    txt <- paste(readLines(f, warn = FALSE), collapse = " "); x <- parse_live(txt)
    if (!is.null(x)) { x$symbol <- paste0(sy[1], "/", sy[2]); x$key_no <- ki; x$keys_n <- length(keys); return(x) }
    msg <- av_check(f); if (is.null(msg)) msg <- substr(txt, 1, 200)
    if (av_is_limit(msg)) { av_mark_spent(keys[ki]); lim <- lim + 1; break }
    if (!grepl("Invalid API call|symbol", msg, ignore.case = TRUE)) break
  }
  stop("Alpha Vantage live rate (", length(keys), " key(s) tried, all at their limit or refused): ", msg)
}
# Appends the recent bars dated after the base file's last bar; the base keeps its own history and flags.
merge_recent <- function(base, recent, source) {
  last <- base$time[nrow(base)]; add <- recent[recent$time > last, c("time", "open", "high", "low", "close")]
  if (!nrow(add)) return(base)
  ratio <- stats::median(add$close) / base$close[nrow(base)]
  if (ratio < 0.8 || ratio > 1.25) {
    if (abs(stats::median(1 / add$close) / base$close[nrow(base)] - 1) < 0.2) {
      o <- 1 / add$open; h <- 1 / add$low; l <- 1 / add$high; c <- 1 / add$close
      add$open <- o; add$high <- h; add$low <- l; add$close <- c; source <- paste(source, "(flipped to match the file)")
    } else stop(sprintf("The recent prices (about %.4f) do not match the file's last close (%.4f): check the pair and the 'quoted the other way round' box.",
                        stats::median(add$close), base$close[nrow(base)]))
  }
  add$open[1] <- base$close[nrow(base)]       # FRED is close-only: start the first added bar from FRED's close
  ats <- attributes(base)[c("close_only", "inverted", "title")]
  out <- rbind(base[, c("time", "open", "high", "low", "close")], add); rownames(out) <- NULL
  for (k in names(ats)) attr(out, k) <- ats[[k]]
  attr(out, "added") <- list(n = nrow(add), from = as.Date(add$time[1]), to = as.Date(add$time[nrow(add)]), base_last = as.Date(last), source = source)
  out
}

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
  usd_base <- !is.null(pair) && isTRUE(PAIRS[[pair]]$usd_base)
  if (usd_base) invert <- stats::median(out$close) < 1     # USD/JPY and USD/CNY are always above 1: the scale decides, not the box
  if (is.na(invert)) invert <- FALSE
  if (invert) {
    o <- 1 / out$open; h <- 1 / out$low; l <- 1 / out$high; c <- 1 / out$close
    out$open <- o; out$high <- h; out$low <- l; out$close <- c
  }
  attr(out, "close_only") <- close_only; attr(out, "inverted") <- invert; attr(out, "title") <- ra$title
  out
}

# FRED (Fed H.10) updates weekly with about a week's lag, so members add the recent daily closes by hand
# (TradingView daily close or the StockTrak quote), one per line: "YYYY-MM-DD price". Prices below 1 on a
# USD-base pair (CNH/USD, JPY/USD) are flipped. Only dates after the file's last bar are added.
append_closes <- function(df, pair, txt) {
  if (is.null(txt) || is.na(txt) || !nzchar(trimws(txt))) return(df)
  P <- PAIRS[[pair]]; ats <- attributes(df)[c("close_only", "inverted", "title")]
  parts <- trimws(unlist(strsplit(txt, "[\n;]+"))); parts <- parts[nzchar(parts)]
  last <- df$time[nrow(df)]; add <- NULL
  for (x in parts) {
    m <- regmatches(x, regexec("^(\\d{4}-\\d{2}-\\d{2})[ ,=\t]+([0-9.]+)$", x))[[1]]
    if (length(m) != 3) stop("Could not read the added close: '", x, "' (use YYYY-MM-DD price)")
    d <- as.POSIXct(m[2], format = "%Y-%m-%d", tz = "UTC"); v <- as.numeric(m[3])
    if (isTRUE(P$usd_base) && v < 1) v <- 1 / v
    if (d > last) add <- rbind(add, data.frame(time = d, open = v, high = v, low = v, close = v))
  }
  if (is.null(add)) return(df)
  add <- add[order(add$time), ]; add <- add[!duplicated(add$time, fromLast = TRUE), ]
  add$open <- c(df$close[nrow(df)], head(add$close, -1))
  out <- rbind(df[, c("time", "open", "high", "low", "close")], add); rownames(out) <- NULL
  for (k in names(ats)) attr(out, k) <- ats[[k]]
  prev <- attr(df, "added")
  attr(out, "added") <- if (is.null(prev)) list(n = nrow(add), from = as.Date(add$time[1]), to = as.Date(add$time[nrow(add)]), base_last = as.Date(last), source = "typed by hand (TradingView or StockTrak)") else
    list(n = prev$n + nrow(add), from = prev$from, to = as.Date(add$time[nrow(add)]), base_last = prev$base_last, source = paste(prev$source, "and typed by hand"))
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
# StockTrak quotes the yuan and the yen per US dollar the other way round: CNH/USD and JPY/USD (1 / market price).
platform_dp <- function(pair) if (pair == "USDJPY") 7 else 5
platform_name <- function(pair) if (pair == "USDJPY") "JPY/USD" else "CNH/USD"
fmt_platform <- function(x, pair) formatC(1 / x, format = "f", digits = platform_dp(pair))

analyse <- function(df, pair, view, entry = NA, k = 3, lookback = 120, fixing = NA, band = 0.02, price_now = NA) {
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
  ad <- attr(df, "added")
  res$added_closes <- if (is.null(ad)) 0L else as.integer(ad$n)
  if (!is.null(ad)) res$warnings <- c(res$warnings, sprintf("%d recent bar(s) added (%s to %s) after the file's last bar (%s), from %s. They are not FRED data, so small source differences are possible (CNH against onshore CNY, different closing times).",
                                                            ad$n, format(ad$from), format(ad$to), format(ad$base_last), ad$source))
  age <- as.integer(floor(as.numeric(difftime(Sys.time(), df$time[n], units = "days"))))
  res$data_age_days <- age
  if (!is.null(price_now) && !is.na(price_now) && P$usd_base && price_now < 1) {   # typed as CNH/USD (0.149) or JPY/USD
    res$warnings <- c(res$warnings, sprintf("Today's price %s looks quoted the other way round (for example StockTrak's CNH/USD); used 1/price = %s.", format(price_now), fmt(1 / price_now, pair)))
    price_now <- 1 / price_now
  }
  px <- if (is.null(price_now) || is.na(price_now)) c[n] else price_now
  res$price_used <- px
  res$price_source <- if (is.null(price_now) || is.na(price_now)) paste("last close", format(as.Date(df$time[n]))) else "today's price (entered)"
  if (age > 3) res$warnings <- c(res$warnings, if (!is.null(price_now) && !is.na(price_now))
    sprintf("Zones use data to %s (%d days old; FRED updates weekly). The verdict uses today's price you entered.", format(as.Date(df$time[n])), age) else
    sprintf("The last bar is %d days old (FRED and the Fed H.10 update weekly). Enter today's price from TradingView or StockTrak: the verdict below uses the last bar, not today's price.", age))
  tu <- e20[n] > e50[n] && c[n] > e50[n]; td <- e20[n] < e50[n] && c[n] < e50[n]
  res$trend <- if (tu) "up" else if (td) "down" else "mixed"
  res$trend_agrees <- (tu && base_up) || (td && !base_up)
  if (is.null(leg)) {
    res$warnings <- c(res$warnings, "No valid leg in the card's direction (none at least 1.5 ATR long, or price has gone back beyond its start): no Fibonacci zone. Wait.")
    res$verdict <- "Wait"; return(res)
  }
  leg$start_date <- format(as.Date(df$time[leg$start_i])); leg$end_date <- format(as.Date(df$time[leg$end_i]))
  leg$bars <- leg$end_i - leg$start_i; leg$bars_since_end <- n - leg$end_i
  res$leg <- leg
  if (leg$bars < 10 || leg$bars > 40) res$warnings <- c(res$warnings, sprintf("The leg is %d trading days long, outside the 10-40 day guideline (%s).", leg$bars,
                                                                              if (leg$bars < 10) "short: thin zone, small target" else "long: the zone may not be reached inside the window"))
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
  res$in_zone <- px >= zl && px <= zh
  res$price_vs_zone <- if (res$in_zone) "inside" else if (px > zh) "above" else "below"
  if ((base_up && px > leg$end) || (!base_up && px < leg$end))
    res$warnings <- c(res$warnings, "Price is already beyond the end of the leg: the move has extended; wait for a new swing before using these levels.")
  rsi_block <- (base_up && r14[n] > 70) || (!base_up && r14[n] < 30)
  if (rsi_block) res$warnings <- c(res$warnings, sprintf("RSI %.0f is stretched in the trade's direction: no new entry.", r14[n]))
  if (!res$trend_agrees) res$warnings <- c(res$warnings, "Trend filter disagrees with the card: half size or wait.")
  if (rr < MIN_RR) res$warnings <- c(res$warnings, sprintf("Reward to risk %.2f is below %.1f: no trade at this entry.", rr, MIN_RR))
  if (!is.na(fixing)) {
    res$fixing <- list(fixing = fixing, lo = fixing * (1 - band), hi = fixing * (1 + band), pct = (c[n] / fixing - 1) * 100)
    if (pair == "USDCNY") res$warnings <- c(res$warnings, "USD/CNY is managed around the fixing: judge zones by distance from the fixing first.")
  }
  res$verdict <- if (!foreign_up) {
    # buy-only rule (author, 2 Dec 2026): no shorting, so a weaker-currency card means no new trade, only exits
    if (res$in_zone) paste0("Exit: sell speculative ", P$foreign, " you hold (no new trade: buy only)")
    else paste0("No new trade (buy only): sell speculative ", P$foreign, " you hold, best inside the zone")
  } else if (!res$confluence_ok || rr < MIN_RR || rsi_block) "Wait" else if (res$in_zone)
    paste0("Enter: buy ", P$foreign, if (!res$trend_agrees) " (half size)" else "") else "Wait for zone"
  res
}

zone_word_up <- function(r) sprintf("%s %s", if (r$view == "foreign_up") "BUY" else "SELL (exit)", r$foreign)
price_vs_zone_text <- function(r) {
  if (is.null(r$leg)) return("no zone")
  pz <- r$price_vs_zone
  if (pz == "inside") return("inside the zone")
  toward <- (pz == "below") == (r$screen_direction == "number down")
  sprintf("%s the zone (%s)", pz, if (toward) "not yet pulled back into it" else "through the zone, towards the stop")
}
num_fmt <- function(x) format(round(x), big.mark = ",", scientific = FALSE)

figures_block <- function(r, pos = NULL) {
  f <- function(x) fmt(x, r$pair); b <- substr(r$pair, 1, 3); q <- substr(r$pair, 4, 6)
  L <- c("=== ZONE REPORT FOR CLAUDE (fx-ta-analysis) ===", "report_version: 1",
         sprintf("generated: %s", r$generated),
         sprintf("pair: %s/%s (%s per 1 %s)", b, q, q, b),
         sprintf("card_view: %s %s (%s %s; screen %s)", r$foreign, if (r$view == "foreign_up") "stronger" else "weaker",
                 if (r$view == "foreign_up") "buy" else "sell (exit only)", r$foreign, r$screen_direction),
         sprintf("data: %s | bars %d | last_bar %s | data_age_days %d | added_closes %d", if (isTRUE(r$close_only)) "close only (FRED/H.10)" else "OHLC",
                 r$bars, format(as.Date(r$last_bar)), r$data_age_days, r$added_closes),
         sprintf("last_close: %s", f(r$last_close)),
         sprintf("price_used: %s (%s)", f(r$price_used), r$price_source),
         sprintf("trend: %s | ema20 %s | ema50 %s | agrees_with_card %s", r$trend, f(r$ema20), f(r$ema50), if (r$trend_agrees) "yes" else "no"),
         sprintf("atr14: %s | rsi14: %.1f", f(r$atr14), r$rsi14))
  if (!is.null(r$leg)) {
    lg <- r$leg; p <- r$plan
    L <- c(L, sprintf("leg: %s (%s) -> %s (%s) | %d trading days | %d bars since its end", f(lg$start), lg$start_date, f(lg$end), lg$end_date, lg$bars, lg$bars_since_end),
           sprintf("fib: 38.2 %s | 50.0 %s | 61.8 %s", f(r$fib[["38.2"]]), f(r$fib[["50.0"]]), f(r$fib[["61.8"]])),
           sprintf("zone: %s %s to %s", zone_word_up(r), f(r$fib_zone[1]), f(r$fib_zone[2])),
           if (isTRUE(PAIRS[[r$pair]]$usd_base) && !is.null(r$plan)) {
             g <- function(x) fmt_platform(x, r$pair); z <- sort(1 / r$fib_zone)
             sprintf("on_stocktrak (%s, higher = %s stronger): zone %s to %s | entry %s | stop %s | target %s | price_used %s",
                     platform_name(r$pair), r$foreign, formatC(z[1], format = "f", digits = platform_dp(r$pair)), formatC(z[2], format = "f", digits = platform_dp(r$pair)),
                     g(r$plan$entry), g(r$plan$stop), g(r$plan$target), g(r$price_used))
           } else NULL,
           sprintf("price_vs_zone: %s", price_vs_zone_text(r)),
           sprintf("tools_agreeing: %d (%s)", length(r$tools), paste(r$tools, collapse = "; ")),
           sprintf("plan: entry %s | stop %s (%s ATR beyond 61.8%%) | target %s | ext127 %s | ext162 %s | reward_to_risk %.2f",
                   f(p$entry), f(p$stop), sprintf("%.1f", p$buf), f(p$target), f(r$targets[["t2"]]), f(r$targets[["t3"]]), p$rr),
           sprintf("money: ticket %s %s (about USD %s) | loss_at_stop_per_ticket USD %s | gain_at_target_per_ticket USD %s | tickets_within_USD10000 %d | fee_assumed USD %d each way",
                   num_fmt(p$ticket), r$foreign, num_fmt(p$ticket_usd), num_fmt(p$loss_t), num_fmt(p$gain_t), as.integer(p$tickets), as.integer(FEE)))
  } else L <- c(L, "leg: none valid")
  L <- c(L, paste("support_resistance:", if (nrow(r$zones)) paste(sprintf("%s %s-%s (%d)", r$zones$kind, f(r$zones$low), f(r$zones$high), r$zones$touches), collapse = "; ") else "none"))
  if (!is.null(r$fixing)) L <- c(L, sprintf("fixing: %s | band %s-%s | close_vs_fixing %+.2f%%", f(r$fixing$fixing), f(r$fixing$lo), f(r$fixing$hi), r$fixing$pct))
  L <- c(L, paste("verdict:", r$verdict))
  if (!is.null(pos)) L <- c(L, sprintf("position: %s | verdict %s | R %s | open_pnl USD %s | loss_if_stopped USD %s | stop_after %s", pos$desc, pos$verdict,
                                       if (is.na(pos$R)) "n/a" else sprintf("%.2f", pos$R), num_fmt(pos$open_pnl), num_fmt(pos$loss_at_stop), f(pos$new_stop)),
                             paste("position_action:", pos$action))
  if (length(r$warnings)) L <- c(L, paste("warning:", r$warnings))
  L <- c(L, paste("technical_zone:", trade_log_field(r)), "=== END ===")
  paste(L, collapse = "\n")
}

report_md <- function(r, pos = NULL) {
  f <- function(x) fmt(x, r$pair); b <- substr(r$pair, 1, 3); q <- substr(r$pair, 4, 6)
  row <- function(a, v) sprintf("| %s | %s |", a, v)
  L <- c(sprintf("# %s/%s zone report (%s)", b, q, r$generated), "",
         sprintf("Quote: %s/%s = %s per 1 %s. Data: %d bars to %s (%d days old). Describes past prices; not a forecast.", b, q, q, b, r$bars, format(as.Date(r$last_bar)), r$data_age_days), "",
         sprintf("## Verdict: %s", r$verdict), "",
         sprintf("Price used: %s (%s); it is %s.", f(r$price_used), r$price_source, price_vs_zone_text(r)), "",
         "## Market picture", "| Figure | Value |", "|---|---|",
         row("Card view", sprintf("%s %s (%s %s; screen %s)", r$foreign, if (r$view == "foreign_up") "stronger" else "weaker", if (r$view == "foreign_up") "buy" else "sell (exit only)", r$foreign, r$screen_direction)),
         row("Last close", f(r$last_close)), row("EMA 20 / EMA 50", paste(f(r$ema20), "/", f(r$ema50))),
         row("Trend", sprintf("%s (%s with the card)", r$trend, if (r$trend_agrees) "agrees" else "does not agree")),
         row("ATR (14)", paste(f(r$atr14), "(a normal day's move)")), row("RSI (14)", sprintf("%.1f", r$rsi14)), "")
  if (!is.null(r$leg)) {
    lg <- r$leg; p <- r$plan
    L <- c(L, "## Zone", "| Figure | Value |", "|---|---|",
           row("Latest leg", sprintf("%s (%s) to %s (%s), %d trading days", f(lg$start), lg$start_date, f(lg$end), lg$end_date, lg$bars)),
           row("Fibonacci 38.2% / 50% / 61.8%", paste(f(r$fib[["38.2"]]), "/", f(r$fib[["50.0"]]), "/", f(r$fib[["61.8"]]))),
           row(sprintf("**%s zone**", zone_word_up(r)), sprintf("**%s to %s**", f(r$fib_zone[1]), f(r$fib_zone[2]))),
           row(sprintf("Tools agreeing (%d)", length(r$tools)), paste(r$tools, collapse = "; ")), "",
           "## Plan (one ticket = the case's maximum deal)", "| Figure | Value |", "|---|---|",
           row("Entry", f(p$entry)), row("Stop", sprintf("%s (%.1f ATR beyond 61.8%%)", f(p$stop), p$buf)),
           row("Target 1 (leg end)", f(p$target)),
           row("Targets 2 and 3 (127.2% / 161.8% extensions)", paste(f(r$targets[["t2"]]), "/", f(r$targets[["t3"]]))),
           row("Reward to risk", sprintf("%.2f (minimum 1.5)", p$rr)),
           row("One ticket", sprintf("%s %s (about USD %s)", num_fmt(p$ticket), r$foreign, num_fmt(p$ticket_usd))),
           row("Loss at stop / gain at target, per ticket", sprintf("USD %s / USD %s (fees USD 20 assumed)", num_fmt(p$loss_t), num_fmt(p$gain_t))),
           row("Tickets within the USD 10,000 thesis limit", p$tickets), "")
  }
  if (!is.null(pos)) L <- c(L, "## Position review", "| Figure | Value |", "|---|---|", row("Position", pos$desc), row("Verdict", sprintf("**%s**", pos$verdict)),
                            row("Why", pos$reason), row("Do", pos$action),
                            row("Progress", sprintf("%s; open P&L about USD %s; loss if stopped now about USD %s", if (is.na(pos$R)) "n/a" else sprintf("%.1fR", pos$R), num_fmt(pos$open_pnl), num_fmt(pos$loss_at_stop))), "")
  if (!is.null(r$fixing)) L <- c(L, sprintf("PBoC fixing %s; band %s to %s; close %+.2f%% from the fixing.", f(r$fixing$fixing), f(r$fixing$lo), f(r$fixing$hi), r$fixing$pct), "")
  L <- c(L, "## Support and resistance", if (nrow(r$zones)) sprintf("- %s: %s to %s (%d touches)", r$zones$kind, f(r$zones$low), f(r$zones$high), r$zones$touches))
  if (length(r$warnings)) L <- c(L, "", "## Warnings", paste("-", r$warnings))
  L <- c(L, "", "## For the trade log", paste0("`technical_zone`: ", trade_log_field(r)), "", "## Paste into Claude", "```", figures_block(r, pos), "```")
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
  if (P$usd_base && entry < 1) { entry <- 1 / entry; stop <- 1 / stop; target <- 1 / target }   # levels typed as CNH/USD or JPY/USD
  if (P$usd_base && price < 1) price <- 1 / price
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
zone_word_core <- function(r) sprintf("%s %s", if (r$view == "foreign_up") "buy" else "sell (exit only)", r$foreign)

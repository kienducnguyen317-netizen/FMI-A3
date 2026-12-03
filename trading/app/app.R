# FX zone finder: RStudio Shiny app for the ASM3 team (team plan section 6.5, Appendix C).
# Open this file in RStudio and click "Run App" (or run shiny::runApp("trading/app")).
# Needs: install.packages(c("shiny", "plotly", "DT"))
# The rules live in ta_core.R (same rules as trading/fx_ta/fx_ta.py).

library(shiny); library(plotly); library(DT)
app_dir <- tryCatch(dirname(sys.frame(1)$ofile), error = function(e) ".")
if (!file.exists(file.path(app_dir, "ta_core.R"))) app_dir <- "."
source(file.path(app_dir, "ta_core.R"))

demo_files <- list.files(file.path(app_dir, "demo"), pattern = "\\.csv$", full.names = TRUE)
view_label <- function(pair) {
  P <- PAIRS[[pair]]; f <- P$foreign
  up <- if (P$usd_base) "number DOWN" else "number UP"; dn <- if (P$usd_base) "number UP" else "number DOWN"
  setNames(c("foreign_up", "foreign_down"),
           c(sprintf("%s gets stronger (%s/%s %s): buy %s (close later with Sell)", f, substr(pair, 1, 3), substr(pair, 4, 6), up, f),
             sprintf("%s gets weaker (%s/%s %s): do not buy %s; sell speculative %s you hold, never the required purchase (buy-only rule)", f, substr(pair, 1, 3), substr(pair, 4, 6), dn, f, f)))
}

zone_word <- function(r) sprintf("%s %s", if (r$view == "foreign_up") "BUY" else "SELL (exit)", r$foreign)
quote_title <- function(pair) {
  P <- PAIRS[[pair]]; b <- substr(pair, 1, 3); q <- substr(pair, 4, 6)
  sprintf("%s/%s (%s per 1 %s)", b, q, q, b)
}

ui <- fluidPage(
  tags$head(tags$script(HTML("
    function copyFigures(btn) {
      var el = document.getElementById('figures'); var t = el.innerText;
      function done(msg) { btn.innerText = msg; setTimeout(function () { btn.innerText = 'Copy block for Claude'; }, 4000); }
      function selectForManual() {
        var r = document.createRange(); r.selectNodeContents(el);
        var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r);
        done('Selected: press Ctrl+C');
      }
      function fallback() {
        var ta = document.createElement('textarea'); ta.value = t;
        ta.style.position = 'fixed'; ta.style.top = '0'; ta.style.left = '0'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.focus(); ta.select();
        var ok = false; try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
        document.body.removeChild(ta);
        if (ok) done('Copied'); else selectForManual();
      }
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(t).then(function () { done('Copied'); }, fallback);
      } else { fallback(); }
    }")),
    tags$style(HTML("
    .verdict{font-size:22px;font-weight:bold;padding:10px 14px;border-radius:6px;margin-bottom:10px}
    .v-enter{background:#E2EFDA;color:#375623}.v-wait{background:#FFF2CC;color:#7F6000}
    .warn{color:#9C0006}.small{font-size:12px;color:#555}
    pre{white-space:pre-wrap}
    #report_html table{border-collapse:collapse;margin:6px 0 14px 0}
    #report_html th,#report_html td{border:1px solid #D0D7DE;padding:4px 10px;vertical-align:top}
    #report_html th{background:#F3F6F9}
    #report_html h1{font-size:22px}#report_html h2{font-size:18px;margin-top:18px}"))),
  titlePanel("FX zone finder (ASM3)"),
  sidebarLayout(
    sidebarPanel(width = 3,
      selectInput("pair", "1. Pair", names(PAIRS), selected = "USDJPY"),
      conditionalPanel("input.pair == 'USDCNY' || input.pair == 'USDJPY'",
        checkboxInput("show_platform", "Show the chart and levels as on StockTrak (CNH/USD, JPY/USD: higher = the yuan or yen stronger)", TRUE)),
      conditionalPanel("input.pair == 'USDCNY'", p(class = "small", "StockTrak trades the yuan as CNH (offshore). FRED's history is onshore CNY, close but not identical. For a CNH chart, do step 3 and tick 'Use only the recent prices' (100 days of USD/CNH). Final levels: TradingView CNHUSD and the StockTrak quote.")),
      actionButton("fred", "2. Download the pair's daily history from FRED (free)", class = "btn-primary"),
      p(class = "small", "Fed H.10 noon rates, one per day, updated on Mondays about a week behind. Saved to trading/charts/ when the app runs inside the repository."),
      uiOutput("fred_link"),
      actionButton("av", "3. Get the recent daily prices (fills FRED's one-week gap)", class = "btn-primary"),
      uiOutput("av_status"),
      checkboxInput("av_only", "Use only the recent prices from step 3 (last 100 days, real open/high/low/close). For the yuan this gives the offshore CNH chart that StockTrak trades, instead of FRED's onshore CNY", FALSE),
      p(class = "small", "Alpha Vantage, free: every key is tried in turn (your own first, then the five team keys in trading/alphavantage_keys.txt); a key at its 25-a-day limit is skipped until the next day (UTC). One click per pair per session is enough. Adds the real daily open, high, low and close after FRED's last date (USD/CNH for the yuan)."),
      passwordInput("av_key", "Own Alpha Vantage key(s), optional, separated by commas", ""),
      checkboxInput("av_remember", "Remember my key(s) on this computer (home folder, never the repository)", FALSE),
      fileInput("csv", "...instead of step 2, load a CSV you saved", accept = ".csv"),
      if (length(demo_files)) selectInput("demo", "...or a demo file (synthetic, not market data)",
                                          c("(none)" = "", setNames(demo_files, basename(demo_files)))),
      checkboxInput("invert", "A loaded EUR, GBP or AUD file is quoted per US dollar (leave unticked for FRED, Alpha Vantage, USD/JPY and USD/CNY: detected automatically)", FALSE),
      radioButtons("view", "4. What the view card says", view_label("USDJPY")),
      numericInput("price_now", "5. Current price (blank = the last close). Click below, or type it from StockTrak or TradingView; a CNH/USD or JPY/USD price such as 0.1496 is flipped automatically", NA),
      actionButton("live", "Get the current price now", class = "btn-primary"),
      uiOutput("live_status"),
      p(class = "small", "Prices move all the time: click again just before you trade. One request per click. StockTrak's own quote decides the fill, so check it before placing the order."),
      tags$hr(),
      textAreaInput("closes", "Only if step 3 fails: recent daily closes typed by hand. One per line, YYYY-MM-DD price, for each trading day after the last date, from TradingView's daily chart (hover the candle) or StockTrak. CNH/USD prices are flipped automatically", "", rows = 3, placeholder = "2026-11-24 6.6590\n2026-11-25 6.6550"),
      numericInput("entry", "Entry price (blank = 50% Fibonacci level)", NA),
      conditionalPanel("input.pair == 'USDCNY'",
        numericInput("fixing", "Today's PBoC fixing (USD/CNY)", NA, step = 0.0001)),
      sliderInput("bars", "Bars to show", 40, 400, 150, step = 10),
      sliderInput("k", "Swing sensitivity (bars each side)", 2, 6, 3),
      sliderInput("lookback", "Bars used for support and resistance", 40, 300, 120, step = 10),
      p(class = "small", "Use daily bars for zones and the ATR stop; 4-hour bars only to time the entry. This tool describes past prices. It is not a forecast and does not replace the view card.")
    ),
    mainPanel(width = 9,
      uiOutput("verdict"),
      tabsetPanel(
        tabPanel("Chart", plotlyOutput("chart", height = "720px"),
                 p(class = "small", "Yellow band: the BUY zone, or the SELL (exit) zone when the card says the currency gets weaker (Fibonacci 38.2 to 61.8%), labelled with its range. Grey bands: support and resistance areas (labelled on the left). Dashed lines: ENTRY (black), STOP (red), TARGET (green), each labelled with its price on the right. Use the camera icon to save a screenshot for the trade note.")),
        tabPanel("Plan", br(), fluidRow(column(6, tableOutput("plan")), column(6, h4("Tools that agree"), uiOutput("tools"), h4("Warnings"), uiOutput("warnings"))),
                 tags$hr(), h4("Check your own levels"),
                 fluidRow(column(3, numericInput("m_entry", "Entry", NA)), column(3, numericInput("m_stop", "Stop", NA)),
                          column(3, numericInput("m_target", "Target", NA)), column(3, numericInput("m_tickets", "Tickets", 1, min = 1, max = 10))),
                 tableOutput("manual")),
        tabPanel("Positions", br(),
                 p("Review a position you already hold in this pair: Hold, Add, Trim, Take profit, Move stop to entry or Close. Uses the zone and RSI from this analysis and today's price you type in."),
                 fluidRow(
                   column(4, uiOutput("pos_side_ui"), numericInput("pos_entry", "Entry price (your fill)", NA),
                          numericInput("pos_stop", "Current stop", NA), numericInput("pos_target", "Target", NA)),
                   column(4, numericInput("pos_tickets", "Tickets held (maximum-size deals)", 1, min = 1, max = 10),
                          numericInput("pos_price", "Today's price (blank = the price in the sidebar)", NA),
                          checkboxInput("pos_stop_entry", "Stop already moved to entry", FALSE),
                          checkboxInput("pos_card", "My card still supports this position", TRUE)),
                   column(4, uiOutput("pos_verdict"))),
                 tags$hr(), h4("Or load your trade-log file to review every open position in this pair"),
                 fileInput("pos_log", NULL, accept = ".csv", placeholder = "trading/trade-log/<initials>.csv"),
                 tableOutput("pos_table"),
                 p(class = "small", "Rules: Close if the stop is reached or the card no longer supports the trade; Take profit (half) at the target; Trim (a third) when in profit by 1R or more and RSI is stretched in your favour; Move stop to entry at 1R; Add one ticket only when price is back inside the zone, the card holds, the stop stays where it is and the thesis loss stays within USD 10,000 (planned scaling, never averaging down a losing idea). A stop is never moved further away.")),
        tabPanel("Zones", br(), DTOutput("zones")),
        tabPanel("Report", br(),
                 fluidRow(column(8, h4("1. Copy this block and paste it into Claude"),
                                 p(class = "small", "The fx-ta-analysis skill reads it and explains every figure, gives the verdict, the holdings actions and the trade note. It includes your position if you filled in the Positions tab.")),
                          column(4, br(), tags$button(id = "copybtn", class = "btn btn-primary", "Copy block for Claude", onclick = "copyFigures(this)"),
                                 downloadButton("dl_md", "Download full report (.md)"))),
                 verbatimTextOutput("figures"),
                 h4("2. Paste into the trade-log column technical_zone"), verbatimTextOutput("logfield"),
                 h4("3. Every figure, explained by section"), uiOutput("report_html")),
        tabPanel("Help", br(), helpText(HTML("
          <b>How to get a CSV.</b> TradingView: open the pair on the daily chart, then the chart menu, <i>Export chart data</i>.
          Investing.com: the pair's <i>Historical Data</i> page, daily, <i>Download</i>. Any file with a date or time column and
          high, low and close (or price) columns works. Save it to <code>trading/charts/</code> with the pair and date in the name.<br><br>
          <b>How to read the result.</b> The view card decides the direction; this app only says <i>where</i> to trade.
          <b>Enter</b> means the price is inside a zone where at least two tools agree, reward to risk is at least 1.5 and RSI is not stretched.
          <b>Wait for zone</b> means the setup is fine but the price is not there yet. <b>Wait</b> means no valid setup.<br><br>
          <b>Rules</b> (team plan 6.5): EMA 20 and 50 trend filter; ATR 14 and RSI 14 (Wilder); swings confirmed by k bars each side;
          zones cluster swings within 0.5 ATR; Fibonacci 38.2 to 61.8% of the latest leg at least 1.5 ATR long; stop 0.5 ATR beyond the 61.8% level;
          target = end of the leg; USD 10 fee per ticket each way (assumed); thesis loss limit USD 10,000; one ticket = the case's maximum deal size.<br><br>
          See Appendix C of the team plan for the beginner explanation and a worked example.")))
      )
    )
  )
)

server <- function(input, output, session) {
  observeEvent(input$pair, updateRadioButtons(session, "view", choices = view_label(input$pair),
                                              selected = isolate(input$view)), ignoreInit = TRUE)
  output$fred_link <- renderUI({ u <- sprintf("https://fred.stlouisfed.org/series/%s", FRED[[input$pair]])
    p(class = "small", "FRED page for this pair: ", tags$a(href = u, target = "_blank", u)) })
  fred_path <- reactiveVal(NULL)
  observeEvent(input$fred, {
    pair <- input$pair; dest <- tempfile(fileext = ".csv")
    ok <- tryCatch({ utils::download.file(fred_url(pair), dest, quiet = TRUE, mode = "wb"); TRUE }, error = function(e) FALSE)
    if (!ok) { showNotification("FRED download failed (no internet?). Download the CSV from fred.stlouisfed.org and load it instead.", type = "error", duration = 10); return() }
    charts <- file.path(app_dir, "..", "charts")
    if (dir.exists(charts)) {
      keep <- file.path(charts, sprintf("%s_FRED-%s_daily_%s.csv", pair, FRED[[pair]], format(Sys.Date(), "%Y%m%d")))
      if (!file.exists(keep)) file.copy(dest, keep)
      showNotification(paste("Saved", basename(keep), "to trading/charts/ (add a line to its README)"), duration = 8)
    }
    fred_path(dest)
  })
  observeEvent(input$csv, fred_path(NULL))
  av_path <- reactiveVal(NULL); av_sym <- reactiveVal(NULL)
  observeEvent(input$pair, { av_path(NULL); av_sym(NULL); fred_path(NULL) }, ignoreInit = TRUE)   # a new pair needs its own downloads
  observeEvent(input$av, {
    pair <- input$pair; key <- av_key(input$av_key)
    if (isTRUE(input$av_remember) && nzchar(trimws(input$av_key))) { writeLines(split_keys(input$av_key), AV_KEY_FILE); Sys.chmod(AV_KEY_FILE, "600") }
    dest <- tempfile(fileext = ".csv")
    saved <- file.path(app_dir, "..", "charts", sprintf("%s_AV-FX_DAILY_daily_%s.csv", pair, format(Sys.Date(), "%Y%m%d")))
    if (file.exists(saved) && is.null(av_check(saved))) {          # already downloaded today: no request used
      av_path(saved); av_sym(if (pair == "USDCNY") "USD/CNH or CNY, saved today" else "saved today")
      showNotification("Using today's saved Alpha Vantage file for this pair (no request used).", duration = 6); return()
    }
    got <- tryCatch(av_fetch(pair, key, dest), error = function(e) { showNotification(conditionMessage(e), type = "error", duration = 12); NULL })
    if (is.null(got)) return()
    charts <- file.path(app_dir, "..", "charts")
    if (dir.exists(charts)) {
      keep <- file.path(charts, sprintf("%s_AV-FX_DAILY_daily_%s.csv", pair, format(Sys.Date(), "%Y%m%d")))
      file.copy(dest, keep, overwrite = TRUE)
    }
    av_path(got$path); av_sym(got$symbol)
    showNotification(sprintf("Alpha Vantage %s loaded with key %d of %d: the bars after FRED's last date are added.", got$symbol, got$key_no, got$keys_n), duration = 8)
  })
  live_info <- reactiveVal(NULL)
  observeEvent(input$pair, live_info(NULL), ignoreInit = TRUE)
  observeEvent(input$live, {
    x <- tryCatch(av_live(input$pair, av_key(input$av_key)), error = function(e) { showNotification(conditionMessage(e), type = "error", duration = 12); NULL })
    if (is.null(x)) return()
    updateNumericInput(session, "price_now", value = x$rate)
    x$fetched <- format(Sys.time(), "%H:%M:%S"); live_info(x)
  })
  output$live_status <- renderUI({
    x <- live_info(); if (is.null(x)) return(NULL)
    p(class = "small", style = "color:#375623", sprintf("%s %s at %s %s (fetched %s ICT, key %d of %d)%s", x$symbol, format(x$rate, nsmall = 4), x$time, x$tz, x$fetched, x$key_no, x$keys_n,
      if (!is.na(x$bid) && !is.na(x$ask)) sprintf("; bid %s, ask %s", format(x$bid, nsmall = 4), format(x$ask, nsmall = 4)) else ""))
  })
  output$av_status <- renderUI({
    if (is.null(av_path())) return(NULL)
    ad <- attr(data(), "added")
    p(class = "small", style = "color:#375623", if (is.null(ad)) sprintf("Alpha Vantage %s loaded; no bars newer than the base file.", av_sym()) else
      sprintf("%d recent bar(s) added, %s to %s (%s).", ad$n, format(ad$from), format(ad$to), av_sym()))
  })
  data <- reactive({
    path <- if (!is.null(fred_path())) fred_path() else if (!is.null(input$csv)) input$csv$datapath else if (!is.null(input$demo) && nzchar(input$demo)) input$demo else NULL
    if ((is.null(path) || isTRUE(input$av_only)) && !is.null(av_path())) path <- av_path()      # Alpha Vantage alone: last 100 daily bars (CNH for the yuan)
    validate(need(!is.null(path), "Choose the pair (step 1), then download FRED (step 2) and get the recent prices (step 3), or load a CSV or a demo file."))
    tryCatch({
      df <- load_ohlc(path, input$pair, if (isTRUE(input$invert)) TRUE else NA)
      if (isTRUE(input$av_only) && !is.null(av_path())) { path <- av_path(); df <- load_ohlc(path, input$pair, NA) }
      if (!isTRUE(input$av_only) && !is.null(av_path()) && !identical(path, av_path()))
        df <- merge_recent(df, load_ohlc(av_path(), input$pair), sprintf("Alpha Vantage FX_DAILY (%s)", av_sym()))
      append_closes(df, input$pair, input$closes)
    }, error = function(e) validate(need(FALSE, conditionMessage(e))))
  })
  res <- reactive({
    tryCatch(analyse(data(), input$pair, input$view, entry = input$entry, k = input$k, lookback = input$lookback,
                     fixing = if (input$pair == "USDCNY") input$fixing else NA, price_now = input$price_now),
             error = function(e) validate(need(FALSE, conditionMessage(e))))
  })

  output$verdict <- renderUI({
    r <- res(); cls <- if (startsWith(r$verdict, "Enter")) "v-enter" else "v-wait"
    zl <- if (is.null(r$leg)) "No zone: no valid leg in the card's direction" else
      sprintf("%s ZONE: %s to %s   |   Entry %s   |   Stop %s   |   Target %s   |   Reward to risk %.2f",
              zone_word(r), fmt(r$fib_zone[1], r$pair), fmt(r$fib_zone[2], r$pair), fmt(r$plan$entry, r$pair),
              fmt(r$plan$stop, r$pair), fmt(r$plan$target, r$pair), r$plan$rr)
    div(class = paste("verdict", cls), paste("Verdict:", r$verdict),
        span(class = "small", sprintf("  (price used %s: %s; data to %s)", fmt(r$price_used, r$pair), r$price_source, format(as.Date(r$last_bar)))),
        div(style = "font-size:16px;margin-top:6px", zl),
        if (isTRUE(PAIRS[[r$pair]]$usd_base) && !is.null(r$leg)) {
          z <- sort(1 / r$fib_zone); g <- function(x) fmt_platform(x, r$pair); q <- function(x) formatC(x, format = "f", digits = platform_dp(r$pair))
          div(style = "font-size:16px;margin-top:4px", sprintf("On StockTrak (%s): zone %s to %s   |   Entry %s   |   Stop %s   |   Target %s   |   Price used %s",
                                                              platform_name(r$pair), q(z[1]), q(z[2]), g(r$plan$entry), g(r$plan$stop), g(r$plan$target), g(r$price_used)))
        })
  })

  output$chart <- renderPlotly({
    df <- data(); r <- res(); n <- nrow(df); s <- max(1, n - input$bars + 1); d <- df[s:n, ]
    flip <- isTRUE(input$show_platform) && isTRUE(PAIRS[[r$pair]]$usd_base)
    fl <- function(y) if (flip) 1 / y else y
    if (flip) { o <- d; d$open <- 1 / o$open; d$close <- 1 / o$close; d$high <- 1 / o$low; d$low <- 1 / o$high }
    shapes <- list()
    band <- function(lo, hi, col, op) list(type = "rect", xref = "paper", x0 = 0, x1 = 1, y0 = fl(lo), y1 = fl(hi), yref = "y",
                                           fillcolor = col, opacity = op, line = list(width = 0), layer = "below")
    hline <- function(y, col) list(type = "line", xref = "paper", x0 = 0, x1 = 1, y0 = fl(y), y1 = fl(y), yref = "y",
                                   line = list(color = col, dash = "dash", width = 1))
    if (nrow(r$zones)) for (i in seq_len(nrow(r$zones))) shapes[[length(shapes) + 1]] <- band(r$zones$low[i], r$zones$high[i], "#90A4AE", 0.3)
    if (!is.null(r$leg)) {
      shapes[[length(shapes) + 1]] <- band(r$fib_zone[1], r$fib_zone[2], "#FFD54F", 0.4)
      shapes <- c(shapes, list(hline(r$plan$entry, "#000000"), hline(r$plan$stop, "#C62828"), hline(r$plan$target, "#2E7D32")))
    }
    if (!is.null(r$fixing)) shapes <- c(shapes, list(hline(r$fixing$fixing, "#1565C0")))
    f <- function(x) if (flip) fmt_platform(x, r$pair) else fmt(x, r$pair)
    lab <- function(y, text, col, xa = 0.995, anchor = "right", ya = "bottom", size = 12, bold = TRUE, bg = "rgba(255,255,255,0.85)")
      list(x = xa, xref = "paper", y = fl(y), yref = "y", xanchor = anchor, yanchor = ya, showarrow = FALSE,
           text = if (bold) paste0("<b>", text, "</b>") else text, font = list(color = col, size = size), bgcolor = bg)
    ann <- list()
    if (nrow(r$zones)) for (i in seq_len(nrow(r$zones)))
      ann[[length(ann) + 1]] <- lab(r$zones$high[i], sprintf("%s %s-%s", if (r$zones$kind[i] == "support") "Support" else "Resistance",
                                                            f(r$zones$low[i]), f(r$zones$high[i])), "#546E7A", xa = 0.005, anchor = "left", size = 10, bold = FALSE)
    if (!is.null(r$leg)) {
      ann <- c(ann, list(
        lab(mean(r$fib_zone), sprintf("%s ZONE  %s to %s  (Fibonacci 38.2-61.8%%)", zone_word(r), f(r$fib_zone[1]), f(r$fib_zone[2])),
            "#7F6000", xa = 0.5, anchor = "center", ya = "middle", size = 13, bg = "rgba(255,213,79,0.85)"),
        lab(r$plan$entry, paste("ENTRY", f(r$plan$entry)), "#000000"),
        lab(r$plan$stop, paste("STOP", f(r$plan$stop)), "#C62828"),
        lab(r$plan$target, paste("TARGET", f(r$plan$target)), "#2E7D32")))
    }
    if (!is.null(r$fixing)) ann[[length(ann) + 1]] <- lab(r$fixing$fixing, paste("PBoC fixing", f(r$fixing$fixing)), "#1565C0", xa = 0.75)
    close_only <- isTRUE(attr(df, "close_only"))
    p1 <- (if (close_only) plot_ly(d, x = ~time, y = ~close, type = "scatter", mode = "lines", name = paste(r$pair, "daily rate (FRED)"),
                                   line = list(color = "#263238", width = 1.5)) else
      plot_ly(d, x = ~time, type = "candlestick", open = ~open, high = ~high, low = ~low, close = ~close, name = r$pair,
                  increasing = list(line = list(color = "#2E7D32")), decreasing = list(line = list(color = "#C62828")))) |>
      add_lines(x = d$time, y = fl(r$ema20_series[s:n]), name = "EMA20", line = list(color = "#1565C0", width = 1), inherit = FALSE) |>
      add_lines(x = d$time, y = fl(r$ema50_series[s:n]), name = "EMA50", line = list(color = "#6A1B9A", width = 1), inherit = FALSE) |>
      layout(shapes = shapes, annotations = ann, xaxis = list(rangeslider = list(visible = FALSE)),
             yaxis = list(title = if (flip) sprintf("%s (USD per 1 %s, as on StockTrak; higher = %s stronger)", platform_name(r$pair), r$foreign, r$foreign) else quote_title(r$pair)))
    p2 <- plot_ly(x = d$time, y = r$rsi_series[s:n], type = "scatter", mode = "lines", name = "RSI14", line = list(color = "#455A64")) |>
      layout(yaxis = list(range = c(0, 100), title = "RSI (14)"),
             shapes = list(list(type = "line", xref = "paper", x0 = 0, x1 = 1, y0 = 70, y1 = 70, line = list(color = "#B0BEC5")),
                           list(type = "line", xref = "paper", x0 = 0, x1 = 1, y0 = 30, y1 = 30, line = list(color = "#B0BEC5"))))
    subplot(p1, p2, nrows = 2, heights = c(0.75, 0.25), shareX = TRUE, titleY = TRUE) |>
      layout(title = list(text = sprintf("%s  last bar %s  verdict: %s  (made %s)", r$pair, format(r$last_bar), r$verdict, r$generated), font = list(size = 12)),
             showlegend = TRUE, legend = list(orientation = "h")) |>
      config(toImageButtonOptions = list(format = "png", filename = sprintf("%s_%s", r$pair, format(Sys.time(), "%Y%m%d_%H%M")), width = 1400, height = 800))
  })

  output$plan <- renderTable({
    r <- res(); if (is.null(r$leg)) return(data.frame(Item = "Plan", Value = "No valid leg: no zone"))
    p <- r$plan; f <- function(x) fmt(x, r$pair)
    data.frame(Item = c("Direction on screen", "Latest leg", sprintf("%s ZONE (Fibonacci 38.2 to 61.8%%)", zone_word(r)), "Entry", sprintf("Stop (%s ATR beyond 61.8%%)", format(p$buf)), "Target (end of leg)",
                        "Extensions 127.2% / 161.8%", "Reward to risk", "One ticket", "Loss at stop, per ticket", "Gain at target, per ticket", "Tickets within USD 10,000 limit"),
               Value = c(r$screen_direction, paste(f(r$leg$start), "to", f(r$leg$end)), paste(f(r$fib_zone[1]), "to", f(r$fib_zone[2])),
                         f(p$entry), f(p$stop), f(p$target), paste(f(r$targets[["t2"]]), "/", f(r$targets[["t3"]])), sprintf("%.2f", p$rr),
                         sprintf("%s %s (about USD %s)", format(p$ticket, big.mark = ",", scientific = FALSE), r$foreign, format(round(p$ticket_usd), big.mark = ",")),
                         sprintf("USD %s (incl. USD 20 fees)", format(round(p$loss_t), big.mark = ",")),
                         sprintf("USD %s (after USD 20 fees)", format(round(p$gain_t), big.mark = ",")), p$tickets))
  })
  output$tools <- renderUI({ r <- res(); if (is.null(r$tools)) p("None") else tags$ul(lapply(r$tools, tags$li)) })
  output$warnings <- renderUI({ r <- res(); if (!length(r$warnings)) p("None") else tags$ul(class = "warn", lapply(r$warnings, tags$li)) })

  output$manual <- renderTable({
    r <- res(); req(input$m_entry, input$m_stop, input$m_target)
    P <- PAIRS[[input$pair]]; side <- if (input$view == "foreign_up") 1 else -1; t <- input$m_tickets
    loss <- (-pnl_usd(input$pair, P$max_ticket, side, input$m_entry, input$m_stop) + 2 * FEE) * t
    gain <- (pnl_usd(input$pair, P$max_ticket, side, input$m_entry, input$m_target) - 2 * FEE) * t
    rr <- abs(input$m_target - input$m_entry) / abs(input$m_entry - input$m_stop)
    ok_dir <- sign(pnl_usd(input$pair, 1, side, input$m_entry, input$m_target)) > 0
    data.frame(Check = c("Target is in the card's direction", "Reward to risk", "Total loss at stop", "Total gain at target", "Within USD 10,000 limit"),
               Result = c(if (ok_dir) "yes" else "NO: check the direction (see Appendix C.1)", sprintf("%.2f %s", rr, if (rr >= MIN_RR) "(ok)" else "(below 1.5: no trade)"),
                          sprintf("USD %s", format(round(loss), big.mark = ",")), sprintf("USD %s", format(round(gain), big.mark = ",")),
                          if (loss <= LOSS_LIMIT) "yes" else "NO: fewer tickets"))
  })

  output$pos_side_ui <- renderUI({
    f <- PAIRS[[input$pair]]$foreign
    radioButtons("pos_side", "Position", setNames(c("1", "-1"), c(paste0("I bought ", f, " (the only way in: buy-only rule)"))))
  })
  output$pos_verdict <- renderUI({
    r <- res(); req(input$pos_side, input$pos_entry, input$pos_stop, input$pos_target, input$pos_tickets)
    price <- if (!is.na(input$pos_price)) input$pos_price else r$price_used
    o <- review_position(r, as.numeric(input$pos_side), input$pos_entry, input$pos_stop, input$pos_target, input$pos_tickets,
                         price, card_valid = input$pos_card, stop_at_entry = input$pos_stop_entry)
    cls <- if (o$verdict %in% c("Close")) "background:#FFC7CE;color:#9C0006" else if (o$verdict %in% c("Add", "Take profit", "Trim", "Move stop to entry")) "background:#E2EFDA;color:#375623" else "background:#FFF2CC;color:#7F6000"
    tagList(div(style = paste("font-size:22px;font-weight:bold;padding:10px;border-radius:6px;", cls), paste("Position:", o$verdict)),
            p(tags$b("Why: "), o$reason), p(tags$b("Do: "), o$action),
            p(sprintf("Price used: %s%s | Progress: %s | Open P&L about USD %s | Loss if stopped now about USD %s (fees assumed USD 10 each way)",
                      fmt(price, r$pair), if (is.na(input$pos_price)) paste0(" (", r$price_source, ")") else "",
                      if (is.na(o$R)) "n/a" else sprintf("%.1fR", o$R), format(round(o$open_pnl), big.mark = ","), format(round(o$loss_at_stop), big.mark = ","))))
  })
  output$pos_table <- renderTable({
    req(input$pos_log); r <- res()
    tl <- utils::read.csv(input$pos_log$datapath, stringsAsFactors = FALSE, check.names = FALSE)
    need <- c("id", "pair", "side", "deal_ccy", "amount", "price", "stop", "target", "status")
    validate(need(all(need %in% names(tl)), "This does not look like a trade-log file (see trading/trade-log/README.md)."))
    tl <- tl[toupper(tl$status) == "OPEN" & gsub("[^A-Z]", "", toupper(tl$pair)) == r$pair & toupper(tl$deal_ccy) == r$foreign, ]
    validate(need(nrow(tl) > 0, paste("No OPEN positions in", r$pair, "in this file.")))
    price <- if (!is.na(input$pos_price)) input$pos_price else r$price_used
    do.call(rbind, lapply(seq_len(nrow(tl)), function(i) {
      side <- if (toupper(tl$side[i]) %in% c("BUY", "COVER")) 1 else -1
      tk <- max(1, round(num(tl$amount[i]) / PAIRS[[r$pair]]$max_ticket, 2))
      o <- review_position(r, side, num(tl$price[i]), num(tl$stop[i]), num(tl$target[i]), tk, price)
      data.frame(id = tl$id[i], position = paste(toupper(tl$side[i]), tl$amount[i], tl$deal_ccy[i]), entry = tl$price[i],
                 stop = tl$stop[i], target = tl$target[i], verdict = o$verdict, action = o$action, check.names = FALSE)
    }))
  })
  output$zones <- renderDT({
    r <- res(); z <- r$zones; if (!nrow(z)) return(datatable(data.frame(Note = "No zones")))
    z$low <- fmt(z$low, r$pair); z$high <- fmt(z$high, r$pair); z$mid <- fmt(z$mid, r$pair)
    datatable(z, rownames = FALSE, options = list(dom = "t", pageLength = 20))
  })
  pos_obj <- reactive({
    r <- res()
    if (is.null(input$pos_side) || any(is.na(c(input$pos_entry, input$pos_stop, input$pos_target, input$pos_tickets)))) return(NULL)
    price <- if (!is.na(input$pos_price)) input$pos_price else r$price_used
    o <- review_position(r, as.numeric(input$pos_side), input$pos_entry, input$pos_stop, input$pos_target, input$pos_tickets,
                         price, card_valid = input$pos_card, stop_at_entry = input$pos_stop_entry)
    o$desc <- sprintf("%s %s, %d ticket(s) from %s, stop %s, target %s", if (input$pos_side == "1") "long" else "short", r$foreign,
                      as.integer(input$pos_tickets), fmt(input$pos_entry, r$pair), fmt(input$pos_stop, r$pair), fmt(input$pos_target, r$pair))
    o
  })
  output$report_html <- renderUI({
    md <- report_md(res(), pos_obj())
    md <- sub("\n## Paste into Claude.*$", "", md)
    shiny::markdown(md)
  })
  output$figures <- renderText(figures_block(res(), pos_obj()))
  output$logfield <- renderText(trade_log_field(res()))
  output$dl_md <- downloadHandler(filename = function() sprintf("%s_%s.md", input$pair, format(Sys.time(), "%Y%m%d_%H%M")),
                                  content = function(file) writeLines(report_md(res(), pos_obj()), file))
}

shinyApp(ui, server)

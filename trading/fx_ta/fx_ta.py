#!/usr/bin/env python3
"""FX technical analysis: buy and sell zones under a macro view (ASM3 team plan, section 6.5).

Python twin of the RStudio app (`trading/app/`); both implement the same rules, so a
Claude session (no R) and a member in RStudio get the same levels from the same file.

Usage
  python3 trading/fx_ta/fx_ta.py --csv trading/charts/USDJPY_daily.csv --pair USDJPY \
      --view foreign_up [--entry 158.0] [--fixing 6.70] [--out analysis/] [--png]

--view is the card's direction for the NON-USD currency:
  foreign_up   = the non-USD currency strengthens (EUR/USD up, or USD/JPY down)
  foreign_down = the non-USD currency weakens

Input: any OHLC export with a date or time column and open, high, low, close (or "price")
columns, in any order and case (TradingView, Investing.com and similar). Rows are sorted by time.

Rules (team plan 6.5): EMA 20 and 50 trend filter; Wilder ATR 14 and RSI 14; pivots k bars each
side; support and resistance zones cluster pivots within 0.5 ATR and are at least 0.25 ATR wide;
Fibonacci 38.2 to 61.8% of the latest completed leg in the view's direction; a zone is valid when
at least two tools agree; stop 0.5 ATR beyond the 61.8% level; target 1 = end of the leg, target 2
and 3 = 127.2% and 161.8% extensions; reward to risk at least 1.5; USD 10 fee per ticket each way
(assumed); thesis loss limit USD 10,000. Nothing here is a forecast: it describes past prices.
"""
import argparse, json, math, os, re, sys
from datetime import datetime, timezone

import pandas as pd

PAIRS = {  # pair: (foreign currency, usd_is_base, max ticket in foreign currency, pip)
    "EURUSD": ("EUR", False, 50_000, 0.0001),
    "GBPUSD": ("GBP", False, 50_000, 0.0001),
    "AUDUSD": ("AUD", False, 100_000, 0.0001),
    "USDJPY": ("JPY", True, 15_000_000, 0.01),
    "USDCNY": ("CNY", True, 500_000, 0.0001),
}
FEE = 10.0
FRED = {"USDCNY": "DEXCHUS", "USDJPY": "DEXJPUS", "EURUSD": "DEXUSEU", "GBPUSD": "DEXUSUK", "AUDUSD": "DEXUSAL"}
FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={}"
LOSS_LIMIT = 10_000.0
# Alpha Vantage (free key, FX_DAILY): fills FRED's one-week gap with real daily open/high/low/close.
# Free keys: 25 requests a day, 5 a minute, last 100 daily bars. Key from ALPHAVANTAGE_API_KEY or ~/.alphavantage_key.
AV_URL = ("https://www.alphavantage.co/query?function=FX_DAILY&from_symbol={}&to_symbol={}"
          "&outputsize=compact&datatype=csv&apikey={}")
AV_KEY_FILE = os.path.join(os.path.expanduser("~"), ".alphavantage_key")
MIN_RR = 1.5


# ---------------- loading ----------------
def _num(s):
    if s is None or (isinstance(s, float) and math.isnan(s)):
        return math.nan
    t = re.sub(r"[^0-9.\-eE]", "", str(s).replace(",", ""))
    try:
        return float(t)
    except ValueError:
        return math.nan


def _read_any(path):
    """Read CSV or semicolon files, skipping title lines before the header (TradingView scans)."""
    lines = open(path, encoding="utf-8-sig", errors="replace").read().splitlines()
    sep = ";" if sum(l.count(";") for l in lines[:5]) > sum(l.count(",") for l in lines[:5]) else ","
    keys = ("time", "date", "observation_date", "timestamp")
    start = next((i for i, l in enumerate(lines[:10]) if any(k in l.lower() for k in keys) and l.count(sep) >= 1), 0)
    title = " ".join(lines[:start]).strip()
    from io import StringIO
    return pd.read_csv(StringIO("\n".join(lines[start:])), sep=sep), title


def load_ohlc(path, pair=None, invert=None):
    df, title = _read_any(path)
    cols = {c.lower().strip().strip('"'): c for c in df.columns}

    def pick(*names):
        for n in names:
            if n in cols:
                return cols[n]
        return None

    tcol = pick("time", "date", "datetime", "timestamp", "timestamp utc", "date/time", "gmt time", "local time", "data", "observation_date")
    ccol = pick("close", "price", "last", "adj close", "zamkniecie")
    ocol, hcol, lcol = pick("open", "otwarcie"), pick("high", "najwyzszy"), pick("low", "najnizszy")
    others = [c for c in df.columns if c != tcol]
    if tcol and not ccol and len(others) == 1:      # one value per day (FRED, Fed H.10)
        ccol = others[0]
    if not (tcol and ccol):
        raise SystemExit(f"Need a time column and a close (or single value) column; found {list(df.columns)}")
    close_only = not (hcol and lcol)
    if close_only:
        hcol = lcol = ocol = ccol
    out = pd.DataFrame()
    raw_t = df[tcol]
    if pd.api.types.is_numeric_dtype(raw_t):
        unit = "ms" if raw_t.max() > 1e11 else "s"
        out["time"] = pd.to_datetime(raw_t, unit=unit, utc=True).dt.tz_localize(None)
    else:
        txt = raw_t.astype(str).str.replace(r"\s*GMT[+-]\d{4}$", "", regex=True)
        if txt.str.match(r"^\d{2}\.\d{2}\.\d{4}").all():   # Dukascopy: DD.MM.YYYY HH:MM:SS.fff
            out["time"] = pd.to_datetime(txt, format="%d.%m.%Y %H:%M:%S.%f", errors="coerce")
        else:
            out["time"] = pd.to_datetime(txt, utc=True, errors="coerce", format="mixed").dt.tz_localize(None)
    out["high"] = df[hcol].map(_num)
    out["low"] = df[lcol].map(_num)
    out["close"] = df[ccol].map(_num)
    out["open"] = df[ocol].map(_num) if ocol else out["close"].shift(1).fillna(out["close"])
    out = out.dropna(subset=["time", "high", "low", "close"]).sort_values("time").reset_index(drop=True)
    out = out[["time", "open", "high", "low", "close"]]
    # inverted quotes (for example CNH/USD 0.14 or JPY/USD 0.0063 instead of USD/CNY 7.0 or USD/JPY 158)
    usd_base = bool(pair and PAIRS.get(pair.upper().replace("/", ""), (None, False))[1])
    if usd_base:
        invert = bool(out["close"].median() < 1)   # USD/JPY and USD/CNY are always above 1: the scale decides, not the flag
    if invert is None:
        invert = False
    if invert:
        o, h, l, c = 1 / out["open"], 1 / out["low"], 1 / out["high"], 1 / out["close"]
        out = out.assign(open=o, high=h, low=l, close=c)
    out.attrs["close_only"] = close_only
    out.attrs["inverted"] = bool(invert)
    out.attrs["title"] = title
    return out


def av_symbols(pair):
    pair = pair.upper().replace("/", "")
    return [("USD", "CNH"), ("USD", "CNY")] if pair == "USDCNY" else [(pair[:3], pair[3:])]   # StockTrak trades CNH


AV_TEAM_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "alphavantage_keys.txt")  # shared team keys


def split_keys(x):
    if isinstance(x, (list, tuple)):
        x = ",".join(x)
    x = "\n".join(l for l in str(x or "").splitlines() if not l.strip().startswith("#"))
    out = []
    for k in re.split(r"[,;\s]+", x or ""):
        if k and k not in out:
            out.append(k)
    return out


AV_SPENT_FILE = os.path.join(os.path.expanduser("~"), ".alphavantage_spent.txt")   # "yyyy-mm-dd key": keys at their daily limit


def av_key(typed=""):
    """All keys form one pool, tried in order: typed, environment, saved on this computer, then the team file."""
    k = []
    if typed and typed.strip():
        k += split_keys(typed)
    if os.environ.get("ALPHAVANTAGE_API_KEY"):
        k += split_keys(os.environ["ALPHAVANTAGE_API_KEY"])
    for fp in (AV_KEY_FILE, AV_TEAM_FILE):
        if os.path.exists(fp):
            with open(fp, encoding="utf-8") as f:
                k += split_keys(f.read())
    return split_keys(k)


AV_IP_MSG = ("Alpha Vantage: two keys in a row are at their daily limit, so this network (IP address) has probably used its free quota; "
             "more keys from the same connection will not help. Use today's saved file, type the price from StockTrak, or try another network.")


def av_today():
    return datetime.utcnow().strftime("%Y-%m-%d")


def av_spent():
    if not os.path.exists(AV_SPENT_FILE):
        return []
    with open(AV_SPENT_FILE, encoding="utf-8") as f:
        return [l.split(None, 1)[1].strip() for l in f if l.startswith(av_today()) and len(l.split()) > 1]


def av_mark_spent(key):
    try:
        with open(AV_SPENT_FILE, "a", encoding="utf-8") as f:
            f.write(f"{av_today()} {key}\n")
    except OSError:
        pass


def av_is_limit(msg):
    return bool(re.search(r"rate limit|requests per day|per minute|premium|higher API call frequency|Thank you for using", msg or "", re.I))


def av_order(keys):
    keys = split_keys(keys)
    sp = set(av_spent())
    return [k for k in keys if k not in sp] + [k for k in keys if k in sp]


def av_check(path):
    """A JSON reply instead of CSV carries the service's message (rate limit, bad key, unknown symbol)."""
    with open(path, encoding="utf-8", errors="replace") as f:
        first = " ".join(f.readline().strip() for _ in range(6)).strip()
    if not first.startswith("{"):
        return None
    m = re.search(r'"(Note|Information|Error Message)"\s*:\s*"([^"]*)', first)
    return m.group(2) if m else first


def av_fetch(pair, keys, dest):
    import urllib.request
    keys = av_order(keys)
    if not keys:
        raise SystemExit("No Alpha Vantage key: get a free one at https://www.alphavantage.co/support/#api-key")
    msg = None
    lim = 0
    for ki, key in enumerate(keys, 1):
        if lim >= 2:
            raise SystemExit(AV_IP_MSG + " Last reply: " + str(msg))
        for fr, to in av_symbols(pair):
            urllib.request.urlretrieve(AV_URL.format(fr, to, key), dest)
            msg = av_check(dest)
            if msg is None:
                return {"path": dest, "symbol": f"{fr}/{to}", "key_no": ki, "keys_n": len(keys)}
            if av_is_limit(msg):
                av_mark_spent(key)
                lim += 1
                break                      # this key is at its limit: next key
            if not re.search(r"Invalid API call|symbol", msg, re.I):
                break                      # bad key: next key
        if not av_is_limit(msg) and re.search(r"Invalid API call|symbol", msg, re.I) and not re.search(r"apikey", msg, re.I):
            break                          # the symbol is not served
    raise SystemExit(f"Alpha Vantage ({len(keys)} key(s) tried, all at their limit or refused): {msg}")


AV_LIVE_URL = "https://www.alphavantage.co/query?function=CURRENCY_EXCHANGE_RATE&from_currency={}&to_currency={}&apikey={}"


def parse_live(txt):
    def g(k):
        m = re.search(r'"[0-9]+\. ' + k + r'"\s*:\s*"([^"]*)"', txt)
        return m.group(1) if m else None
    try:
        rate = float(g("Exchange Rate"))
    except (TypeError, ValueError):
        return None
    num = lambda v: float(v) if v not in (None, "", "-") else None
    return {"rate": rate, "bid": num(g("Bid Price")), "ask": num(g("Ask Price")), "time": g("Last Refreshed"), "tz": g("Time Zone")}


def av_live(pair, keys):
    """Live rate (Alpha Vantage CURRENCY_EXCHANGE_RATE) in the pair's market convention (USD/CNH for the yuan)."""
    import urllib.request
    keys = av_order(keys)
    if not keys:
        raise SystemExit("No Alpha Vantage key")
    msg = None
    lim = 0
    for key in keys:
        if lim >= 2:
            raise SystemExit(AV_IP_MSG + " Last reply: " + str(msg))
        for fr, to in av_symbols(pair):
            txt = urllib.request.urlopen(AV_LIVE_URL.format(fr, to, key), timeout=20).read().decode("utf-8", "replace")
            x = parse_live(txt)
            if x:
                x["symbol"] = f"{fr}/{to}"
                return x
            m = re.search(r'"(Note|Information|Error Message)"\s*:\s*"([^"]*)', txt)
            msg = m.group(2) if m else txt[:200]
            if av_is_limit(msg):
                av_mark_spent(key)
                lim += 1
                break
            if not re.search(r"Invalid API call|symbol", msg, re.I):
                break
    raise SystemExit(f"Alpha Vantage live rate: {msg}")


def merge_recent(base, recent, source):
    """Appends the recent bars dated after the base file's last bar; the base keeps its history and flags."""
    last = base["time"].iloc[-1]
    add = recent[recent["time"] > last][["time", "open", "high", "low", "close"]].copy()
    if add.empty:
        return base
    lastc = base["close"].iloc[-1]
    ratio = add["close"].median() / lastc
    if ratio < 0.8 or ratio > 1.25:
        if abs((1 / add["close"]).median() / lastc - 1) < 0.2:
            o, h, l, c = 1 / add["open"], 1 / add["low"], 1 / add["high"], 1 / add["close"]
            add = add.assign(open=o, high=h, low=l, close=c)
            source += " (flipped to match the file)"
        else:
            raise SystemExit(f"The recent prices (about {add['close'].median():.4f}) do not match the file's last close ({lastc:.4f}): "
                             "check the pair and the 'quoted the other way round' box.")
    add.iloc[0, add.columns.get_loc("open")] = base["close"].iloc[-1]
    attrs = dict(base.attrs)
    out = pd.concat([base[["time", "open", "high", "low", "close"]], add], ignore_index=True)
    out.attrs.update(attrs)
    out.attrs["added"] = {"n": len(add), "from": str(add["time"].iloc[0].date()), "to": str(add["time"].iloc[-1].date()),
                          "base_last": str(last.date()), "source": source}
    return out


def append_closes(df, pair, txt):
    """FRED (Fed H.10) updates weekly with about a week's lag, so members add the recent daily closes by hand
    (TradingView daily close or the StockTrak quote): "YYYY-MM-DD price", separated by new lines or ';'.
    Prices below 1 on a USD-base pair (CNH/USD, JPY/USD) are flipped. Only dates after the last bar are added."""
    if not txt or not str(txt).strip():
        return df
    import re
    pair = pair.upper().replace("/", "")
    usd_base = PAIRS[pair][1]
    attrs = dict(df.attrs)
    last = df["time"].iloc[-1]
    rows = {}
    for x in [t.strip() for t in re.split(r"[\n;]+", str(txt)) if t.strip()]:
        m = re.match(r"^(\d{4}-\d{2}-\d{2})[ ,=\t]+([0-9.]+)$", x)
        if not m:
            raise SystemExit(f"Could not read the added close: '{x}' (use YYYY-MM-DD price)")
        d = pd.Timestamp(m.group(1))
        v = float(m.group(2))
        if usd_base and v < 1:
            v = 1 / v
        if d > last:
            rows[d] = v
    if not rows:
        return df
    ds = sorted(rows)
    closes = [rows[d] for d in ds]
    opens = [df["close"].iloc[-1]] + closes[:-1]
    add = pd.DataFrame({"time": ds, "open": opens, "high": closes, "low": closes, "close": closes})
    out = pd.concat([df[["time", "open", "high", "low", "close"]], add], ignore_index=True)
    out.attrs.update(attrs)
    prev = attrs.get("added")
    out.attrs["added"] = ({"n": len(ds), "from": str(ds[0].date()), "to": str(ds[-1].date()), "base_last": str(last.date()),
                           "source": "typed by hand (TradingView or StockTrak)"} if not prev else
                          {"n": prev["n"] + len(ds), "from": prev["from"], "to": str(ds[-1].date()), "base_last": prev["base_last"],
                           "source": prev["source"] + " and typed by hand"})
    return out


# ---------------- indicators ----------------
def ema(x, n):
    out = [math.nan] * len(x)
    if len(x) < n:
        return out
    a = 2.0 / (n + 1)
    prev = sum(x[:n]) / n
    out[n - 1] = prev
    for i in range(n, len(x)):
        prev = a * x[i] + (1 - a) * prev
        out[i] = prev
    return out


def atr(h, l, c, n=14):
    tr = [h[0] - l[0]] + [max(h[i] - l[i], abs(h[i] - c[i - 1]), abs(l[i] - c[i - 1])) for i in range(1, len(c))]
    out = [math.nan] * len(c)
    if len(c) < n:
        return out
    prev = sum(tr[:n]) / n
    out[n - 1] = prev
    for i in range(n, len(c)):
        prev = (prev * (n - 1) + tr[i]) / n
        out[i] = prev
    return out


def rsi(c, n=14):
    out = [math.nan] * len(c)
    if len(c) <= n:
        return out
    gains = [max(c[i] - c[i - 1], 0) for i in range(1, len(c))]
    losses = [max(c[i - 1] - c[i], 0) for i in range(1, len(c))]
    ag, al = sum(gains[:n]) / n, sum(losses[:n]) / n
    out[n] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
    for i in range(n + 1, len(c)):
        ag = (ag * (n - 1) + gains[i - 1]) / n
        al = (al * (n - 1) + losses[i - 1]) / n
        out[i] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
    return out


def pivots(h, l, k=3):
    """Pivot highs and lows confirmed by k bars on each side. Returns lists of (index, price)."""
    ph, pl = [], []
    for i in range(k, len(h) - k):
        win_h = h[i - k:i + k + 1]
        win_l = l[i - k:i + k + 1]
        if h[i] == max(win_h) and win_h.count(h[i]) == 1:
            ph.append((i, h[i]))
        if l[i] == min(win_l) and win_l.count(l[i]) == 1:
            pl.append((i, l[i]))
    return ph, pl


def sr_zones(ph, pl, a, last_close, lookback_start, max_zones=6):
    pts = sorted([p for i, p in ph + pl if i >= lookback_start])
    if not pts:
        return []
    tol = 0.5 * a
    groups, cur = [], [pts[0]]
    for p in pts[1:]:
        if p - cur[-1] <= tol:
            cur.append(p)
        else:
            groups.append(cur)
            cur = [p]
    groups.append(cur)
    zones = []
    for g in groups:
        mid = sum(g) / len(g)
        half = max(0.125 * a, (max(g) - min(g)) / 2)
        zones.append({"low": mid - half, "high": mid + half, "mid": mid, "touches": len(g),
                      "kind": "support" if mid < last_close else "resistance"})
    zones.sort(key=lambda z: (-z["touches"], abs(z["mid"] - last_close)))
    zones = zones[:max_zones]
    return sorted(zones, key=lambda z: z["mid"])


def latest_leg(ph, pl, closes, a, base_up, window=40, min_atr=1.5):
    """Latest valid leg in the base currency's direction (screen terms).

    Up leg: end = a recent pivot high; start = the lowest pivot low within `window` bars before it.
    Down leg mirrors this. The leg must be at least `min_atr` ATR long, and it is broken (skipped)
    if any later close goes beyond its start. Returns None when no valid leg exists."""
    ends = ph if base_up else pl
    starts = pl if base_up else ph
    for e_i, e_p in reversed(ends):
        cand = [(i, p) for i, p in starts if e_i - window <= i < e_i]
        if not cand:
            continue
        s_i, s_p = (min if base_up else max)(cand, key=lambda t: t[1])
        if abs(e_p - s_p) < min_atr * a or (base_up and s_p >= e_p) or (not base_up and s_p <= e_p):
            continue
        # the end must be the extreme of the leg: no higher high (up) or lower low (down) between start and end
        between = [p for i, p in ends if s_i < i < e_i]
        if (base_up and any(p > e_p for p in between)) or ((not base_up) and any(p < e_p for p in between)):
            continue
        later = closes[e_i + 1:]
        if (base_up and any(x < s_p for x in later)) or (not base_up and any(x > s_p for x in later)):
            continue
        return {"start_i": s_i, "start": s_p, "end_i": e_i, "end": e_p}
    return None


# ---------------- money ----------------
def usd_value(pair, amount_foreign, rate):
    foreign, usd_base, _, _ = PAIRS[pair]
    return amount_foreign / rate if usd_base else amount_foreign * rate


def pnl_usd(pair, amount_foreign, side_foreign, entry, exit_):
    return side_foreign * (usd_value(pair, amount_foreign, exit_) - usd_value(pair, amount_foreign, entry))


# ---------------- analysis ----------------
def analyse(df, pair, view, entry=None, k=3, lookback=120, fixing=None, band=0.02, price_now=None):
    pair = pair.upper().replace("/", "")
    if pair not in PAIRS:
        raise SystemExit(f"Pair must be one of {list(PAIRS)}")
    foreign, usd_base, max_ticket, pip = PAIRS[pair]
    foreign_up = view == "foreign_up"
    base_up = foreign_up != usd_base          # the number on screen goes up?
    side_foreign = 1 if foreign_up else -1

    h, l, c = df["high"].tolist(), df["low"].tolist(), df["close"].tolist()
    e20, e50 = ema(c, 20), ema(c, 50)
    a14, r14 = atr(h, l, c), rsi(c)
    n = len(c)
    last = n - 1
    A = a14[last]
    if n < 60 or math.isnan(A):
        raise SystemExit(f"Need at least 60 bars; got {n}. Load more history before exporting (about 200 daily bars is ideal).")
    ph, pl = pivots(h, l, k)
    zones = sr_zones(ph, pl, A, c[last], max(0, n - lookback))
    leg = latest_leg(ph, pl, c, A, base_up)

    res = {
        "pair": pair, "foreign": foreign, "view": view,
        "screen_direction": "number up" if base_up else "number down",
        "bars": n, "first_bar": str(df["time"].iloc[0]), "last_bar": str(df["time"].iloc[last]),
        "last_close": c[last], "ema20": e20[last], "ema50": e50[last], "atr14": A, "rsi14": r14[last],
        "zones": zones, "leg": leg, "warnings": [],
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"),
    }
    if df.attrs.get("inverted"):
        res["warnings"].append(f"The file was quoted the other way round ({df.attrs.get('title') or 'inverse quote'}); prices were inverted (1/price, high and low swapped) to {pair[:3]}/{pair[3:]}.")
    if "CNH" in (df.attrs.get("title") or "").upper() or "OFFSHORE" in (df.attrs.get("title") or "").upper():
        res["warnings"].append("Offshore yuan (CNH) data: close to, but not the same as, the onshore CNY the platform trades. Check levels against the platform price.")
    if df.attrs.get("close_only"):
        res["close_only"] = True
        res["warnings"].append("Close-only data (one rate per day, FRED or Fed H.10): ATR is the average daily close-to-close move and swings use closes, so zones are rougher and the stop buffer is 1.0 ATR instead of 0.5. Draw the final levels on the live TradingView chart.")
    ad = df.attrs.get("added")
    res["added_closes"] = int(ad["n"]) if ad else 0
    if ad:
        res["warnings"].append(f"{ad['n']} recent bar(s) added ({ad['from']} to {ad['to']}) after the file's last bar ({ad['base_last']}), from {ad['source']}. They are not FRED data, so small source differences are possible (CNH against onshore CNY, different closing times).")
    age = (datetime.now() - df["time"].iloc[last].to_pydatetime()).days
    res["data_age_days"] = age
    if price_now is not None and usd_base and price_now < 1:     # typed as CNH/USD (0.149) or JPY/USD: flip to USD/CNY or USD/JPY
        res["warnings"].append(f"Today's price {price_now} looks quoted the other way round (for example StockTrak's CNH/USD); used 1/price = {1 / price_now:.{dp(pip)}f}.")
        price_now = 1 / price_now
    px = price_now if price_now is not None else c[last]
    res["price_used"] = px
    res["price_source"] = "today's price (entered)" if price_now is not None else f"last close {df['time'].iloc[last].date()}"
    if age > 3:
        if price_now is not None:
            res["warnings"].append(f"Zones use data to {df['time'].iloc[last].date()} ({age} days old; FRED updates weekly). The verdict uses today's price you entered.")
        else:
            res["warnings"].append(f"The last bar is {age} days old (FRED and the Fed H.10 update weekly). Enter today's price from TradingView or StockTrak: the verdict below uses the last bar, not today's price.")
    trend_up = e20[last] > e50[last] and c[last] > e50[last]
    trend_down = e20[last] < e50[last] and c[last] < e50[last]
    res["trend"] = "up" if trend_up else "down" if trend_down else "mixed"
    res["trend_agrees"] = (trend_up and base_up) or (trend_down and not base_up)

    if leg is None:
        res["warnings"].append("No valid leg in the card's direction (none at least 1.5 ATR long, or price has gone back beyond its start): no Fibonacci zone. Wait.")
        res["verdict"] = "Wait"
        return res
    leg["start_date"] = str(df["time"].iloc[leg["start_i"]].date())
    leg["end_date"] = str(df["time"].iloc[leg["end_i"]].date())
    leg["bars"] = leg["end_i"] - leg["start_i"]
    leg["bars_since_end"] = last - leg["end_i"]
    if leg["bars"] < 10 or leg["bars"] > 40:
        res["warnings"].append(f"The leg is {leg['bars']} trading days long, outside the 10-40 day guideline ({'short: thin zone, small target' if leg['bars'] < 10 else 'long: the zone may not be reached inside the window'}).")
    R = abs(leg["end"] - leg["start"])
    sgn = 1 if base_up else -1  # leg direction in screen terms
    lvl = lambda f: leg["end"] - sgn * f * R           # retracement
    ext = lambda f: leg["start"] + sgn * f * R          # extension
    fib = {"38.2": lvl(0.382), "50.0": lvl(0.5), "61.8": lvl(0.618)}
    zlo, zhi = sorted([fib["38.2"], fib["61.8"]])
    res["fib"] = fib
    res["fib_zone"] = [zlo, zhi]
    res["targets"] = {"t1_leg_end": leg["end"], "t2_127": ext(1.272), "t3_162": ext(1.618)}

    tools = ["Fibonacci 38.2-61.8%"]
    sr_hit = [z for z in zones if z["high"] >= zlo and z["low"] <= zhi]
    if sr_hit:
        tools.append(f"{'support' if base_up else 'resistance'} zone {sr_hit[0]['low']:.{dp(pip)}f}-{sr_hit[0]['high']:.{dp(pip)}f} ({sr_hit[0]['touches']} touches)")
    for name, v in (("EMA20", e20[last]), ("EMA50", e50[last])):
        if zlo <= v <= zhi:
            tools.append(f"{name} {v:.{dp(pip)}f}")
    res["tools_agreeing"] = tools
    res["confluence_ok"] = len(tools) >= 2

    e = entry if entry is not None else fib["50.0"]
    buf = 1.0 if df.attrs.get("close_only") else 0.5   # close-only ATR understates the daily range
    stop = fib["61.8"] - sgn * buf * A
    tgt = leg["end"]
    risk_pts, reward_pts = abs(e - stop), abs(tgt - e)
    rr = reward_pts / risk_pts if risk_pts else math.nan
    loss_t = -pnl_usd(pair, max_ticket, side_foreign, e, stop) + 2 * FEE
    gain_t = pnl_usd(pair, max_ticket, side_foreign, e, tgt) - 2 * FEE
    tickets = max(0, min(4, int(LOSS_LIMIT // loss_t))) if loss_t > 0 else 0
    res["plan"] = {
        "entry": e, "stop": stop, "target": tgt, "reward_to_risk": rr,
        "ticket_foreign": max_ticket, "ticket_usd_at_entry": usd_value(pair, max_ticket, e),
        "loss_per_ticket_usd": loss_t, "gain_per_ticket_usd": gain_t,
        "max_tickets_within_limit": tickets, "fee_assumed_usd": FEE, "stop_buffer_atr": buf,
    }
    in_zone = zlo <= px <= zhi
    res["price_vs_zone"] = "inside" if in_zone else ("above" if px > zhi else "below")
    if (base_up and px > leg["end"]) or ((not base_up) and px < leg["end"]):
        res["warnings"].append("Price is already beyond the end of the leg: the move has extended; wait for a new swing before using these levels.")
    res["price_in_zone"] = in_zone
    rsi_block = (base_up and r14[last] > 70) or ((not base_up) and r14[last] < 30)
    if rsi_block:
        res["warnings"].append(f"RSI {r14[last]:.0f} is stretched in the trade's direction: no new entry.")
    if not res["trend_agrees"]:
        res["warnings"].append("Trend filter disagrees with the card: half size or wait.")
    if rr < MIN_RR:
        res["warnings"].append(f"Reward to risk {rr:.2f} is below {MIN_RR}: no trade at this entry.")
    if fixing:
        lo_b, hi_b = fixing * (1 - band), fixing * (1 + band)
        res["fixing"] = {"fixing": fixing, "band_low": lo_b, "band_high": hi_b,
                         "close_vs_fixing_pct": (c[last] / fixing - 1) * 100}
        if pair == "USDCNY":
            res["warnings"].append("USD/CNY is managed around the fixing: judge zones by distance from the fixing first.")

    if not foreign_up:
        # buy-only rule (author, 2 Dec 2026): no shorting, so a weaker-currency card means no new trade, only exits
        res["verdict"] = (f"Exit: sell speculative {foreign} you hold (no new trade: buy only)" if in_zone
                          else f"No new trade (buy only): sell speculative {foreign} you hold, best inside the zone")
    elif not res["confluence_ok"] or rr < MIN_RR or rsi_block:
        res["verdict"] = "Wait"
    elif in_zone:
        res["verdict"] = f"Enter: buy {foreign}"
        if not res["trend_agrees"]:
            res["verdict"] += " (half size)"
    else:
        res["verdict"] = "Wait for zone"
    return res


def dp(pip):
    return 3 if pip == 0.01 else 5


def zone_word(r):
    return ("BUY " if r["view"] == "foreign_up" else "SELL (exit) ") + r["foreign"]


def price_vs_zone_text(r):
    if not r.get("leg"):
        return "no zone"
    pos = r["price_vs_zone"]
    if pos == "inside":
        return "inside the zone"
    # is the zone still ahead (price must retrace to it) or has price gone through it towards the stop?
    toward_target = (pos == "below") == (r["screen_direction"] == "number down")
    return f"{pos} the zone ({'not yet pulled back into it' if toward_target else 'through the zone, towards the stop'})"


def figures_block(r, pos=None):
    """Compact key: value block for pasting into Claude (fx-ta-analysis skill reads it)."""
    P = PAIRS[r["pair"]]; p_ = dp(P[3]); f = lambda v: "n/a" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{v:.{p_}f}"
    b, q = r["pair"][:3], r["pair"][3:]
    L = ["=== ZONE REPORT FOR CLAUDE (fx-ta-analysis) ===",
         "report_version: 1",
         f"generated: {r['generated_utc']} UTC",
         f"pair: {b}/{q} ({q} per 1 {b})",
         f"card_view: {r['foreign']} {'stronger' if r['view']=='foreign_up' else 'weaker'} ({('buy ' if r['view']=='foreign_up' else 'sell (exit only) ') + r['foreign']}; screen {r['screen_direction']})",
         f"data: {'close only (FRED/H.10)' if r.get('close_only') else 'OHLC'} | bars {r['bars']} | last_bar {r['last_bar'][:10]} | data_age_days {r['data_age_days']} | added_closes {r.get('added_closes', 0)}",
         f"last_close: {f(r['last_close'])}",
         f"price_used: {f(r['price_used'])} ({r['price_source']})",
         f"trend: {r['trend']} | ema20 {f(r['ema20'])} | ema50 {f(r['ema50'])} | agrees_with_card {'yes' if r['trend_agrees'] else 'no'}",
         f"atr14: {f(r['atr14'])} | rsi14: {r['rsi14']:.1f}"]
    if r.get("leg"):
        lg, pl = r["leg"], r["plan"]
        L += [f"leg: {f(lg['start'])} ({lg['start_date']}) -> {f(lg['end'])} ({lg['end_date']}) | {lg['bars']} trading days | {lg['bars_since_end']} bars since its end",
              f"fib: 38.2 {f(r['fib']['38.2'])} | 50.0 {f(r['fib']['50.0'])} | 61.8 {f(r['fib']['61.8'])}",
              f"zone: {zone_word(r)} {f(r['fib_zone'][0])} to {f(r['fib_zone'][1])}",
              *([(lambda dpp, nm: f"on_stocktrak ({nm}, higher = {r['foreign']} stronger): zone {min(1/r['fib_zone'][0], 1/r['fib_zone'][1]):.{dpp}f} to {max(1/r['fib_zone'][0], 1/r['fib_zone'][1]):.{dpp}f} | entry {1/pl['entry']:.{dpp}f} | stop {1/pl['stop']:.{dpp}f} | target {1/pl['target']:.{dpp}f} | price_used {1/r['price_used']:.{dpp}f}")(7 if r['pair'] == 'USDJPY' else 5, 'JPY/USD' if r['pair'] == 'USDJPY' else 'CNH/USD')] if PAIRS[r['pair']][1] and pl else []),
              f"price_vs_zone: {price_vs_zone_text(r)}",
              f"tools_agreeing: {len(r['tools_agreeing'])} ({'; '.join(r['tools_agreeing'])})",
              f"plan: entry {f(pl['entry'])} | stop {f(pl['stop'])} ({pl['stop_buffer_atr']} ATR beyond 61.8%) | target {f(pl['target'])} | ext127 {f(r['targets']['t2_127'])} | ext162 {f(r['targets']['t3_162'])} | reward_to_risk {pl['reward_to_risk']:.2f}",
              f"money: ticket {pl['ticket_foreign']:,} {r['foreign']} (about USD {pl['ticket_usd_at_entry']:,.0f}) | loss_at_stop_per_ticket USD {pl['loss_per_ticket_usd']:,.0f} | gain_at_target_per_ticket USD {pl['gain_per_ticket_usd']:,.0f} | tickets_within_USD10000 {pl['max_tickets_within_limit']} | fee_assumed USD {FEE:.0f} each way"]
    else:
        L.append("leg: none valid")
    L.append("support_resistance: " + ("; ".join(f"{z['kind']} {f(z['low'])}-{f(z['high'])} ({z['touches']})" for z in r["zones"]) or "none"))
    if r.get("fixing"):
        fx = r["fixing"]
        L.append(f"fixing: {f(fx['fixing'])} | band {f(fx['band_low'])}-{f(fx['band_high'])} | close_vs_fixing {fx['close_vs_fixing_pct']:+.2f}%")
    L.append(f"verdict: {r['verdict']}")
    if pos:
        L.append(f"position: {pos['desc']} | verdict {pos['verdict']} | R {('n/a' if math.isnan(pos['R']) else format(pos['R'], '.2f'))} | open_pnl USD {pos['open_pnl']:,.0f} | loss_if_stopped USD {pos['loss_at_stop']:,.0f} | stop_after {f(pos['new_stop'])}")
        L.append(f"position_action: {pos['action']}")
    for w in r["warnings"]:
        L.append(f"warning: {w}")
    L.append(f"technical_zone: {trade_log_field(r)}")
    L.append("=== END ===")
    return "\n".join(L)


def report_md(r, pos=None):
    P = PAIRS[r["pair"]]; p_ = dp(P[3]); f = lambda v: "n/a" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{v:.{p_}f}"
    b, q = r["pair"][:3], r["pair"][3:]
    L = [f"# {b}/{q} zone report ({r['generated_utc']} UTC)", "",
         f"Quote: {b}/{q} = {q} per 1 {b}. Data: {r['bars']} bars to {r['last_bar'][:10]} ({r['data_age_days']} days old). Describes past prices; not a forecast.", "",
         f"## Verdict: {r['verdict']}", "",
         f"Price used: {f(r['price_used'])} ({r['price_source']}); it is {price_vs_zone_text(r)}.", "",
         "## Market picture",
         "| Figure | Value |", "|---|---|",
         f"| Card view | {r['foreign']} {'stronger' if r['view']=='foreign_up' else 'weaker'} ({('buy ' if r['view']=='foreign_up' else 'sell (exit only) ') + r['foreign']}; screen {r['screen_direction']}) |",
         f"| Last close | {f(r['last_close'])} |",
         f"| EMA 20 / EMA 50 | {f(r['ema20'])} / {f(r['ema50'])} |",
         f"| Trend | {r['trend']} ({'agrees' if r['trend_agrees'] else 'does not agree'} with the card) |",
         f"| ATR (14) | {f(r['atr14'])} (a normal day's move) |",
         f"| RSI (14) | {r['rsi14']:.1f} |", ""]
    if r.get("leg"):
        lg, pl = r["leg"], r["plan"]
        L += ["## Zone",
              "| Figure | Value |", "|---|---|",
              f"| Latest leg | {f(lg['start'])} ({lg['start_date']}) to {f(lg['end'])} ({lg['end_date']}), {lg['bars']} trading days |",
              f"| Fibonacci 38.2% / 50% / 61.8% | {f(r['fib']['38.2'])} / {f(r['fib']['50.0'])} / {f(r['fib']['61.8'])} |",
              f"| **{zone_word(r)} zone** | **{f(r['fib_zone'][0])} to {f(r['fib_zone'][1])}** |",
              f"| Tools agreeing ({len(r['tools_agreeing'])}) | {'; '.join(r['tools_agreeing'])} |", "",
              "## Plan (one ticket = the case's maximum deal)",
              "| Figure | Value |", "|---|---|",
              f"| Entry | {f(pl['entry'])} |",
              f"| Stop | {f(pl['stop'])} ({pl['stop_buffer_atr']} ATR beyond 61.8%) |",
              f"| Target 1 (leg end) | {f(pl['target'])} |",
              f"| Targets 2 and 3 (127.2% / 161.8% extensions) | {f(r['targets']['t2_127'])} / {f(r['targets']['t3_162'])} |",
              f"| Reward to risk | {pl['reward_to_risk']:.2f} (minimum 1.5) |",
              f"| One ticket | {pl['ticket_foreign']:,} {r['foreign']} (about USD {pl['ticket_usd_at_entry']:,.0f}) |",
              f"| Loss at stop / gain at target, per ticket | USD {pl['loss_per_ticket_usd']:,.0f} / USD {pl['gain_per_ticket_usd']:,.0f} (fees USD {2*FEE:.0f} assumed) |",
              f"| Tickets within the USD 10,000 thesis limit | {pl['max_tickets_within_limit']} |", ""]
    if pos:
        L += ["## Position review",
              "| Figure | Value |", "|---|---|",
              f"| Position | {pos['desc']} |",
              f"| Verdict | **{pos['verdict']}** |",
              f"| Why | {pos['reason']} |",
              f"| Do | {pos['action']} |",
              f"| Progress | {('n/a' if math.isnan(pos['R']) else format(pos['R'], '.1f') + 'R')}; open P&L about USD {pos['open_pnl']:,.0f}; loss if stopped now about USD {pos['loss_at_stop']:,.0f} |", ""]
    if r.get("fixing"):
        fx = r["fixing"]
        L += [f"PBoC fixing {f(fx['fixing'])}; band {f(fx['band_low'])} to {f(fx['band_high'])}; close {fx['close_vs_fixing_pct']:+.2f}% from the fixing.", ""]
    L += ["## Support and resistance"] + [f"- {z['kind']}: {f(z['low'])} to {f(z['high'])} ({z['touches']} touches)" for z in r["zones"]]
    if r["warnings"]:
        L += ["", "## Warnings"] + [f"- {w}" for w in r["warnings"]]
    L += ["", "## For the trade log", f"`technical_zone`: {trade_log_field(r)}", "",
          "## Paste into Claude", "```", figures_block(r, pos), "```"]
    return "\n".join(L) + "\n"


def trade_log_field(r):
    if not r.get("leg"):
        return "no zone"
    p = dp(PAIRS[r["pair"]][3])
    pl = r["plan"]
    return (f"zone {r['fib_zone'][0]:.{p}f}-{r['fib_zone'][1]:.{p}f}; tools: {' + '.join(t.split(' ')[0] for t in r['tools_agreeing'])}; "
            f"ATR {r['atr14']:.{p}f}; stop {pl['stop']:.{p}f}; target {pl['target']:.{p}f}; RR {pl['reward_to_risk']:.2f}")


def plot_png(df, r, path, bars=120):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    d = df.tail(bars).reset_index(drop=True)
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(11, 6.5), sharex=True, gridspec_kw={"height_ratios": [3, 1]})
    for i, row in d.iterrows():
        col = "#2E7D32" if row.close >= row.open else "#C62828"
        ax.plot([i, i], [row.low, row.high], color=col, lw=0.8)
        ax.add_patch(plt.Rectangle((i - 0.3, min(row.open, row.close)), 0.6, abs(row.close - row.open) or 1e-9, color=col))
    c = df["close"].tolist()
    off = len(df) - len(d)
    ax.plot(range(len(d)), ema(c, 20)[off:], color="#1565C0", lw=1, label="EMA20")
    ax.plot(range(len(d)), ema(c, 50)[off:], color="#6A1B9A", lw=1, label="EMA50")
    p_ = dp(PAIRS[r["pair"]][3])
    word = ("BUY " if r["view"] == "foreign_up" else "SELL (exit) ") + r["foreign"]
    for z in r["zones"]:
        ax.axhspan(z["low"], z["high"], color="#90A4AE", alpha=0.25)
        ax.text(0.5, z["high"], f"{'Support' if z['kind']=='support' else 'Resistance'} {z['low']:.{p_}f}-{z['high']:.{p_}f}",
                fontsize=6, color="#546E7A", va="bottom")
    if r.get("leg"):
        lo, hi = r["fib_zone"]
        ax.axhspan(lo, hi, color="#FFD54F", alpha=0.35, label=f"{word} zone (Fib 38.2-61.8%)")
        ax.text(len(d) / 2, (lo + hi) / 2, f"{word} ZONE {lo:.{p_}f} to {hi:.{p_}f}", ha="center", va="center",
                fontsize=8, fontweight="bold", color="#7F6000", bbox=dict(facecolor="#FFE082", alpha=0.85, edgecolor="none"))
        pl = r["plan"]
        for y, name, col in ((pl["entry"], "ENTRY", "#000000"), (pl["stop"], "STOP", "#C62828"), (pl["target"], "TARGET", "#2E7D32")):
            ax.axhline(y, color=col, ls="--", lw=0.8)
            ax.text(len(d) - 1, y, f"{name} {y:.{p_}f}", ha="right", va="bottom", fontsize=7, fontweight="bold", color=col,
                    bbox=dict(facecolor="white", alpha=0.8, edgecolor="none"))
    b, q = r["pair"][:3], r["pair"][3:]
    ax.set_ylabel(f"{b}/{q} ({q} per 1 {b})", fontsize=8)
    ax.set_title(f"{r['pair']}  last bar {r['last_bar']}  verdict: {r['verdict']}  (generated {r['generated_utc']} UTC)", fontsize=9)
    ax.legend(fontsize=7, loc="upper left")
    ax2.plot(range(len(d)), rsi(c)[off:], color="#455A64", lw=1)
    for y in (30, 70):
        ax2.axhline(y, color="#B0BEC5", lw=0.8)
    ax2.set_ylabel("RSI (14)", fontsize=8)
    ticks = list(range(0, len(d), max(1, len(d) // 8)))
    ax2.set_xticks(ticks)
    ax2.set_xticklabels([d["time"].iloc[t].strftime("%d %b") for t in ticks], fontsize=7)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)



# ---------------- position review (twin of review_position in ta_core.R) ----------------
def review_position(r, side, entry, stop, target, tickets, price, card_valid=True, stop_at_entry=False):
    pair = r["pair"]; foreign, usd_base, max_ticket, pip = PAIRS[pair]
    if usd_base and entry < 1:   # levels typed as CNH/USD or JPY/USD: flip all to the app's quote
        entry, stop, target = 1 / entry, 1 / stop, 1 / target
    if usd_base and price < 1:
        price = 1 / price
    sg = (-1 if usd_base else 1) if side == 1 else (1 if usd_base else -1)
    risk_pts = sg * (entry - stop)
    R = sg * (price - entry) / risk_pts if risk_pts > 0 else math.nan
    per = lambda a, b: pnl_usd(pair, max_ticket, side, a, b)
    open_pnl = tickets * per(entry, price) - tickets * 2 * FEE
    loss_stop = tickets * (-per(entry, stop)) + tickets * 2 * FEE
    hit_stop = sg * (price - stop) <= 0
    hit_target = sg * (price - target) >= 0
    base_up = sg == 1
    stretched = (base_up and r["rsi14"] > 70) or ((not base_up) and r["rsi14"] < 30)
    view_side = 1 if r["view"] == "foreign_up" else -1
    p_ = dp(pip); f = lambda x: f"{x:.{p_}f}"
    def out(v, why, act, new_stop=stop):
        return {"verdict": v, "reason": why, "action": act, "R": R, "open_pnl": open_pnl, "loss_at_stop": loss_stop, "new_stop": new_stop}
    if not card_valid or view_side != side:
        return out("Close", "The card no longer supports this position (invalidated, or its direction differs from the position).",
                   f"Close all {tickets} ticket(s). Record the reason in the card's change log.")
    if hit_stop:
        return out("Close", f"Price {f(price)} has reached the stop {f(stop)}.", f"Close all {tickets} ticket(s) now; never move the stop further away.")
    if hit_target:
        return out("Take profit", f"Price {f(price)} has reached the target {f(target)}.",
                   f"Close {max(1, math.ceil(tickets / 2))} of {tickets} ticket(s) (about half) and move the stop on the rest to entry {f(entry)}.", entry)
    if stretched and R >= 1:
        return out("Trim", f"In profit ({R:.1f}R) and RSI {r['rsi14']:.0f} is stretched in your favour: a pause or reversal is more likely.",
                   f"Close {max(1, tickets // 3)} of {tickets} ticket(s) (about a third) and move the stop to entry {f(entry)}.", entry)
    if R >= 1 and not stop_at_entry:
        return out("Move stop to entry", f"Price has moved {R:.1f}R in your favour.",
                   f"Keep the {tickets} ticket(s); move the stop from {f(stop)} to entry {f(entry)} so the trade can no longer lose.", entry)
    if (r.get("leg") and r.get("confluence_ok") and r["plan"]["reward_to_risk"] >= MIN_RR and not stretched
            and r["fib_zone"][0] <= price <= r["fib_zone"][1] and R > -0.5 and tickets < 4):
        add_loss = loss_stop + (-per(price, stop)) + 2 * FEE
        if add_loss <= LOSS_LIMIT:
            word = ("buy " if r["view"] == "foreign_up" else "sell (exit only) ") + foreign
            return out("Add", f"Price {f(price)} is back inside the {word} zone ({f(r['fib_zone'][0])} to {f(r['fib_zone'][1])}), the card still holds and the stop is unchanged.",
                       f"Add 1 ticket at about {f(price)} (planned scaling, not averaging down); keep the stop at {f(stop)}. Loss at the stop for the whole thesis becomes about USD {add_loss:,.0f}.")
    held = "check the stop is on the losing side of the entry" if math.isnan(R) else f"{R:.1f}R so far"
    return out("Hold", f"Stop {f(stop)} and target {f(target)} not reached; {held}.", f"Keep the {tickets} ticket(s); stop stays at {f(stop)}.")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", help="price file; with --fred, where to save the download")
    ap.add_argument("--fred", action="store_true", help="download the pair's FRED series (Fed H.10 noon rates, close only) first")
    ap.add_argument("--pair", required=True)
    ap.add_argument("--view", required=True, choices=["foreign_up", "foreign_down"])
    ap.add_argument("--entry", type=float)
    ap.add_argument("--price", type=float, help="today's price from TradingView or StockTrak (the verdict uses it)")
    ap.add_argument("--recent", action="store_true", help="fill FRED's gap with Alpha Vantage FX_DAILY bars (free key: ALPHAVANTAGE_API_KEY, ~/.alphavantage_key or --av-key)")
    ap.add_argument("--live", action="store_true", help="use the live Alpha Vantage rate as today's price (one request)")
    ap.add_argument("--av-key", default="", help="Alpha Vantage key (better: the environment variable or ~/.alphavantage_key)")
    ap.add_argument("--av-only", action="store_true", help="analyse only the Alpha Vantage bars (last 100 days; USD/CNH for the yuan) instead of FRED; needs --recent or --recent-csv")
    ap.add_argument("--recent-csv", help="merge a saved Alpha Vantage FX_DAILY CSV instead of downloading")
    ap.add_argument("--closes", help="recent daily closes after the last bar (FRED lags about a week), for example '2026-11-24 6.66;2026-11-25 6.65'; CNH/USD prices are flipped")
    ap.add_argument("--position", help="review a held position: long|short,entry,stop,target,tickets (long = bought the non-USD currency)")
    ap.add_argument("--k", type=int, default=3, help="pivot bars each side")
    ap.add_argument("--lookback", type=int, default=120, help="bars used for S/R zones")
    ap.add_argument("--fixing", type=float, help="PBoC fixing (USD/CNY) or any reference rate")
    ap.add_argument("--out", help="folder for <pair>_<stamp>.md/.json (and .png with --png)")
    ap.add_argument("--png", action="store_true")
    ap.add_argument("--invert", action="store_true", help="file is quoted the other way round (for example EUR per USD); auto for USDJPY/USDCNY below 1")
    ap.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    a = ap.parse_args()
    if a.fred:
        import urllib.request
        sid = FRED[a.pair.upper().replace("/", "")]
        os.makedirs("trading/charts", exist_ok=True)
        a.csv = a.csv or f"trading/charts/{a.pair.upper()}_FRED-{sid}_daily_{datetime.now():%Y%m%d}.csv"
        urllib.request.urlretrieve(FRED_URL.format(sid), a.csv)
        print(f"Downloaded FRED {sid} to {a.csv}", file=sys.stderr)
    if not a.csv and not (a.av_only and (a.recent or a.recent_csv)):
        raise SystemExit("Give --csv or --fred (or --av-only with --recent / --recent-csv)")
    df = load_ohlc(a.csv, a.pair, True if a.invert else None) if a.csv else None
    if a.recent or a.recent_csv:
        pr = a.pair.upper().replace("/", "")
        if a.recent_csv:
            rp, sym = a.recent_csv, "saved file " + os.path.basename(a.recent_csv)
        else:
            os.makedirs("trading/charts", exist_ok=True)
            got = av_fetch(pr, av_key(a.av_key), f"trading/charts/{pr}_AV-FX_DAILY_daily_{datetime.now():%Y%m%d}.csv")
            rp, sym = got["path"], got["symbol"]
            print(f"Downloaded Alpha Vantage {sym} to {rp}", file=sys.stderr)
        df = load_ohlc(rp, pr) if a.av_only else merge_recent(df, load_ohlc(rp, pr), f"Alpha Vantage FX_DAILY ({sym})")
    df = append_closes(df, a.pair, a.closes)
    if a.live and a.price is None:
        lv = av_live(a.pair, av_key(a.av_key))
        a.price = lv["rate"]
        print(f"Live {lv['symbol']} {lv['rate']} (bid {lv['bid']}, ask {lv['ask']}) at {lv['time']} {lv['tz']}", file=sys.stderr)
    r = analyse(df, a.pair, a.view, a.entry, a.k, a.lookback, a.fixing, price_now=a.price)
    pos = None
    if a.position:
        sd, en, st, tg, tk = a.position.split(",")
        side = 1 if sd.strip().lower() in ("long", "buy", "1") else -1
        pos = review_position(r, side, float(en), float(st), float(tg), int(float(tk)), r["price_used"])
        pos["desc"] = f"{'long' if side == 1 else 'short'} {r['foreign']}, {int(float(tk))} ticket(s) from {float(en)}, stop {float(st)}, target {float(tg)}"
    md = report_md(r, pos)
    print(json.dumps(r, indent=2, default=str) if a.json else md)
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M")
        base = os.path.join(a.out, f"{r['pair']}_{stamp}")
        open(base + ".md", "w").write(md)
        json.dump(r, open(base + ".json", "w"), indent=2, default=str)
        if a.png:
            plot_png(df, r, base + ".png")
        print(f"Saved {base}.md/.json" + (" and .png" if a.png else ""), file=sys.stderr)


if __name__ == "__main__":
    main()

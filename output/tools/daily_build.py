"""Build the end-of-day files in trading/daily/ for one trading day, and the overall summary.

Usage:  python3 output/tools/daily_build.py [DDMMYYYY]      (default: today in ICT)
        Run python3 output/tools/team_log.py first (it checks the platform fills against the member logs).

Writes (generated; rerun instead of editing):
  trading/daily/<DDMMYYYY>/<DDMMYYYY>_trade_log.csv     every platform fill of the day (time in ICT), joined with the member's
                                             trade-log row and the latest platform trade note on that trade
  trading/daily/<DDMMYYYY>/<DDMMYYYY>_trade_reviews.md  the day's analyses (ta_log rows, zone reports) and every member's
                                             trade-review entries for the day, trades and non-trade decisions
  trading/daily/trade_log_primary.csv        every PRIMARY fill in the window so far, with running totals against the case 5
                                             requirement (EUR reserve USD 250,000; CNY 1,000,000; JPY 50,000,000)
  trading/daily/trade_log_speculate.csv      every SPEC position so far: entry, stop, target and the 1R move-stop level as rates
                                             and as USD order totals, closes, P&L, status
  trading/daily/overall_summary.md           one line per trading day plus window totals
Reads only: trading/platform/transaction_history.csv, trading/trade-log/*.csv, data/exports/TradeNotes*.csv,
trading/analysis/ta_log_*.csv, trading/analysis/ta/*.md, trading/analysis/*_trade_reviews.md,
trading/daily/<DDMMYYYY>/<DDMMYYYY>_team_review.md. Nothing is invented: every value is copied from those files.
"""
import re
import csv, glob, os, re, sys
from datetime import datetime, date, timedelta
from zoneinfo import ZoneInfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
NY, ICT = ZoneInfo('America/New_York'), ZoneInfo('Asia/Ho_Chi_Minh')
DAILY = os.path.join(ROOT, 'trading', 'daily')
WINDOW = [date(2026, 12, 2) + timedelta(days=i) for i in range(7)]  # 2 to 8 Dec 2026
rel = lambda p: os.path.relpath(p, ROOT)
# Evening sessions logged under the next trading day's folder (author, 4 Dec 2026): from the start time (ICT)
# to midnight, fills, analyses and review entries belong to the given day. The payrolls session on Friday
# 4 Dec from 20:00 ICT (release 20:30; weekend close 05:00 Sat) is logged as 5 Dec. Fills keep their true
# ICT date and time in every log; only the day folder they are collected into changes.
SESSION_STARTS = {date(2026, 12, 5): datetime(2026, 12, 4, 20, 0, tzinfo=ICT),
                  date(2026, 12, 8): datetime(2026, 12, 7, 18, 0, tzinfo=ICT)}  # evening after the 07122026 team review (17:50) counts as Tuesday's session


def tday(ict):
    """Trading day a moment in ICT belongs to."""
    for d, start in SESSION_STARTS.items():
        if start <= ict < datetime(d.year, d.month, d.day, tzinfo=ICT) + timedelta(days=1):
            return d
    return ict.date()


def tday_str(d, t='00:00'):
    try:
        return tday(datetime.strptime(f"{d} {t or '00:00'}", '%Y-%m-%d %H:%M').replace(tzinfo=ICT))
    except ValueError:
        return None
num = lambda x: float(str(x).replace(',', '').replace('$', '').strip())


def read_csv(path):
    with open(path, newline='', encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def cell(x, n=None):
    s = str(x or '').replace('|', '/').replace('\n', ' ').strip()
    return s[:n] + '...' if n and len(s) > n else s


def platform_fills():
    out = []
    for r in read_csv(os.path.join(ROOT, 'trading', 'platform', 'transaction_history.csv')):
        ny = datetime.strptime(r['trade_date_ny'], '%m/%d/%Y %H:%M').replace(tzinfo=NY)
        ict = ny.astimezone(ICT)
        qty, usd = num(r['qty']), abs(num(r['amount']))
        out.append(dict(r, ny=ny, ict=ict, ccy=r['symbol'].split('/')[0], qty=qty, usd=usd, fee=abs(num(r['commission'])),
                        side='BUY' if 'Buy' in r['type'] else 'SELL', rate=usd / qty))
    return out


def member_rows():
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'trading', 'trade-log', '*.csv'))):
        if not os.path.basename(f).startswith('_'):
            rows += read_csv(f)
    return rows


def match_members(fills, members):
    used, out = set(), {}
    for i, p in enumerate(fills):
        c = [m for m in members if m['id'] not in used and m['deal_ccy'] == p['ccy'] and num(m['amount']) == p['qty'] and m['side'] == p['side']]
        exact = [m for m in c if abs(num(m['usd_value']) - p['usd']) < 0.005]
        m = (exact or [None])[0]
        if m:
            used.add(m['id'])
            out[i] = m
    return out


def trade_notes():
    """Latest note per platform trade, keyed by (symbol, NY trade time to the second), from all TradeNotes exports."""
    notes = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'data', 'exports', 'TradeNotes*.csv'))):
        # The export's quoting is irregular (notes wrapped in doubled quotes), so split each line by hand:
        # the first four fields never contain commas; everything after the fourth comma is the note.
        for line in open(f, encoding='utf-8').read().splitlines()[1:]:
            parts = line.split(',', 4)
            if len(parts) < 5:
                continue
            try:
                td = datetime.strptime(parts[0].strip(), '%m/%d/%Y %I:%M:%S %p')
                nd = datetime.strptime(parts[3].strip(), '%m/%d/%Y %I:%M:%S %p')
            except ValueError:
                continue
            k = (parts[1].strip(), td)
            notes.setdefault(k, {})[(nd, parts[4].strip().strip('"').strip())] = os.path.basename(f)
    out = {}
    for k, v in notes.items():
        (nd, text), src = max(v.items(), key=lambda kv: kv[0][0])
        out[k] = dict(text=text.strip().strip('"').strip(), created_ny=nd, n=len(v), src=src)
    return out


def attach_notes(fills, notes):
    """Notes carry seconds, fills only minutes: same symbol and minute are paired in time order."""
    res = {}
    by_min = {}
    for k in sorted(notes):
        by_min.setdefault((k[0], k[1].replace(second=0, tzinfo=None)), []).append(k)
    seen = {}
    for i, p in enumerate(fills):
        key = (p['symbol'], p['ny'].replace(tzinfo=None))
        j = seen.get(key, 0)
        ks = by_min.get(key, [])
        if j < len(ks):
            res[i] = notes[ks[j]]
        seen[key] = j + 1
    return res


def build_trade_log(day, fills, mrows, notes):
    idx = [i for i, p in enumerate(fills) if tday(p['ict']) == day]
    cols = ['date_ict', 'time_ict', 'time_ny', 'id', 'member', 'tag', 'thesis', 'symbol', 'side', 'qty', 'price_paid', 'rate_exact',
            'usd_amount', 'fee_usd', 'stop', 'target', 'status', 'closes_id', 'card_or_driver', 'note_latest', 'note_created_ict',
            'notes_on_trade', 'check', 'screenshot']
    out = []
    for i in idx:
        p, m, n = fills[i], mrows.get(i, {}), notes.get(i)
        check = []
        if not m:
            check.append('not in member logs')
        else:
            if (m['date_ict'], m['time_ict']) != (p['ict'].strftime('%Y-%m-%d'), p['ict'].strftime('%H:%M')):
                check.append(f"log time {m['date_ict']} {m['time_ict']}")
            if num(m['fee_usd']) != p['fee']:
                check.append(f"log fee {m['fee_usd']}")
        if not n:
            check.append('no trade note in the exports')
        out.append({'date_ict': p['ict'].strftime('%Y-%m-%d'), 'time_ict': p['ict'].strftime('%H:%M'), 'time_ny': p['trade_date_ny'],
                    'id': m.get('id', ''), 'member': m.get('member', ''), 'tag': m.get('tag', ''), 'thesis': m.get('thesis', ''),
                    'symbol': p['symbol'], 'side': p['side'], 'qty': f"{p['qty']:.0f}", 'price_paid': p['price_paid'],
                    'rate_exact': f"{p['rate']:.7f}", 'usd_amount': f"{p['usd']:.2f}", 'fee_usd': f"{p['fee']:g}",
                    'stop': m.get('stop', ''), 'target': m.get('target', ''), 'status': m.get('status', ''), 'closes_id': m.get('closes_id', ''),
                    'card_or_driver': m.get('asm2_link') or m.get('macro_driver', ''),
                    'note_latest': n['text'] if n else '',
                    'note_created_ict': n['created_ny'].replace(tzinfo=NY).astimezone(ICT).strftime('%Y-%m-%d %H:%M') if n else '',
                    'notes_on_trade': n['n'] if n else 0, 'check': 'OK' if not check else '; '.join(check), 'screenshot': p['source']})
    dmy = day.strftime('%d%m%Y')
    os.makedirs(os.path.join(DAILY, dmy), exist_ok=True)
    path = os.path.join(DAILY, dmy, f"{dmy}_trade_log.csv")
    with open(path, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader(); w.writerows(out)
    return path, out


def write_csv(path, cols, rows):
    with open(path, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader(); w.writerows(rows)


def build_primary(day, fills, mrows):
    """PRIMARY fills up to the end of `day` (all fills when day is the window end), with running totals per currency against the case 5 requirement."""
    need = {'EUR': ('USD', 250_000), 'CNH': ('CNH', 1_000_000), 'CNY': ('CNY', 1_000_000), 'JPY': ('JPY', 50_000_000)}
    cols = ['date_ict', 'time_ict', 'id', 'member', 'ccy', 'side', 'qty', 'rate_exact', 'usd_amount', 'fee_usd', 'ticket_no',
            'cum_qty', 'cum_usd', 'cum_fees_usd', 'avg_rate', 'required', 'remaining', 'progress']
    out, run = [], {}
    for i in sorted((i for i, p in enumerate(fills) if tday(p['ict']) <= day and mrows.get(i, {}).get('tag') == 'PRIMARY'),
                    key=lambda i: fills[i]['ict']):
        p, m = fills[i], mrows[i]
        sign = 1 if p['side'] == 'BUY' else -1
        q, u, f, n = run.get(p['ccy'], (0, 0, 0, 0))
        q, u, f, n = q + sign * p['qty'], u + sign * p['usd'], f + p['fee'], n + 1
        run[p['ccy']] = (q, u, f, n)
        unit, req = need.get(p['ccy'], ('', 0))
        done = u if unit == 'USD' else q
        rem = max(0, req - done)
        out.append({'date_ict': p['ict'].strftime('%Y-%m-%d'), 'time_ict': p['ict'].strftime('%H:%M'), 'id': m['id'], 'member': m['member'],
                    'ccy': p['ccy'], 'side': p['side'], 'qty': f"{p['qty']:.0f}", 'rate_exact': f"{p['rate']:.7f}",
                    'usd_amount': f"{p['usd']:.2f}", 'fee_usd': f"{p['fee']:g}", 'ticket_no': n, 'cum_qty': f"{q:.0f}",
                    'cum_usd': f"{u:.2f}", 'cum_fees_usd': f"{f:g}", 'avg_rate': f"{u / q:.7f}" if q else '',
                    'required': f"{unit} {req:,}", 'remaining': f"{unit} {rem:,.2f}" if unit == 'USD' else f"{unit} {rem:,.0f}",
                    'progress': 'COMPLETE' if rem == 0 else f"{done / req:.0%}"})
    path = os.path.join(DAILY, 'trade_log_primary.csv')
    write_csv(path, cols, out)
    return path, run


def build_speculate(day, fills, mrows, notes):
    """Every SPEC position opened to the end of `day`, with its closes to that day. Levels come from the member's log row;
    USD order totals are qty x level; the move-stop level is entry + (entry - stop), the skill's 1R rule (Phase 3)."""
    upto = [i for i, p in enumerate(fills) if tday(p['ict']) <= day and mrows.get(i, {}).get('tag') == 'SPEC']
    opens = [i for i in upto if not mrows[i].get('closes_id')]
    closes = {}
    for i in upto:
        c = mrows[i].get('closes_id')
        if c:
            closes.setdefault(c, []).append(i)
    cols = ['id', 'member', 'thesis', 'ccy', 'opened_ict', 'qty', 'entry_rate', 'entry_usd', 'stop_rate', 'stop_usd',
            'move_stop_at_rate', 'move_stop_at_usd', 'target_rate', 'target_usd', 'rr', 'qty_closed', 'qty_open', 'close_ids',
            'exit_avg_rate', 'exit_usd', 'realised_pnl_usd', 'fees_usd', 'status', 'watch', 'note_latest']
    out = []
    for i in sorted(opens, key=lambda i: fills[i]['ict']):
        p, m = fills[i], mrows[i]
        q, er = p['qty'], p['rate']
        try:
            lead = lambda x: num(re.match(r'\s*([0-9][0-9,.]*)', str(x)).group(1))  # level may be followed by a note in the log
            st, tg = lead(m['stop']), lead(m['target'])
        except (ValueError, AttributeError):
            st = tg = None
        cl = closes.get(m['id'], [])
        qc = sum(fills[j]['qty'] for j in cl)
        xu = sum(fills[j]['usd'] for j in cl)
        fees = p['fee'] + sum(fills[j]['fee'] for j in cl)
        pnl = xu - er * qc if qc else None
        qo = q - qc
        ms = er + (er - st) if st else None
        status = 'CLOSED' if qo <= 0 else ('PARTLY CLOSED' if qc else 'OPEN')
        usd = lambda r, k=None: f"{(k if k is not None else qo) * r:.2f}" if r else ''
        n = notes.get(i)
        out.append({'id': m['id'], 'member': m['member'], 'thesis': m.get('thesis', ''), 'ccy': p['ccy'],
                    'opened_ict': p['ict'].strftime('%Y-%m-%d %H:%M'), 'qty': f"{q:.0f}", 'entry_rate': f"{er:.7f}",
                    'entry_usd': f"{p['usd']:.2f}", 'stop_rate': m.get('stop', ''), 'stop_usd': usd(st, q),
                    'move_stop_at_rate': f"{ms:.7f}" if ms else '', 'move_stop_at_usd': usd(ms, q),
                    'target_rate': m.get('target', ''), 'target_usd': usd(tg, q),
                    'rr': f"{(tg - er) / (er - st):.2f}" if st and tg and er != st else '',
                    'qty_closed': f"{qc:.0f}", 'qty_open': f"{qo:.0f}", 'close_ids': ' '.join(mrows[j]['id'] for j in cl),
                    'exit_avg_rate': f"{xu / qc:.7f}" if qc else '', 'exit_usd': f"{xu:.2f}" if qc else '',
                    'realised_pnl_usd': f"{pnl:.2f}" if pnl is not None else '', 'fees_usd': f"{fees:g}", 'status': status,
                    'watch': '' if status == 'CLOSED' else
                             f"sell if {p['ccy']}/USD <= {m.get('stop', '')} (stop) or >= {m.get('target', '')} (target); at {ms:.7f} move stop to entry {er:.7f}" if ms else '',
                    'note_latest': n['text'] if n else ''})
    path = os.path.join(DAILY, 'trade_log_speculate.csv')
    write_csv(path, cols, out)
    return path, out


def sections(path, pattern):
    text = open(path, encoding='utf-8').read()
    parts = re.split(r'(?m)^(## .*)$', text)
    return [(parts[i][3:].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2) if re.match(pattern, parts[i])]


def build_reviews(day, trades):
    iso, ymd, dmy = day.isoformat(), day.strftime('%Y%m%d'), day.strftime('%d%m%Y')
    L = [f"# Trade reviews: {day.strftime('%A')} {day.day} {day.strftime('%B %Y')}", '',
         f"Generated by `output/tools/daily_build.py` at {datetime.now(ICT).strftime('%Y-%m-%d %H:%M')} ICT; rerun it instead of editing. "
         "Each member writes in their own `trading/analysis/<initials>_trade_reviews.md` (one writer per file); this file collects the day's entries.", '',
         '## 1. Trades placed', '']
    if trades:
        L += ['| Time (ICT) | ID | Member | Tag | Trade | Rate | USD | Check |', '|---|---|---|---|---|---|---|---|']
        L += [f"| {t['time_ict']} | {t['id']} | {t['member']} | {t['tag']} | {t['side']} {t['symbol'].split('/')[0]} {int(t['qty']):,} | {t['rate_exact']} | {float(t['usd_amount']):,.2f} | {t['check']} |" for t in trades]
        L += ['', f"Full rows with notes: `trading/daily/{dmy}/{dmy}_trade_log.csv`.", '']
    else:
        L += ['No trades on the platform list for this day.', '']
    L += ['## 2. Analyses and verdicts (including Wait and Stay out)', '']
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'trading', 'analysis', 'ta_log_*.csv'))):
        if 'template' not in f:
            rows += [r for r in read_csv(f) if tday_str(r.get('date_ict'), r.get('time_ict')) == day]
    rows.sort(key=lambda r: r['time_ict'])
    if rows:
        L += ['| Time | Member | Pair | Card | Zone | Entry / stop / target | RR | Verdict | Note |', '|---|---|---|---|---|---|---|---|---|']
        for r in rows:
            zone = f"{r['zone_low']}-{r['zone_high']}" if r['zone_low'] else ''
            plan = ' / '.join(x for x in (r['entry'], r['stop'], r['target']) if x)
            L.append(f"| {r['time_ict']} | {r['member']} | {cell(r['pair'])} | {cell(r['card_id'])} | {zone} | {plan} | {r['rr']} | {cell(r['verdict'])} | {cell(r['note'], 200)} |")
        L.append('')
    else:
        L += ['No analysis rows for this day.', '']
    reps = sorted(glob.glob(os.path.join(ROOT, 'trading', 'analysis', 'ta', f'*{ymd}*.md')))
    shots = sorted(glob.glob(os.path.join(ROOT, 'data', 'screenshots', f'*_{ymd}_*')))
    if reps:
        L += ['Zone reports: ' + ', '.join(f"`{rel(p)}`" for p in reps), '']
    if shots:
        L += ['Screenshots: ' + ', '.join(f"`{rel(p)}`" for p in shots), '']
    L += ['## 3. Members\' entries: trades and important non-trade decisions', '']
    found = False
    for f in sorted(glob.glob(os.path.join(ROOT, 'trading', 'analysis', '*_trade_reviews.md'))):
        if os.path.basename(f).startswith('_'):
            continue
        who = os.path.basename(f).split('_')[0]
        for h, b in sections(f, r'## \d{4}-\d{2}-\d{2}'):
            m = re.match(r'(\d{4}-\d{2}-\d{2})(?:\s+(\d{2}:\d{2}))?', h)
            if not m or tday_str(m.group(1), m.group(2)) != day:
                continue
            found = True
            L += [f"### {who}: {h}", '', b, '']
    if not found:
        L += ['No entries for this day.', '']
    path = os.path.join(DAILY, dmy, f"{dmy}_trade_reviews.md")
    open(path, 'w', encoding='utf-8').write('\n'.join(L).rstrip() + '\n')
    return path, len(rows)


def build_overall(fills, mrows):
    L = ['# Overall trading summary (2 to 8 December 2026)', '',
         f"Generated by `output/tools/daily_build.py` at {datetime.now(ICT).strftime('%Y-%m-%d %H:%M')} ICT; rerun it instead of editing. "
         'Counts and USD come from the platform fills (`trading/platform/transaction_history.csv`) joined with the member logs; '
         'the portfolio value is copied from each day\'s team review (line starting "Portfolio value:"), never computed here.', '',
         '| Day | Trades | PRIMARY | SPEC (opening / closing) | SPEC count to date | Fees (USD) | Portfolio value (team review) | Files in the day folder |',
         '|---|---|---|---|---|---|---|---|']
    spec_total = fee_total = 0
    for day in WINDOW:
        idx = [i for i, p in enumerate(fills) if tday(p['ict']) == day]
        dmy = day.strftime('%d%m%Y')
        files = sorted(os.path.basename(f) for f in glob.glob(os.path.join(DAILY, dmy, f'{dmy}_*')))
        if not idx and not files:
            continue
        tags = [mrows.get(i, {}).get('tag', '?') for i in idx]
        spec = [mrows.get(i, {}) for i in idx if mrows.get(i, {}).get('tag') == 'SPEC']
        closing = sum(1 for m in spec if m.get('closes_id'))
        fees = sum(fills[i]['fee'] for i in idx)
        spec_total += len(spec); fee_total += fees
        pv = ''
        tr = os.path.join(DAILY, dmy, f'{dmy}_team_review.md')
        if os.path.exists(tr):
            mt = re.search(r'Portfolio value:\**\s*([^\n]+)', open(tr, encoding='utf-8').read())
            pv = cell(mt.group(1), 60) if mt else 'not recorded'
        L.append(f"| {day.strftime('%a %d %b')} | {len(idx)} | {tags.count('PRIMARY')} | {len(spec) - closing} / {closing} | {spec_total} of 15 | {fees:,.0f} | {pv or 'no team review'} | [{dmy}/]({dmy}/): {', '.join(files)} |")
    prim = {}
    for i, p in enumerate(fills):
        if mrows.get(i, {}).get('tag') == 'PRIMARY' and p['side'] == 'BUY':
            q, u = prim.get(p['ccy'], (0, 0))
            prim[p['ccy']] = (q + p['qty'], u + p['usd'])
    L += ['', '## Totals to date', '', f"- Speculative transactions: {spec_total} (floor 15).", f"- Fees: USD {fee_total:,.0f} (USD 10 per ticket assumed; open question 17)."]
    need = {'CNH': ('CNY supplier payment', 1_000_000), 'JPY': ('JPY lease', 50_000_000)}
    for c, (q, u) in sorted(prim.items()):
        if c == 'EUR':
            L.append(f"- EUR reserve: EUR {q:,.0f} for USD {u:,.2f} (target at least USD 250,000; short by USD {max(0, 250000 - u):,.2f}).")
        else:
            name, target = need.get(c, (c, 0))
            L.append(f"- {name}: {c} {q:,.0f} of {target:,.0f} for USD {u:,.2f} (average {u / q:.7f}).")
    path = os.path.join(DAILY, 'overall_summary.md')
    open(path, 'w', encoding='utf-8').write('\n'.join(L).rstrip() + '\n')
    return path


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else datetime.now(ICT).strftime('%d%m%Y')
    day = datetime.strptime(arg, '%d%m%Y').date()
    os.makedirs(DAILY, exist_ok=True)
    fills, members = platform_fills(), member_rows()
    mrows = match_members(fills, members)
    notes = attach_notes(fills, trade_notes())
    p1, trades = build_trade_log(day, fills, mrows, notes)
    p2, n_an = build_reviews(day, trades)
    p4, prim = build_primary(WINDOW[-1], fills, mrows)
    p5, spec = build_speculate(WINDOW[-1], fills, mrows, notes)
    p3 = build_overall(fills, mrows)
    bad = [t for t in trades if t['check'] != 'OK']
    print(f"{rel(p1)}: {len(trades)} trades ({len(bad)} to check)")
    for t in bad:
        print(f"  CHECK {t['id'] or t['symbol']} {t['time_ict']}: {t['check']}")
    print(f"{rel(p2)}: {n_an} analyses")
    print(f"{rel(p4)}: " + '; '.join(f"{c} {q:,.0f} for USD {u:,.2f} ({n} tickets)" for c, (q, u, f, n) in sorted(prim.items())))
    print(f"{rel(p5)}: {len(spec)} SPEC positions, {sum(1 for x in spec if x['status'] != 'CLOSED')} open")
    for x in spec:
        if x['status'] != 'CLOSED':
            print(f"  {x['id']} {x['ccy']} {int(x['qty_open']):,}: stop USD {x['stop_usd']}, move stop at USD {x['move_stop_at_usd']}, target USD {x['target_usd']}")
    print(rel(p3))
    tr = os.path.join(DAILY, arg, f"{arg}_team_review.md")
    if not os.path.exists(tr):
        print(f"Still to write: {rel(tr)} (team review; template in trading/daily/README.md)")


if __name__ == '__main__':
    main()

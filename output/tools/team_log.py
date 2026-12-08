"""Build the team trading log from the members' trade logs and check it against the platform.

Usage:  python3 output/tools/team_log.py

Inputs (read only):
  trading/trade-log/<initials>.csv         one file per member (files starting with _ ignored)
  trading/platform/transaction_history.csv  fills transcribed from the StockTrak Transaction History
                                            screen (platform time = New York; see trading/platform/README.md)
Output (regenerated every run; never edit by hand):
  trading/analysis/team_log.csv             every platform fill in ICT, matched to its member row
It prints mismatches (fill, amount, fee, time), platform fills missing from the member logs,
member rows missing from the platform, and totals by currency. Exit code 1 on any mismatch.
"""
import csv, glob, os, sys
from datetime import datetime
from zoneinfo import ZoneInfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
NY, ICT = ZoneInfo('America/New_York'), ZoneInfo('Asia/Ho_Chi_Minh')


def num(x):
    try:
        return float(str(x).replace(',', '').replace('$', '').strip())
    except ValueError:
        return None


def load_members():
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'trading', 'trade-log', '*.csv'))):
        if os.path.basename(f).startswith('_'):
            continue
        with open(f, newline='', encoding='utf-8') as fh:
            rows += list(csv.DictReader(fh))
    return rows


def load_platform():
    out = []
    with open(os.path.join(ROOT, 'trading', 'platform', 'transaction_history.csv'), newline='', encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            ny = datetime.strptime(r['trade_date_ny'], '%m/%d/%Y %H:%M').replace(tzinfo=NY)
            ict = ny.astimezone(ICT)
            qty, amt = num(r['qty']), abs(num(r['amount']))
            out.append(dict(r, ccy=r['symbol'].split('/')[0], qty=qty, usd=amt, fee=abs(num(r['commission'])),
                            side='BUY' if 'Buy' in r['type'] else 'SELL',
                            date_ict=ict.strftime('%Y-%m-%d'), time_ict=ict.strftime('%H:%M'),
                            rate_exact=amt / qty))
    return out


def main():
    members, platform = load_members(), load_platform()
    used, out, problems = set(), [], []
    for p in platform:
        cands = [m for m in members if m['id'] not in used and m['deal_ccy'] == p['ccy']
                 and num(m['amount']) == p['qty'] and m['side'] == p['side']]
        exact = [m for m in cands if abs(num(m['usd_value']) - p['usd']) < 0.005]
        m = (exact or [m for m in cands if m['date_ict'] == p['date_ict'] and m['time_ict'] == p['time_ict']] or [None])[0]
        note = []
        if m is None:
            problems.append(f"MISSING from member logs: {p['symbol']} {p['side']} {p['qty']:,.0f} at {p['date_ict']} {p['time_ict']} ICT (USD {p['usd']:,.2f})")
        else:
            used.add(m['id'])
            if abs(num(m['usd_value']) - p['usd']) >= 0.005:
                note.append(f"usd_value {m['usd_value']} vs platform {p['usd']:.2f}")
            if num(m['fee_usd']) != p['fee']:
                note.append(f"fee {m['fee_usd']} vs platform {p['fee']:g}")
            if (m['date_ict'], m['time_ict']) != (p['date_ict'], p['time_ict']):
                note.append(f"time {m['date_ict']} {m['time_ict']} vs platform {p['date_ict']} {p['time_ict']} ICT")
            if p['ccy'] in ('EUR', 'CNH') and num(m['price']) != num(p['price_paid']):
                note.append(f"price {m['price']} vs platform {p['price_paid']}")
            for n in note:
                problems.append(f"MISMATCH {m['id']}: {n}")
        out.append({'date_ict': p['date_ict'], 'time_ict': p['time_ict'], 'time_ny': p['trade_date_ny'],
                    'id': m['id'] if m else '', 'member': m['member'] if m else '', 'tag': m['tag'] if m else '',
                    'symbol': p['symbol'], 'side': p['side'], 'qty': f"{p['qty']:.0f}",
                    'price_paid': p['price_paid'], 'rate_exact': f"{p['rate_exact']:.7f}",
                    'usd_amount': f"{p['usd']:.2f}", 'fee_usd': f"{p['fee']:g}",
                    'check': 'OK' if m and not note else ('MISSING' if not m else '; '.join(note)),
                    'source': p['source']})
    for m in members:
        if m['id'] not in used:
            problems.append(f"NOT ON PLATFORM list: {m['id']} ({m['deal_ccy']} {m['amount']} at {m['date_ict']} {m['time_ict']}); add its fill to trading/platform/transaction_history.csv")

    out.sort(key=lambda r: (r['date_ict'], r['time_ict']))
    path = os.path.join(ROOT, 'trading', 'analysis', 'team_log.csv')
    with open(path, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0].keys()))
        w.writeheader(); w.writerows(out)

    print(f"Team log: {len(out)} platform fills -> {os.path.relpath(path, ROOT)}")
    tot = {}  # buys and sells kept apart (a SELL closes a SPEC position; summing both overstated "bought")
    for r in out:
        k = (r['symbol'].split('/')[0], r['tag'] or '?', (r.get('side') or 'BUY').upper())
        q, u, f = tot.get(k, (0, 0, 0))
        tot[k] = (q + abs(float(r['qty'])), u + abs(float(r['usd_amount'])), f + float(r['fee_usd']))
    for (c, t, s), (q, u, f) in sorted(tot.items()):
        verb = 'sold' if s == 'SELL' else 'bought'
        print(f"  {t:7} {c}: {q:,.0f} {verb} for USD {u:,.2f} + USD {f:,.0f} fees (average {u / q:.7f} USD per {c})")
    for (c, t) in sorted({(c, t) for c, t, _ in tot}):
        if (c, t, 'SELL') in tot:
            qb, ub, _ = tot.get((c, t, 'BUY'), (0, 0, 0)); qs, us, _ = tot[(c, t, 'SELL')]
            print(f"  {t:7} {c}: net held {qb - qs:,.0f}; realised on closed quantity, before fees: USD {us - ub * (qs / qb if qb else 0):,.2f}" if qb - qs else
                  f"  {t:7} {c}: all closed; realised before fees USD {us - ub:,.2f}")
    print(f"  Fees in total: USD {sum(v[2] for v in tot.values()):,.0f}")
    print('\n'.join(problems) if problems else 'All platform fills match the member logs (amount, fee, time ICT, price).')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()

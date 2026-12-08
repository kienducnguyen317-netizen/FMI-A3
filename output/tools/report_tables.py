#!/usr/bin/env python3
"""Report tables from the platform fills (trading/analysis/team_log.csv, built by team_log.py).

Table 1.1: primary purchases by currency (tickets, units, USD cost, fees, value at a reference quote).
Table 2.1: speculative positions (open, close, USD result before fees).
Reference quotes: StockTrak order screens 09:03-09:04 ICT 8 Dec 2026
(data/screenshots/kn_20261208_090*_StockTrak_*.png; 08122026_daily_forecast.md).
JPY/USD is shown to five decimals only, so the JPY value carries +/- USD 250 per 50m JPY.
"""
import csv, collections
REF = {'EUR': 1.08668, 'CNH': 0.14986, 'JPY': 0.00624}
rows = list(csv.DictReader(open('trading/analysis/team_log.csv')))
prim = collections.OrderedDict()
for r in rows:
    if r['tag'] != 'PRIMARY': continue
    c = r['symbol'].split('/')[0]
    t = prim.setdefault(c, [0, 0.0, 0.0, 0.0, r['date_ict'], r['date_ict']])
    t[0] += 1; t[1] += float(r['qty']); t[2] += float(r['usd_amount']); t[3] += float(r['fee_usd'])
    t[4] = min(t[4], r['date_ict']); t[5] = max(t[5], r['date_ict'])
print('Table 1.1 primary purchases (value at 8 Dec 09:04 ICT quote)')
tot = [0, 0, 0, 0, 0]
for c, (n, q, u, f, d0, d1) in prim.items():
    v = q * REF[c]; g = v - u
    print(f'{c}: {n} tickets {d0}..{d1}; {q:,.0f} for USD {u:,.2f} + fees {f:,.0f}; avg {u/q:.7f}; value USD {v:,.2f}; change USD {g:+,.2f}')
    tot = [tot[0]+n, 0, tot[2]+u, tot[3]+f, tot[4]+g]
print(f'Total: {tot[0]} tickets; USD {tot[2]:,.2f} + fees {tot[3]:,.0f}; change USD {tot[4]:+,.2f} before fees, {tot[4]-tot[3]:+,.2f} after')
print('\nTable 2.1 speculative transactions')
for r in rows:
    if r['tag'] == 'SPEC':
        print(f"{r['id']} {r['date_ict']} {r['time_ict']} {r['side']} {r['symbol']} {float(r['qty']):,.0f} at {r['price_paid']} USD {float(r['usd_amount']):,.2f} fee {r['fee_usd']}")
k4 = [r for r in rows if r['id'] == 'KN-004'][0]
print(f"KN-004 open: value at 09:04 USD {float(k4['qty'])*REF['JPY']:,.2f} vs cost {float(k4['usd_amount']):,.2f}: {float(k4['qty'])*REF['JPY']-float(k4['usd_amount']):+,.2f}")

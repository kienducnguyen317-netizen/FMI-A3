"""Check the team trade log (trading/trade-log/*.csv) against the case rules and summarise it.

Usage:  python3 output/tools/tradelog_check.py [trade-log-dir]

Reads every CSV in the folder (one file per member; files starting with _ are ignored).
Never invents data: it only validates and counts what the members entered.
Checks: required fields, tags, sides, deal limits (Practical case 5), duplicate IDs,
primary-task progress (EUR reserve of at least 5% of the account, CNY 1,000,000, JPY 50,000,000) and the speculative count.
Exit code 1 if any ERROR is found.
"""
import csv, glob, os, sys
from collections import defaultdict

LIMITS = {  # deal amount in the currency named, per transaction (Practical case 5, same limits as case 3)
    'CNY': (100_000, 500_000), 'GBP': (10_000, 50_000), 'JPY': (5_000_000, 15_000_000),
    'EUR': (10_000, 50_000), 'AUD': (10_000, 100_000)}
ACCOUNT_USD = 5_000_000
# Practical case 5 (Corporation 5, Europe; announced 2 Dec 2026): EUR is the local currency
PRIMARY_TARGETS = {'CNY': 1_000_000, 'JPY': 50_000_000}   # currency units to buy (CNH counts as CNY)
RESERVE_CCY = 'EUR'
RESERVE_USD = 0.05 * ACCOUNT_USD                          # at least 5% of USD 5m, valued in USD
TAGS = {'PRIMARY', 'SPEC'}
SIDES = {'BUY', 'SELL'}  # buy and sell only, no SHORT or COVER (author, 2 Dec 2026)
REQ_ALL = ['id', 'date_ict', 'time_ict', 'member', 'tag', 'pair', 'side', 'deal_ccy', 'amount', 'price', 'usd_value', 'fee_usd', 'macro_driver']
REQ_SPEC = ['thesis', 'asm2_link', 'trigger_source', 'expectation_priced', 'stop', 'target', 'size_pct_account']


def num(x):
    try:
        return float(str(x).replace(',', '').strip())
    except ValueError:
        return None


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', '..', 'trading', 'trade-log')
    files = [f for f in sorted(glob.glob(os.path.join(d, '*.csv'))) if not os.path.basename(f).startswith('_')]
    rows, errors, warns = [], [], []
    for f in files:
        with open(f, newline='', encoding='utf-8') as fh:
            for n, r in enumerate(csv.DictReader(fh), start=2):
                r = {k: (v or '').strip() for k, v in r.items() if k}
                if not any(r.values()):
                    continue
                r['_src'] = f'{os.path.basename(f)}:{n}'
                # StockTrak trades the yuan as CNH (offshore); the case calls it CNY. Count both as the case's yuan.
                if (r.get('deal_ccy') or '').strip().upper() == 'CNH':
                    r['deal_ccy'] = 'CNY'
                rows.append(r)
    if not rows:
        print('No trades logged yet.'); return 0
    seen = set()
    for r in rows:
        where = r['_src']
        tag = r.get('tag', '').upper(); side = r.get('side', '').upper(); ccy = r.get('deal_ccy', '').upper()
        # A closing order (closes_id set) has no stop or target of its own: they belong to the trade it closes.
        req_spec = [k for k in REQ_SPEC if not (r.get('closes_id') and k in ('stop', 'target'))]
        for k in REQ_ALL + (req_spec if tag == 'SPEC' else []):
            if not r.get(k):
                errors.append(f'{where}: missing {k}')
        if r.get('id') in seen:
            errors.append(f'{where}: duplicate id {r["id"]}')
        seen.add(r.get('id'))
        if tag not in TAGS: errors.append(f'{where}: tag must be PRIMARY or SPEC')
        if side not in SIDES: errors.append(f'{where}: side must be BUY or SELL (no shorting)')
        amt = num(r.get('amount'))
        if amt is None: errors.append(f'{where}: amount is not a number')
        elif ccy in LIMITS:
            lo, hi = LIMITS[ccy]
            if not lo <= amt <= hi:
                errors.append(f'{where}: {ccy} {amt:,.0f} outside deal limits {lo:,} to {hi:,}')
        elif ccy != 'USD':
            warns.append(f'{where}: no deal limit known for {ccy}')
        for k in ('usd_value', 'fee_usd'):
            if num(r.get(k)) is None and r.get(k): errors.append(f'{where}: {k} is not a number')
        if r.get('closes_id') and r['closes_id'] not in {x.get('id') for x in rows}:
            warns.append(f'{where}: closes_id {r["closes_id"]} not found')

    prim = [r for r in rows if r.get('tag', '').upper() == 'PRIMARY']
    spec = [r for r in rows if r.get('tag', '').upper() == 'SPEC']
    spec_open = [r for r in spec if not r.get('closes_id')]
    print(f'Trades logged: {len(rows)} (PRIMARY {len(prim)}, SPEC {len(spec)})')
    # Author decision (5 Dec 2026): every transaction counts towards the case's 15; PRIMARY and SPEC are labels for purpose only.
    print(f'Transactions towards the 15: {len(rows)} (all trades count; author decision 5 Dec; PRIMARY/SPEC is a purpose label)')
    if len(rows) < 15: print(f'  {15 - len(rows)} more needed at the case minimum (the lecturer asks for as many as the strategy supports)')
    print(f'SPEC orders: {len(spec)} (of which opening orders {len(spec_open)})')

    bought = defaultdict(float); usd_res = 0.0; tickets = defaultdict(int)
    for r in prim:
        if r.get('side', '').upper() != 'BUY': continue
        c = r.get('deal_ccy', '').upper(); a = num(r.get('amount')) or 0
        bought[c] += a; tickets[c] += 1
        if c == RESERVE_CCY: usd_res += num(r.get('usd_value')) or 0
    print('Primary task progress (BUY tickets tagged PRIMARY):')
    for c, t in PRIMARY_TARGETS.items():
        flag = 'met' if bought[c] >= t else f'short by {t - bought[c]:,.0f}'
        over = f' (over by {bought[c] - t:,.0f}: nothing should be bought beyond the requirement)' if bought[c] > t else ''
        print(f'  {c}: {bought[c]:,.0f} of {t:,.0f} in {tickets[c]} ticket(s): {flag}{over}')
    flag = 'met' if usd_res >= RESERVE_USD else f'short by USD {RESERVE_USD - usd_res:,.0f}'
    print(f'  {RESERVE_CCY} reserve (local currency): USD {usd_res:,.0f} of USD {RESERVE_USD:,.0f} (5% of the account) in {tickets[RESERVE_CCY]} ticket(s): {flag}')

    fees = sum(num(r.get('fee_usd')) or 0 for r in rows)
    print(f'Fees logged: USD {fees:,.2f} (fee rule unconfirmed, open question 17)')
    by_m = defaultdict(int)
    for r in rows: by_m[r.get('member', '?')] += 1
    print('Trades by member: ' + ', '.join(f'{m} {n}' for m, n in sorted(by_m.items())))
    by_t = defaultdict(int)
    for r in spec: by_t[r.get('thesis', '?')] += 1
    if by_t: print('SPEC orders by thesis: ' + ', '.join(f'{t} {n}' for t, n in sorted(by_t.items())))
    for w in warns: print('WARN', w)
    for e in errors: print('ERROR', e)
    print(f'{len(errors)} error(s), {len(warns)} warning(s)')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())

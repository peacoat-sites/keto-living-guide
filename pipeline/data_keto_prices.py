"""Keto grocery price index from BLS average retail prices (U.S. city average). Writes data/keto_prices.json.
Usage: python pipeline/data_keto_prices.py"""
import json, urllib.request
from datetime import date
from pathlib import Path

H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36', 'Accept': 'application/json', 'Content-Type': 'application/json'}
ITEMS = [('APU0000708111', 'Eggs, grade A large', 'dozen', 2), ('APU0000703112', 'Ground beef, 100% beef', 'lb', 2), ('APU0000704111', 'Bacon, sliced', 'lb', 1),
         ('APU0000FF1101', 'Chicken breast, boneless', 'lb', 2), ('APU0000703613', 'Sirloin steak, USDA Choice, boneless', 'lb', 1), ('APU0000FS1101', 'Butter, stick', 'lb', 1),
         ('APU0000710212', 'Cheddar cheese', 'lb', 1), ('APU0000712211', 'Iceberg lettuce', 'lb', 1), ('APU0000712311', 'Tomatoes, field grown', 'lb', 1)]
CPI = 'CUUR0000SAF11'
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
y = date.today().year
body = json.dumps({'seriesid': [s for s, *_ in ITEMS] + [CPI], 'startyear': str(y - 7), 'endyear': str(y)}).encode()
res = json.loads(urllib.request.urlopen(urllib.request.Request('https://api.bls.gov/publicAPI/v1/timeseries/data/', data=body, headers=H), timeout=120).read())
assert res['status'] == 'REQUEST_SUCCEEDED', res.get('message')
series = {}
for s in res['Results']['series']:
    series[s['seriesID']] = {(int(p['year']), int(p['period'][1:])): float(p['value']) for p in s['data'] if p['period'].startswith('M') and p['period'] != 'M13' and p['value'] not in ('-', '')}
latest = min(max(v) for k, v in series.items() if v)
ly, lm = latest
cands = [(ly - 1, lm), (ly - 1, lm - 1) if lm > 1 else (ly - 2, 12), (ly - 1, lm + 1) if lm < 12 else (ly, 1)]
year_ago = max(cands, key=lambda ym: sum(1 for v in series.values() if ym in v))
base = (2020, 1)


def price(sid, ym):
    v = series.get(sid, {})
    return v.get(ym)


rows, basket = [], {'now': 0, 'ago': 0, 'base': 0}
for sid, label, unit, qty in ITEMS:
    now, ago, b = price(sid, latest), price(sid, year_ago), price(sid, base)
    if now is None:
        continue
    rows.append(dict(item=label, unit=unit, qty=qty, now=now, ago=ago, base=b))
    if ago and b:
        basket['now'] += now * qty; basket['ago'] += ago * qty; basket['base'] += b * qty
cpi_y = (price(CPI, latest) / price(CPI, year_ago) - 1) if price(CPI, latest) and price(CPI, year_ago) else None
cpi_b = (price(CPI, latest) / price(CPI, base) - 1) if price(CPI, latest) and price(CPI, base) else None
chg = lambda a, b: (a / b - 1) if a and b else None
pc = lambda x: f'{x * 100:+.1f}%' if x is not None else 'n/a'
mname = f'{MON[lm - 1]} {ly}'
aname = f'{MON[year_ago[1] - 1]} {year_ago[0]}'
up = sorted([r for r in rows if r['ago']], key=lambda r: -chg(r['now'], r['ago']))
lst = lambda rs: ', '.join(r['item'].split(',')[0].lower() + ' (' + pc(chg(r['now'], r['ago'])) + ')' for r in rs)
by = chg(basket['now'], basket['ago']); bb = chg(basket['now'], basket['base'])
findings = [
    f"A sample weekly keto grocery list (two dozen eggs, two pounds each of ground beef and chicken breast, plus bacon, sirloin, butter, cheddar, lettuce and tomatoes) cost ${basket['now']:.2f} at average U.S. prices in {mname}.",
    f"That is {pc(by)} from {aname}" + (f", compared with {pc(cpi_y)} for all grocery prices (CPI food at home)." if cpi_y is not None else '.'),
    f"Since January 2020 the same list is up {pc(bb)}" + (f", versus {pc(cpi_b)} for groceries overall." if cpi_b is not None else '.'),
    f"Biggest increases since {aname}: {lst(up[:3])}. " + (f"Biggest drops: {lst([r for r in up if chg(r['now'], r['ago']) < 0][::-1][:2])}." if chg(up[-1]['now'], up[-1]['ago']) < 0 else f"Smallest increases: {lst(up[-2:][::-1])}."),
]
out = {
    'title': f'Keto Grocery Price Index, {mname}',
    'as_of': f'BLS average prices for {mname}, retrieved {date.today().isoformat()}',
    'source': 'U.S. Bureau of Labor Statistics, Average Price Data (U.S. city average)',
    'source_url': 'https://www.bls.gov/cpi/factsheets/average-prices.htm',
    'findings': findings,
    'bars': {'title': 'Price change since January 2020', 'items': [{'label': r['item'].split(',')[0], 'value': round(chg(r['now'], r['base']) * 100, 1), 'display': pc(chg(r['now'], r['base']))}
                                                               for r in sorted([r for r in rows if r['base']], key=lambda r: -chg(r['now'], r['base']))]},
    'note': ('Prices are BLS average retail prices, U.S. city average, not seasonally adjusted. The year-earlier column uses ' + aname + (' because BLS did not publish prices for ' + MON[lm - 1] + ' ' + str(ly - 1) + '. ' if year_ago != (ly - 1, lm) else '. ') + 'Weekly list quantities: eggs 2 dozen, ground beef 2 lb, chicken breast 2 lb, and 1 lb each of the rest. '
             'CPI food at home is the BLS Consumer Price Index for groceries. Your store and region will differ from the national average.'),
    'search': False,
    'columns': [{'key': 'item', 'label': 'Item', 'primary': True}, {'key': 'now', 'label': mname}, {'key': 'ago', 'label': aname},
                {'key': 'chg', 'label': 'Change'}, {'key': 'base', 'label': 'Jan 2020'}, {'key': 'since', 'label': 'Since Jan 2020'}],
    'rows': [{'item': f"{r['item']} (per {r['unit']})", 'now': f"${r['now']:.2f}", 'ago': f"${r['ago']:.2f}" if r['ago'] else 'n/a', 'chg': pc(chg(r['now'], r['ago'])),
              'base': f"${r['base']:.2f}" if r['base'] else 'n/a', 'since': pc(chg(r['now'], r['base']))} for r in rows]
            + [{'item': 'Weekly keto list (total)', 'now': f"${basket['now']:.2f}", 'ago': f"${basket['ago']:.2f}", 'chg': pc(by), 'base': f"${basket['base']:.2f}", 'since': pc(bb)}],
}
Path('data/keto_prices.json').write_text(json.dumps(out, indent=1), encoding='utf-8')
print('\n'.join(findings))

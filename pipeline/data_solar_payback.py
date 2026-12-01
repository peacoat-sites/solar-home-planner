"""Solar payback by state: EIA residential electricity prices (year to date) x NASA POWER irradiance at each state's population center.
Writes data/solar_payback.json. Usage: python pipeline/data_solar_payback.py"""
import csv, html, io, json, re, time, urllib.request
from datetime import date
from pathlib import Path

UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36',
      'Accept': 'text/html,application/json,*/*', 'Accept-Language': 'en-US,en;q=0.9'}
EIA = 'https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_b'
CENPOP = 'https://www2.census.gov/geo/docs/reference/cenpop2020/CenPop2020_Mean_ST.txt'
POWER = 'https://power.larc.nasa.gov/api/temporal/climatology/point?parameters=ALLSKY_SFC_SW_DWN&community=RE&longitude={lon}&latitude={lat}&format=JSON'
PR, KW, COSTS = 0.80, 6, (2.50, 3.00, 3.50)


def fetch(url):
    for a in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read().decode('utf-8', 'replace')
        except Exception:
            time.sleep(10 * (a + 1))
    raise RuntimeError(url)


page = fetch(EIA)
period = 'year to date through ' + re.search(r'Year-to-Date through (\w+ \d{4})', page).group(1)
heads = [re.sub(r'<[^>]+>|\s+', ' ', h).strip() for h in re.findall(r'<th[^>]*>(.*?)</th>', page, re.S)]
yr_cols = [h for h in heads if re.search(r'\d{4}', h)][:2]
price = {}
for r in re.findall(r'<tr[^>]*>(.*?)</tr>', page, re.S):
    cells = [html.unescape(re.sub(r'<[^>]+>', '', c)).strip() for c in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
    if len(cells) >= 3:
        try:
            price[cells[0]] = (float(cells[1]), float(cells[2]))
        except ValueError:
            pass
nm_path = Path('data/net_metering.json')
policy = {r['state']: r['policy'] for r in json.loads(nm_path.read_text(encoding='utf-8'))['rows']} if nm_path.exists() else {}
rows = []
for c in csv.DictReader(io.StringIO(fetch(CENPOP).lstrip('﻿'))):
    name = c['STNAME']
    if name not in price or name == 'Puerto Rico':
        continue
    ghi = json.loads(fetch(POWER.format(lon=float(c['LONGITUDE']), lat=float(c['LATITUDE']))))['properties']['parameter']['ALLSKY_SFC_SW_DWN']['ANN']
    per_kw = ghi * 365 * PR
    cents, prev = price[name]
    savings = per_kw * KW * cents / 100
    rows.append(dict(state=name, cents=cents, chg=(cents - prev) / prev, per_kw=per_kw, savings=savings,
                     pb={cost: cost * KW * 1000 / savings for cost in COSTS}, policy=policy.get(name, '')))
    time.sleep(0.5)
us = price.get('U.S. Total')
fast = sorted(rows, key=lambda r: r['pb'][3.00])
full = [r for r in fast if r['policy'].startswith('Full retail')]
under10 = sum(1 for r in full if r['pb'][3.00] <= 10)
reduced = [r['state'] for r in fast if r['policy'] and not r['policy'].startswith('Full retail')][:2]
plus = lambda r: '' if r['policy'].startswith('Full retail') else '+'
lst = lambda rs: ', '.join(r['state'] + ' (' + f"{r['pb'][3.00]:.1f}" + ' yrs)' for r in rs)
findings = [
    f"U.S. homes paid an average of {us[0]:.2f} cents per kWh for electricity ({period}), "
    f"{'up' if us[0] > us[1] else 'down'} {abs(us[0] - us[1]) / us[1] * 100:.1f}% from a year earlier." if us else '',
    f"Among the {len(full)} states with full retail net metering, a $3.00-per-watt system with no federal tax credit pays for itself fastest in {lst(full[:3])}.",
    f"Slowest among those states: {lst(full[-3:][::-1])}. In {under10} of them, payback comes within 10 years.",
    f"High-price states such as {' and '.join(reduced)} use net billing, which pays less for exported power, so their figures here are best cases: real payback depends on how much of your solar you use at home.",
    'Payback is shorter when your quote is lower: at $2.50 per watt every figure falls by about a sixth, and at $3.50 it rises by a sixth.',
]
out = {
    'title': 'Solar Payback by State: Electricity Prices and Sun',
    'as_of': f'EIA prices {period}; NASA POWER long-term solar climatology; retrieved {date.today().isoformat()}',
    'source': 'U.S. Energy Information Administration and NASA POWER',
    'source_url': 'https://www.eia.gov/electricity/monthly/',
    'findings': [f for f in findings if f],
    'bars': {'title': 'Fastest payback at $3.00 per watt, full net metering states (years)', 'items': [{'label': r['state'], 'value': round(r['pb'][3.00], 1), 'display': f"{r['pb'][3.00]:.1f} yrs"} for r in full[:12]]},
    'note': (f'Residential price = EIA average residential price, {period}. Output = NASA POWER annual average solar radiation at the state\'s 2020 population center x 365 days x {PR:.0%} '
             f'system performance, per kW of panels (flat-plate estimate; tilted roofs usually produce somewhat more). Savings assume a {KW} kW system whose output offsets electricity at the '
             'residential price; in states with net billing or no statewide net metering, exported power earns less, so payback is longer and those figures are marked + as best cases. Payback = installed price x system size / yearly savings, '
             'with no federal tax credit and no state rebates.'),
    'search_placeholder': 'Search your state…',
    'filters': [{'key': 'policy', 'label': 'Export credit'}],
    'columns': [{'key': 'state', 'label': 'State', 'primary': True}, {'key': 'cents', 'label': 'Price (¢/kWh)'}, {'key': 'chg', 'label': 'vs last year'},
                {'key': 'per_kw', 'label': 'kWh per kW'}, {'key': 'savings', 'label': f'Savings/yr ({KW} kW)'},
                {'key': 'pb250', 'label': 'Payback at $2.50/W'}, {'key': 'pb300', 'label': 'at $3.00/W'}, {'key': 'pb350', 'label': 'at $3.50/W'},
                {'key': 'policy', 'label': 'Export credit'}],
    'rows': [{'state': r['state'], 'cents': f"{r['cents']:.2f}", 'chg': f"{r['chg'] * 100:+.1f}%", 'per_kw': f"{r['per_kw']:,.0f}", 'savings': f"${r['savings']:,.0f}",
              'pb250': f"{r['pb'][2.50]:.1f}{plus(r)} yrs", 'pb300': f"{r['pb'][3.00]:.1f}{plus(r)} yrs", 'pb350': f"{r['pb'][3.50]:.1f}{plus(r)} yrs", 'policy': r['policy']} for r in fast],
}
Path('data/solar_payback.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
print(period, yr_cols); print('\n'.join(out['findings'])); print(len(rows), 'states')

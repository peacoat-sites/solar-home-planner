#!/usr/bin/env python3
"""Fetch solar production potential by state from NASA POWER -> data/solar_states.json.
Keyless, official NASA data. Uses annual average solar irradiance (peak sun hours/day),
then estimates production for a standard 6 kW residential system.
  Annual kWh = system_kW x peak_sun_hours x 365 x performance_ratio
Runs in GitHub Actions (unrestricted network).
"""
import urllib.request, urllib.parse, json, os, sys, time, re, html
from datetime import date

DEST = sys.argv[1] if len(sys.argv) > 1 else "data/solar_states.json"
SYSTEM_KW = 6
PERF_RATIO = 0.80          # real-world system losses (inverter, wiring, soiling, temp)
EIA = "https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_b"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36", "Accept": "text/html,*/*", "Accept-Language": "en-US,en;q=0.9"}


def eia_prices():
    """Average residential price (cents/kWh, year to date) by state from EIA Electric Power Monthly Table 5.6.B."""
    page = urllib.request.urlopen(urllib.request.Request(EIA, headers=UA), timeout=120).read().decode("utf-8", "replace")
    period = re.search(r"Year-to-Date through (\w+ \d{4})", page).group(1)
    out = {}
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
        if len(cells) >= 2:
            try:
                out[cells[0]] = float(cells[1])
            except ValueError:
                pass
    return period, out


PERIOD, PRICE = eia_prices()

LOCATIONS = [
    ("Arizona", 33.45, -112.07), ("Nevada", 36.17, -115.14), ("New Mexico", 35.08, -106.65),
    ("California", 34.05, -118.24), ("Texas", 30.27, -97.74), ("Florida", 25.76, -80.19),
    ("Colorado", 39.74, -104.99), ("Georgia", 33.75, -84.39), ("North Carolina", 35.78, -78.64),
    ("New York", 40.71, -74.01), ("Illinois", 41.88, -87.63), ("Massachusetts", 42.36, -71.06),
    ("Ohio", 39.96, -82.99), ("Michigan", 42.33, -83.05), ("Oregon", 45.51, -122.68),
    ("Washington", 47.61, -122.33),
]
BASE = "https://power.larc.nasa.gov/api/temporal/climatology/point"

def peak_sun_hours(lat, lon):
    params = urllib.parse.urlencode({
        "parameters": "ALLSKY_SFC_SW_DWN", "community": "RE",
        "longitude": lon, "latitude": lat, "format": "JSON",
    })
    data = json.loads(urllib.request.urlopen(urllib.request.Request(f"{BASE}?{params}", headers={"User-Agent": "solar-data/1.0"}), timeout=30).read())
    return data["properties"]["parameter"]["ALLSKY_SFC_SW_DWN"].get("ANN")

out = []
for state, lat, lon in LOCATIONS:
    try:
        sun = peak_sun_hours(lat, lon)
        if not sun:
            print(f"  {state}: no data", file=sys.stderr); continue
        annual_kwh = round(SYSTEM_KW * sun * 365 * PERF_RATIO)
        out.append({
            "state": state,
            "sun_hours": round(sun, 1),
            "annual_kwh": annual_kwh,
            "cents": PRICE[state],
            "est_savings": round(annual_kwh * PRICE[state] / 100),
        })
        print(f"  {state}: {round(sun,1)} sun-hrs, {annual_kwh} kWh/yr, {PRICE[state]}c, ~${round(annual_kwh*PRICE[state]/100)}/yr")
        time.sleep(0.8)
    except Exception as e:
        print(f"  ERROR {state}: {e}", file=sys.stderr)

if not out:
    print("No data fetched — leaving existing file untouched"); sys.exit(0)

out.sort(key=lambda x: x["annual_kwh"], reverse=True)
result = {
    "title": "Solar Production Potential by State",
    "system": f"{SYSTEM_KW} kW residential rooftop (80% performance ratio)",
    "rate_period": f"year to date through {PERIOD}",
    "us_cents": PRICE.get("U.S. Total"),
    "as_of": date.today().isoformat(),
    "source": "NASA POWER (power.larc.nasa.gov) and U.S. EIA Electric Power Monthly",
    "states": out,
}
_dir = os.path.dirname(DEST)
if _dir:
    os.makedirs(_dir, exist_ok=True)
with open(DEST, "w", encoding="utf-8") as fh:
    json.dump(result, fh, indent=2)
print(f"\nWrote {len(out)} states to {DEST}")

"""Download CEDA's public Agmarknet historical daily price series.

The prices endpoint's ``map`` response is district-aggregated, not individual
mandi records. Keep that provenance explicit; this CSV is suitable for offline
experiments and must not be silently presented as live market-level data.

Example (from ml_service):
    python training/download_ceda_history.py --start-date 2025-01-01 --end-date 2025-10-30
"""
import argparse
import csv
from datetime import date
from pathlib import Path
import sys
import time

import requests


BASE_URL = 'https://agmarknet.ceda.ashoka.edu.in/api'
OUTPUT = Path(__file__).resolve().parent / 'data' / 'ceda_agmarknet_district_prices.csv'
COMMODITIES = {
    'Tomato': (78, 'Tomato'),
    'Onion': (23, 'Onion'),
    'Potato': (24, 'Potato'),
    'Wheat': (1, 'Wheat'),
    'Rice': (3, 'Rice'),
    'Cotton': (15, 'Cotton'),
    # The CEDA record is specifically Green Chilli, not dried chillies.
    'Chillies': (87, 'Green Chilli'),
    'Soybean': (13, 'Soyabean'),
}
FIELDS = [
    'source', 'app_crop', 'ceda_commodity', 'date', 'state', 'state_id',
    'district', 'district_id', 'min_price', 'max_price', 'modal_price',
]


def fetch(session, crop, commodity_id, ceda_name, start_date, end_date):
    payload = {
        'state_id': 0,
        'commodity_id': commodity_id,
        'district_id': 0,
        'calculation_type': 'd',
        'chart_type': 'map',
        'start_date': f'{start_date}T00:00:00Z',
        'end_date': f'{end_date}T23:59:59Z',
    }
    for attempt in range(4):
        try:
            response = session.post(f'{BASE_URL}/prices', json=payload, timeout=90)
            response.raise_for_status()
            body = response.json()
            records = body.get('data', []) if isinstance(body, dict) else []
            rows = []
            for item in records:
                try:
                    price = float(item.get('p_modal') or 0)
                    day = date.fromisoformat(str(item.get('t', ''))[:10])
                except (TypeError, ValueError):
                    continue
                if price <= 0 or not item.get('state'):
                    continue
                rows.append({
                    'source': 'CEDA Agmarknet district aggregate',
                    'app_crop': crop,
                    'ceda_commodity': item.get('cmdty') or ceda_name,
                    'date': day.isoformat(),
                    'state': item.get('state'),
                    'state_id': item.get('state_id'),
                    'district': item.get('district'),
                    'district_id': item.get('district_id'),
                    'min_price': item.get('p_min'),
                    'max_price': item.get('p_max'),
                    'modal_price': price,
                })
            return rows
        except (requests.RequestException, ValueError) as error:
            if attempt == 3:
                raise RuntimeError(f'{crop}: request failed after 4 attempts: {error}') from error
            time.sleep(2 ** attempt)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start-date', default='2025-01-01')
    parser.add_argument('--end-date', default='2025-10-30')
    parser.add_argument('--output', type=Path, default=OUTPUT)
    args = parser.parse_args()
    start = date.fromisoformat(args.start_date)
    end = date.fromisoformat(args.end_date)
    if start > end:
        parser.error('--start-date must be on or before --end-date')

    session = requests.Session()
    session.headers.update({'Accept': 'application/json', 'User-Agent': 'AgriConnectResearch/1.0'})
    all_rows = []
    for index, (crop, (commodity_id, ceda_name)) in enumerate(COMMODITIES.items()):
        rows = fetch(session, crop, commodity_id, ceda_name, start.isoformat(), end.isoformat())
        all_rows.extend(rows)
        dates = sorted({row['date'] for row in rows})
        states = len({row['state'] for row in rows})
        print(f'{crop}: {len(rows)} district-day rows; {len(dates)} dates; '
              f'{states} states; {dates[0] if dates else "no data"} to '
              f'{dates[-1] if dates else "no data"}', flush=True)
        if index < len(COMMODITIES) - 1:
            time.sleep(1)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(all_rows)
    print(f'Saved {len(all_rows)} rows to {args.output}', flush=True)


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'ERROR: {error}', file=sys.stderr)
        raise SystemExit(1)

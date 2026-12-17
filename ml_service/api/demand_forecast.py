import os
from collections import defaultdict
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import requests

INDIA = ZoneInfo('Asia/Kolkata')
PAGE_SIZE = 1000
MAX_ROWS = 5000

COMMODITY_ALIASES = {
    'tomato': ('Tomato', 'Tomatoes'),
    'onion': ('Onion', 'Onions'),
    'potato': ('Potato', 'Potatoes'),
    'wheat': ('Wheat',),
    'rice': ('Rice',),
    'cotton': ('Cotton',),
    'chillies': ('Chillies', 'Chilli', 'Chili', 'Chilis'),
    'chilli': ('Chillies', 'Chilli', 'Chili', 'Chilis'),
    'soybean': ('Soybean', 'Soyabean', 'Soyabeans', 'Soya Bean', 'Soybeans'),
    'soyabean': ('Soybean', 'Soyabean', 'Soyabeans', 'Soya Bean', 'Soybeans'),
    'maize': ('Maize',),
    'sugarcane': ('Sugarcane', 'Sugar Cane'),
}


def _commodity_names(commodity):
    key = ''.join(character for character in str(commodity).lower() if character.isalpha())
    return COMMODITY_ALIASES.get(key, (str(commodity).strip(),))


def forecast_demand(commodity: str, state: str = None) -> dict:
    """Estimate market activity from recent Agmarknet observations.

    Agmarknet publishes prices, not buyer orders. This is therefore a market
    activity proxy and must not be represented as measured buyer demand.
    """
    url = os.getenv('SUPABASE_URL', '').rstrip('/')
    key = os.getenv('SUPABASE_ANON_KEY', '')
    if not url or not key:
        raise RuntimeError('Supabase market data is not configured for demand estimates.')

    names = _commodity_names(commodity)
    quoted_names = ','.join(f'"{name.replace(chr(34), chr(92) + chr(34))}"' for name in names)
    params = {
        'select': 'commodity,state,district,market,arrival_date,modal_price',
        'commodity': f'in.({quoted_names})',
        'order': 'arrival_date.desc',
        'source': 'not.in.(seed_data,demo_data)',
    }
    if state and state != 'All States':
        params['state'] = f'eq.{state}'

    rows = []
    for offset in range(0, MAX_ROWS, PAGE_SIZE):
        page_params = {**params, 'limit': str(PAGE_SIZE), 'offset': str(offset)}
        response = requests.get(
            f'{url}/rest/v1/market_prices',
            params=page_params,
            headers={'apikey': key, 'Authorization': f'Bearer {key}'},
            timeout=12,
        )
        response.raise_for_status()
        page = response.json()
        if not isinstance(page, list):
            raise RuntimeError('Supabase returned an unexpected market-price response.')
        rows.extend(page)
        if len(page) < PAGE_SIZE:
            break
    if not rows:
        raise RuntimeError(f'No Agmarknet records are available for {commodity}.')

    parsed_rows = []
    for row in rows:
        try:
            observed = datetime.strptime(row['arrival_date'][:10], '%Y-%m-%d').date()
            price = float(row['modal_price'])
        except (KeyError, TypeError, ValueError):
            continue
        market = str(row.get('market') or '').strip()
        region = str(row.get('state') or '').strip()
        district = str(row.get('district') or '').strip()
        if market and region and price > 0:
            market_key = f'{region.lower()}|{district.lower()}|{market.lower()}'
            if district:
                region_name = f'{district}, {region}' if not state or state == 'All States' else district
            else:
                region_name = region
            parsed_rows.append((observed, market_key, region_name, price))
    if not parsed_rows:
        raise RuntimeError(f'No valid Agmarknet records are available for {commodity}.')

    latest_day = max(row[0] for row in parsed_rows)
    age_days = (datetime.now(INDIA).date() - latest_day).days
    if age_days < 0 or age_days > 3:
        raise RuntimeError(f'Latest Agmarknet market activity for {commodity} is older than three days.')
    markets_by_day = defaultdict(set)
    prices_by_day = defaultdict(list)
    markets_by_region = defaultdict(set)
    for observed, market, region, price in parsed_rows:
        markets_by_day[observed].add(market)
        prices_by_day[observed].append(price)
        if observed == latest_day:
            markets_by_region[region].add(market)

    if not markets_by_day:
        raise RuntimeError(f'No valid recent Agmarknet records are available for {commodity}.')
    days = sorted(prices_by_day)
    if len(days) < 3:
        raise RuntimeError(
            f'Only {len(days)} distinct market date(s) are available for {commodity}; '
            'at least 3 are required before estimating a market-activity trend.'
        )
    latest_market_count = len(markets_by_day[latest_day])
    maximum_market_count = max(len(markets) for markets in markets_by_day.values())
    activity_score = min(1.0, latest_market_count / max(1, maximum_market_count))
    previous_counts = [len(markets_by_day[day]) for day in days if day < latest_day][-7:]
    previous_average = sum(previous_counts) / len(previous_counts) if previous_counts else latest_market_count
    activity_change = (
        (latest_market_count - previous_average) / previous_average
        if previous_average > 0
        else 0.0
    )
    trend = 'RISING' if activity_change > 0.05 else 'FALLING' if activity_change < -0.05 else 'STABLE'
    # This score is only recent reporting-market coverage relative to the
    # largest day in the fetched history; it is not buyer demand.
    index = round(activity_score, 3)
    level = 'HIGH' if index >= 0.7 else 'MEDIUM' if index >= 0.4 else 'LOW'

    regional_total = sum(len(markets) for markets in markets_by_region.values()) or 1
    regions = [
        {'region': region, 'demand': round(len(markets) / regional_total, 3)}
        for region, markets in sorted(markets_by_region.items(), key=lambda item: len(item[1]), reverse=True)[:5]
    ]
    weekly_demand = [
        round(max(0.0, min(1.0, index * (1 + (activity_change * day / 7)))), 3)
        for day in range(1, 8)
    ]

    return {
        'commodity': commodity,
        'state': state or 'All States',
        'demandLevel': level,
        'demandIndex': index,
        'trend': trend,
        'peakExpectedDays': None,
        'weeklyDemand': weekly_demand,
        'regions': regions,
        'dataSource': 'Agmarknet market activity proxy',
        'historyDays': len(days),
        'estimateOnly': True,
        'method': 'heuristic_reporting_market_activity_proxy',
        'lastObservedDate': latest_day.isoformat(),
        'generatedAt': datetime.now().isoformat(),
    }

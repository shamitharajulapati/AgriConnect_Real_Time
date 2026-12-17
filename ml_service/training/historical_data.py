"""Load real, non-demo Agmarknet observations from the project's Supabase table."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import os

import pandas as pd
import requests


PAGE_SIZE = 1000
MAX_ROWS = 200000
COMMODITY_ALIASES = {
    'tomato': ('Tomato', 'Tomatoes'),
    'onion': ('Onion', 'Onions'),
    'potato': ('Potato', 'Potatoes'),
    'wheat': ('Wheat',),
    'rice': ('Rice',),
    'cotton': ('Cotton',),
    'chillies': ('Chillies', 'Chilli', 'Chili', 'Chilis'),
    'chilli': ('Chillies', 'Chilli', 'Chili', 'Chilis'),
    'soybean': ('Soybean', 'Soyabean', 'Soya Bean', 'Soyabeans'),
    'soyabean': ('Soybean', 'Soyabean', 'Soya Bean', 'Soyabeans'),
    'maize': ('Maize',),
    'sugarcane': ('Sugarcane', 'Sugar Cane'),
}
CANONICAL_COMMODITY_NAMES = {
    alias.lower(): canonical
    for canonical, aliases in {
        'Tomato': COMMODITY_ALIASES['tomato'],
        'Onion': COMMODITY_ALIASES['onion'],
        'Potato': COMMODITY_ALIASES['potato'],
        'Chillies': COMMODITY_ALIASES['chillies'],
        'Soybean': COMMODITY_ALIASES['soybean'],
        'Wheat': COMMODITY_ALIASES['wheat'],
        'Rice': COMMODITY_ALIASES['rice'],
        'Cotton': COMMODITY_ALIASES['cotton'],
        'Maize': COMMODITY_ALIASES['maize'],
        'Sugarcane': COMMODITY_ALIASES['sugarcane'],
    }.items()
    for alias in aliases
}


def _commodity_names(commodity):
    key = ''.join(character for character in str(commodity).lower() if character.isalpha())
    return COMMODITY_ALIASES.get(key, (commodity,))


def fetch_market_records(commodity=None, state=None):
    url = os.getenv('SUPABASE_URL', '').rstrip('/')
    key = (
        os.getenv('SUPABASE_SERVICE_ROLE_KEY')
        or os.getenv('SUPABASE_SERVICE_KEY')
        or os.getenv('SUPABASE_ANON_KEY', '')
    )
    if not url or not key:
        raise RuntimeError(
            'Set SUPABASE_URL and a Supabase service-role or anon key to train on real prices.'
        )

    cutoff = (datetime.now(ZoneInfo('Asia/Kolkata')).date() - timedelta(days=730)).isoformat()
    records_by_id = {}
    names = _commodity_names(commodity) if commodity else (None,)
    for source_name in names:
        offset = 0
        while offset < MAX_ROWS:
            filters = {
                'select': 'id,commodity,state,arrival_date,modal_price,source',
                'arrival_date': f'gte.{cutoff}',
                'source': 'eq.agmarknet',
                'order': 'arrival_date.asc,id.asc',
                'limit': str(PAGE_SIZE),
                'offset': str(offset),
            }
            if source_name:
                filters['commodity'] = f'eq.{source_name}'
            if state:
                filters['state'] = f'eq.{state}'
            response = requests.get(
                f'{url}/rest/v1/market_prices',
                params=filters,
                headers={'apikey': key, 'Authorization': f'Bearer {key}'},
                timeout=30,
            )
            response.raise_for_status()
            page = response.json()
            if not isinstance(page, list):
                raise RuntimeError('Supabase returned an unexpected market-price response.')
            for index, row in enumerate(page):
                row_id = row.get('id', f'{source_name}:{offset + index}')
                records_by_id[row_id] = row
            if len(page) < PAGE_SIZE:
                break
            offset += len(page)
    return list(records_by_id.values())


def group_real_observations(records, *, include_national=False):
    """Average real modal prices by commodity/date and optionally state/date."""
    frame = pd.DataFrame(records)
    required = {'commodity', 'state', 'arrival_date', 'modal_price'}
    if frame.empty or not required.issubset(frame.columns):
        return {}

    frame['arrival_date'] = pd.to_datetime(frame['arrival_date'], errors='coerce').dt.normalize()
    frame['modal_price'] = pd.to_numeric(frame['modal_price'], errors='coerce')
    frame = frame.dropna(subset=['commodity', 'state', 'arrival_date', 'modal_price'])
    frame = frame[frame['modal_price'] > 0]
    frame['commodity'] = frame['commodity'].map(
        lambda name: CANONICAL_COMMODITY_NAMES.get(str(name).lower(), name)
    )
    grouped = frame.groupby(['commodity', 'state', 'arrival_date'])['modal_price'].mean()

    observations = {}
    for (commodity, state, day), price in grouped.items():
        observations.setdefault((str(commodity), str(state)), []).append((day, float(price)))
    if include_national:
        national = frame.groupby(['commodity', 'arrival_date'])['modal_price'].mean()
        for (commodity, day), price in national.items():
            observations.setdefault((str(commodity), 'India'), []).append(
                (day, float(price))
            )
    return observations

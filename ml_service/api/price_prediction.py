"""Live price forecasts using real Agmarknet observations in Supabase."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import os

import numpy as np
import requests

from api.arima_forecaster import fit_and_evaluate


INDIA = ZoneInfo('Asia/Kolkata')
PAGE_SIZE = 1000
MAX_ROWS = 50000
MIN_FORECAST_DATES = 30

# Agmarknet commodity labels are not always identical to the names used in
# the app. Keep aliases narrow so unrelated products (for example paddy and
# milled rice, or green and dry chillies) are never blended into one series.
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
}


def _fetch_rows(url, key, commodity, state):
    rows = []
    offset = 0
    cutoff = (datetime.now(INDIA).date() - timedelta(days=730)).isoformat()
    while offset < MAX_ROWS:
        filters = {
            'select': 'id,arrival_date,modal_price',
            'commodity': f'eq.{commodity}',
            'arrival_date': f'gte.{cutoff}',
            # Fetch the newest records first so the row cap can never hide the
            # current market observation for a high-volume commodity.
            'order': 'arrival_date.desc,id.asc',
            'limit': str(PAGE_SIZE),
            'offset': str(offset),
            'source': 'eq.agmarknet',
        }
        if state and state != 'All States':
            filters['state'] = f'eq.{state}'
        response = requests.get(
            f'{url}/rest/v1/market_prices',
            params=filters,
            headers={'apikey': key, 'Authorization': f'Bearer {key}'},
            timeout=20,
        )
        response.raise_for_status()
        page = response.json()
        if not isinstance(page, list):
            raise RuntimeError('Supabase returned an unexpected market-price response.')
        rows.extend(page)
        if len(page) < PAGE_SIZE:
            break
        offset += len(page)
    return rows


def _commodity_names(commodity):
    key = ''.join(character for character in str(commodity).lower() if character.isalpha())
    return COMMODITY_ALIASES.get(key, (commodity,))


def _load_series(url, key, commodity, state):
    rows = []
    for source_name in _commodity_names(commodity):
        rows.extend(_fetch_rows(url, key, source_name, state))

    # Multiple labels can describe spelling variants of the same app crop.
    # Deduplicate by row ID before averaging market modal prices by date.
    unique_rows = {row.get('id', f"{row.get('arrival_date')}:{index}"): row
                   for index, row in enumerate(rows)}
    by_date = {}
    for row in unique_rows.values():
        try:
            observed_date = datetime.strptime(row['arrival_date'][:10], '%Y-%m-%d').date()
            observed_price = float(row['modal_price'])
        except (KeyError, TypeError, ValueError):
            continue
        if observed_price > 0:
            by_date.setdefault(observed_date, []).append(observed_price)
    return sorted((day, float(np.mean(prices))) for day, prices in by_date.items())


def predict(params: dict) -> dict:
    commodity = params.get('commodity', 'Tomato')
    state = params.get('state', 'Karnataka')
    horizon = int(params.get('days', 7))
    if not 1 <= horizon <= 90:
        raise RuntimeError('Forecast days must be between 1 and 90.')

    url = os.getenv('SUPABASE_URL', '').rstrip('/')
    key = os.getenv('SUPABASE_SERVICE_ROLE_KEY') or os.getenv('SUPABASE_ANON_KEY', '')
    if not url or not key:
        raise RuntimeError('Supabase market data is not configured for live forecasts.')

    # Reserve a final chronological holdout after the training/selection folds.
    required_dates = max(MIN_FORECAST_DATES, 20 + 2 * horizon)
    series = _load_series(url, key, commodity, state)
    forecast_market = state
    today = datetime.now(INDIA).date()

    def series_is_forecastable(candidate):
        age_days = (today - candidate[-1][0]).days if candidate else None
        return (
            len(candidate) >= required_dates
            and candidate
            and 0 <= age_days <= 3
        )

    if not series_is_forecastable(series) and state != 'All States':
        national_series = _load_series(url, key, commodity, 'All States')
        # Do not replace a fresh state series with a larger but stale national
        # series. Prefer national data only when it can actually be forecast.
        if series_is_forecastable(national_series):
            series = national_series
            forecast_market = 'India'
    if not series:
        raise RuntimeError(f'No valid real Agmarknet price history is available for {commodity}.')
    latest_date = series[-1][0]
    age_days = (today - latest_date).days
    if age_days < 0 or age_days > 3:
        raise RuntimeError(
            f'The latest Agmarknet observation for {commodity} is {latest_date}; '
            'refresh the market-price sync before forecasting.'
        )

    # Keep the research-grade, walk-forward-selected model when the history is
    # sufficient. For sparse crops, still return a live, real-data persistence
    # baseline so the app can work, while explicitly marking it as unvalidated.
    # This is a carry-forward benchmark, not a trained trend forecast.
    trained = len(series) >= required_dates
    if trained:
        fitted = fit_and_evaluate(
            series,
            forecast_days=horizon,
            # Advance past forecast dates that have elapsed since the latest
            # source observation, so the returned values start tomorrow.
            forecast_offset_days=age_days,
        )
        forecast_values = fitted['forecast']
        lower_values = fitted['lower']
        upper_values = fitted['upper']
        model_name = fitted['selectedModel']
        validation = {
            'method': 'final chronological holdout after expanding-window model selection',
            'days': fitted['validationDays'],
            'foldSizeDays': fitted['validationFoldSizeDays'],
            'observations': fitted['validationObservations'],
            'folds': fitted['validationFolds'],
            'modelOrders': [
                f"ARIMA({p},{d},{q})" for p, d, q in fitted['validationOrders']
            ],
            'model': fitted['metrics'],
            'arimaCandidate': fitted['arimaMetrics'],
            'persistenceBaseline': fitted['baselineMetrics'],
            'candidateMetrics': fitted['candidateMetrics'],
            'selectionMetrics': fitted['selectionMetrics'],
            'beatsBaselineByRmse': fitted['beatsBaseline'],
        }
        interval_level = 80
    else:
        last_price = float(series[-1][1])
        forecast_values = np.full(horizon, last_price, dtype=float)
        # No prediction interval is claimed when there is too little history
        # to estimate one. Equal bounds are transport placeholders only; the
        # response and app identify this as an unvalidated baseline.
        lower_values = forecast_values.copy()
        upper_values = forecast_values.copy()
        model_name = 'Persistence baseline (insufficient history; unvalidated)'
        validation = None
        interval_level = None

    points = []
    for index, (price, lower, upper) in enumerate(
        zip(forecast_values, lower_values, upper_values), start=1
    ):
        points.append({
            'date': (today + timedelta(days=index)).isoformat(),
            'price': round(float(price), 2),
            'lowerBound': round(float(lower), 2) if trained else None,
            'upperBound': round(float(upper), 2) if trained else None,
        })

    return {
        'commodity': commodity,
        'state': forecast_market,
        'points': points,
        'currentPrice': round(series[-1][1], 2),
        # An 80% model prediction interval is shown on the chart; it is not a
        # probability that the point forecast is correct.
        'confidence': None,
        'intervalLevel': interval_level,
        'intervalAvailable': trained,
        'unit': 'INR/quintal',
        'dataSource': 'Agmarknet',
        'lastObservedDate': latest_date.isoformat(),
        'historyDays': len(series),
        'historyFromDate': series[0][0].isoformat(),
        'preprocessing': 'mean modal price by date; carry forward at most three missing calendar days',
        'estimateOnly': not trained,
        'modelName': model_name,
        'trainingDates': len(series),
        'validation': validation,
        'generatedAt': datetime.now(INDIA).isoformat(),
    }

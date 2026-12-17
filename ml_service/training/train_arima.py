"""Compare and backtest forecasts on real Supabase Agmarknet history.

Run from ml_service with: python training/train_arima.py --commodity Tomato --state "Andhra Pradesh"
The report uses expanding-window walk-forward validation and a persistence baseline.
Synthetic/demo rows are excluded by historical_data.py.
"""
from datetime import datetime
from pathlib import Path
import json
import re
import sys
import argparse
from zoneinfo import ZoneInfo

import joblib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from api.arima_forecaster import MIN_OBSERVATION_DATES, fit_and_evaluate
from training.historical_data import fetch_market_records, group_real_observations


MODELS_DIR = ROOT / 'models'
APP_COMMODITIES = {
    'Tomato', 'Onion', 'Potato', 'Wheat', 'Rice', 'Cotton',
    'Chillies', 'Soybean', 'Maize', 'Sugarcane',
}


def safe_name(value):
    return re.sub(r'[^A-Za-z0-9_-]+', '_', value).strip('_')


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(
        description='Train ARIMA models using real Agmarknet prices in Supabase.'
    )
    parser.add_argument('--commodity', help='Train only this commodity, for example Tomato')
    parser.add_argument('--state', help='Train only this state, for example Andhra Pradesh')
    parser.add_argument('--horizon', type=int, choices=[7, 14, 30], default=7,
                        help='Forecast and matching validation horizon (default: 7 days)')
    args = parser.parse_args()
    if bool(args.commodity) != bool(args.state):
        parser.error('Pass both --commodity and --state together, or neither.')

    minimum_dates = max(MIN_OBSERVATION_DATES, 20 + 2 * args.horizon)
    if args.commodity:
        records = fetch_market_records(args.commodity, args.state)
    else:
        records = []
        for commodity in sorted(APP_COMMODITIES):
            records.extend(fetch_market_records(commodity, args.state))
    series_by_pair = group_real_observations(
        records,
        include_national=not args.state,
    )
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    report = {
        'trainedAt': datetime.now(ZoneInfo('Asia/Kolkata')).isoformat(),
        'algorithm': 'expanding-window selection among ARIMA and price-series baselines',
        'dataSource': 'Supabase market_prices; real Agmarknet rows only',
        'syntheticDataUsed': False,
        'minimumObservationDates': MIN_OBSERVATION_DATES,
        'minimumDatesForRequestedHorizon': minimum_dates,
        'evaluation': 'expanding-window walk-forward validation; select lowest RMSE among ARIMA, persistence, 7-day mean, linear drift, and weekly seasonal naive',
        'preprocessing': 'mean modal price by commodity/state/date; carry forward at most three missing calendar days',
        'rowsFetched': len(records),
        'requestedCommodity': args.commodity,
        'requestedState': args.state,
        'forecastAndValidationHorizonDays': args.horizon,
        'series': [],
    }

    for (commodity, state), observations in sorted(series_by_pair.items()):
        if len(observations) < minimum_dates:
            print(f'[SKIP] {commodity} / {state}: {len(observations)} observed dates; need {minimum_dates}')
            continue
        try:
            result = fit_and_evaluate(observations, forecast_days=args.horizon)
            p, d, q = result['order']
            validation_orders = [f'ARIMA({p},{d},{q})' for p, d, q in result['validationOrders']]
            filename = None
            if result['model'] is not None:
                filename = f'{safe_name(commodity)}_{safe_name(state)}_arima_candidate.pkl'
                joblib.dump(result['model'], MODELS_DIR / filename)
            item = {
                'commodity': commodity,
                'state': state,
                'observationDates': len(observations),
                'historyFrom': observations[0][0].date().isoformat(),
                'historyThrough': observations[-1][0].date().isoformat(),
                'model': result['selectedModel'],
                'arimaCandidate': f'ARIMA({p},{d},{q})',
                'validationModels': validation_orders,
                'holdoutObservationDates': result['validationObservations'],
                'holdoutCalendarDays': result['validationDays'],
                'holdoutHorizonDays': result['validationFoldSizeDays'],
                'validationFolds': result['validationFolds'],
                'modelMetrics': result['metrics'],
                'arimaCandidateMetrics': result['arimaMetrics'],
                'persistenceBaselineMetrics': result['baselineMetrics'],
                'candidateMetrics': result['candidateMetrics'],
                'beatsBaselineByRmse': result['beatsBaseline'],
                'artifact': filename,
            }
            report['series'].append(item)
            print(
                f"[OK] {commodity} / {state}: {item['model']}; "
                f"holdout RMSE {item['modelMetrics']['rmse']:.2f}, "
                f"persistence RMSE {item['persistenceBaselineMetrics']['rmse']:.2f}, "
                f"beats baseline={item['beatsBaselineByRmse']}"
            )
        except Exception as error:
            print(f'[SKIP] {commodity} / {state}: {error}')

    if not report['series']:
        raise RuntimeError(
            f'No commodity/state pair has {minimum_dates} distinct real market dates yet. '
            'Continue the daily sync, then run training again.'
        )

    report_path = MODELS_DIR / 'arima_training_report.json'
    report_path.write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(f"\nSaved {len(report['series'])} real-data model(s) and report: {report_path}")


if __name__ == '__main__':
    main()

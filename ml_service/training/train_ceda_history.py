"""Offline 7-day walk-forward training using the CEDA historical CSV.

This creates research candidate artifacts separately from production models.
It does not upload data or change the live forecast service.
"""
from datetime import datetime
import json
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo

import joblib
import pandas as pd


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from api.arima_forecaster import MIN_OBSERVATION_DATES, fit_and_evaluate
INPUT = HERE / 'data' / 'ceda_state_daily_prices.csv'
OUTPUT_DIR = ROOT / 'models' / 'ceda_history'
INDIA = ZoneInfo('Asia/Kolkata')
HORIZON = 7
MIN_DATES = max(MIN_OBSERVATION_DATES, 20 + 2 * HORIZON)


def safe_name(value):
    return re.sub(r'[^A-Za-z0-9_-]+', '_', str(value)).strip('_')


def main():
    frame = pd.read_csv(INPUT)
    frame['date'] = pd.to_datetime(frame['date'], errors='coerce')
    frame['modal_price'] = pd.to_numeric(frame['modal_price'], errors='coerce')
    frame = frame.dropna(subset=['date', 'app_crop', 'state', 'modal_price'])
    frame = frame[frame['modal_price'] > 0]
    output = {
        'trainedAt': datetime.now(INDIA).isoformat(),
        'algorithm': 'same walk-forward ARIMA/baseline selector as the app',
        'source': 'CEDA Agmarknet public API; district-aggregated modal prices averaged to crop/state/day',
        'sourceCsv': str(INPUT),
        'productionArtifacts': False,
        'horizonDays': HORIZON,
        'minimumObservedDates': MIN_DATES,
        'evaluation': 'expanding-window walk-forward, up to 3 folds; MAE/RMSE/MAPE against persistence and other candidates',
        'series': [],
        'skipped': [],
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    pairs = list(frame.groupby(['app_crop', 'state'], sort=True))
    for index, ((crop, state), rows) in enumerate(pairs, start=1):
        rows = rows.sort_values('date').drop_duplicates('date', keep='last')
        observations = list(zip(rows['date'], rows['modal_price'].astype(float)))
        if len(observations) < MIN_DATES:
            output['skipped'].append({'crop': crop, 'state': state,
                                      'observedDates': len(observations),
                                      'reason': 'fewer than 27 dates'})
            continue
        try:
            result = fit_and_evaluate(observations, forecast_days=HORIZON)
            filename = f'{safe_name(crop)}_{safe_name(state)}_ceda_candidate.pkl'
            if result['model'] is not None:
                joblib.dump(result['model'], OUTPUT_DIR / filename)
            item = {
                'crop': crop,
                'state': state,
                'observedDates': len(observations),
                'historyFrom': observations[0][0].date().isoformat(),
                'historyThrough': observations[-1][0].date().isoformat(),
                'selectedModel': result['selectedModel'],
                'modelMetrics': result['metrics'],
                'persistenceBaselineMetrics': result['baselineMetrics'],
                'candidateMetrics': result['candidateMetrics'],
                'beatsPersistenceByRmse': result['beatsBaseline'],
                'validationFolds': result['validationFolds'],
                'validationObservations': result['validationObservations'],
                'artifact': filename if result['model'] is not None else None,
            }
            output['series'].append(item)
            print(f"[{index}/{len(pairs)}] {crop} / {state}: {item['selectedModel']}; "
                  f"MAPE {item['modelMetrics']['mapePct']:.2f}%", flush=True)
        except Exception as error:
            output['skipped'].append({'crop': crop, 'state': state,
                                      'observedDates': len(observations),
                                      'reason': str(error)})

    report_path = OUTPUT_DIR / 'ceda_training_report.json'
    report_path.write_text(json.dumps(output, indent=2), encoding='utf-8')
    print(f"Trained {len(output['series'])} pair(s); skipped {len(output['skipped'])}.")
    print(f'Report: {report_path}')


if __name__ == '__main__':
    main()

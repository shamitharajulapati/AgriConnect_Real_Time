"""Walk-forward selection of ARIMA and practical market-price baselines."""
import warnings

import numpy as np
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA


MIN_OBSERVATION_DATES = 30
MAX_ORDER = 2


def select_order(values):
    """Select a compact non-seasonal ARIMA order by AIC on training data only."""
    best_order = None
    best_aic = float('inf')
    for p in range(MAX_ORDER + 1):
        for d in range(2):
            for q in range(MAX_ORDER + 1):
                if p == 0 and d == 0 and q == 0:
                    continue
                try:
                    with warnings.catch_warnings():
                        warnings.simplefilter('ignore')
                        fitted = ARIMA(
                            values,
                            order=(p, d, q),
                            enforce_stationarity=False,
                            enforce_invertibility=False,
                        ).fit()
                    if np.isfinite(fitted.aic) and fitted.aic < best_aic:
                        best_order, best_aic = (p, d, q), float(fitted.aic)
                except Exception:
                    continue
    if best_order is None:
        raise RuntimeError('Could not fit an ARIMA model to this price history.')
    return best_order


def _baseline_paths(train_values, steps):
    """Forecast each day with baselines that can be validated on the same folds."""
    train_values = np.asarray(train_values, dtype=float)
    steps = int(steps)
    last = float(train_values[-1])
    paths = {
        'persistence': np.full(steps, last, dtype=float),
        '7-day moving average': np.full(
            steps, float(np.mean(train_values[-min(7, len(train_values)):]))
        ),
    }

    trend_window = train_values[-min(14, len(train_values)):]
    if len(trend_window) >= 2:
        x = np.arange(len(trend_window), dtype=float)
        slope = float(np.polyfit(x, trend_window, 1)[0])
    else:
        slope = 0.0
    paths['linear drift'] = np.maximum(
        last + slope * np.arange(1, steps + 1, dtype=float), 0
    )

    week = train_values[-min(7, len(train_values)):]
    paths['weekly seasonal naive'] = np.asarray(
        [week[(step - 1) % len(week)] for step in range(1, steps + 1)],
        dtype=float,
    )
    return paths


def _metrics(actual, predicted):
    errors = np.asarray(actual, dtype=float) - np.asarray(predicted, dtype=float)
    return {
        'mae': float(np.mean(np.abs(errors))),
        'rmse': float(np.sqrt(np.mean(errors ** 2))),
        'mapePct': float(np.mean(np.abs(errors / actual)) * 100),
    }


def fit_and_evaluate(observations, forecast_days=7, forecast_offset_days=0):
    """Select on earlier expanding windows and report metrics on a later holdout.

    Only actual Agmarknet observation dates count in the reported metrics.
    Calendar days with no report are carried forward for at most three days to
    make fixed-horizon forecasts possible; longer gaps are rejected.
    """
    observations = sorted(
        (pd.Timestamp(day), float(price))
        for day, price in observations
        if np.isfinite(price) and float(price) > 0
    )
    if len(observations) < MIN_OBSERVATION_DATES:
        raise RuntimeError(
            f'Trained forecasts need at least {MIN_OBSERVATION_DATES} distinct real market dates; '
            f'only {len(observations)} are available so far.'
        )

    observed_dates = [day for day, _ in observations]
    calendar = pd.date_range(observed_dates[0], observed_dates[-1], freq='D')
    daily = pd.Series(index=calendar, dtype=float)
    for day, price in observations:
        daily.loc[day] = price
    daily = daily.ffill(limit=3)
    if daily.isna().any():
        raise RuntimeError(
            'There is a gap longer than three days in the market-price history; '
            'the model needs a fresh continuous history.'
        )

    fold_size = int(forecast_days)
    # Keep at least 20 training observations, one full model-selection window,
    # and one separate final holdout window.
    required_dates = 20 + 2 * fold_size
    if len(observations) < required_dates:
        raise RuntimeError(
            f'A {fold_size}-day trained forecast needs at least {required_dates} distinct real market dates '
            f'to retain 20 training dates, a selection window, and a separate holdout; only {len(observations)} are available.'
        )
    # The final holdout is the last `forecast_days` calendar days, not the last
    # N reported mandi dates (which could span a longer interval with gaps).
    holdout_start = daily.index[-1] - pd.Timedelta(days=fold_size - 1)
    holdout = [(day, price) for day, price in observations if day >= holdout_start]
    selection_observations = [
        (day, price) for day, price in observations if day < holdout_start
    ]
    if not holdout:
        raise RuntimeError('The final calendar holdout contains no market observations.')
    selection_daily = daily.loc[daily.index < holdout_start]
    fold_count = min(3, max(1, (len(selection_daily) - 20) // fold_size))
    first_validation_index = len(selection_daily) - fold_count * fold_size

    actual_values = []
    candidate_values = {
        'persistence': [],
        '7-day moving average': [],
        'linear drift': [],
        'weekly seasonal naive': [],
        'ARIMA': [],
    }
    validation_orders = []
    scored_observations = 0

    for fold_index in range(fold_count):
        start = first_validation_index + fold_index * fold_size
        fold_start = selection_daily.index[start]
        fold_end = selection_daily.index[min(start + fold_size - 1, len(selection_daily) - 1)]
        fold_test = [
            (day, price) for day, price in selection_observations
            if fold_start <= day <= fold_end
        ]
        if not fold_test:
            continue
        fold_daily = daily.loc[daily.index < fold_start]
        if len(fold_daily) < 20:
            raise RuntimeError('At least 20 training dates must precede each selection fold.')
        train_values = fold_daily.to_numpy(dtype=float)
        steps = (fold_end - fold_daily.index[-1]).days
        baseline_forecasts = _baseline_paths(train_values, steps)

        order = select_order(train_values)
        validation_orders.append(order)
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            fitted_fold = ARIMA(
                train_values,
                order=order,
                enforce_stationarity=False,
                enforce_invertibility=False,
            ).fit()
        arima_path = np.asarray(
            fitted_fold.get_forecast(steps=steps).predicted_mean, dtype=float
        )
        if not np.isfinite(arima_path).all():
            raise RuntimeError('ARIMA produced invalid values during model selection.')

        for day, price in fold_test:
            lead = (day - fold_daily.index[-1]).days - 1
            actual_values.append(price)
            for name, path in baseline_forecasts.items():
                candidate_values[name].append(float(path[lead]))
            candidate_values['ARIMA'].append(float(arima_path[lead]))
        scored_observations += len(fold_test)

    if not scored_observations:
        raise RuntimeError('No real market observations fell inside the model-selection windows.')

    selection_actual = np.asarray(actual_values, dtype=float)
    selection_metrics = {
        name: _metrics(selection_actual, np.asarray(values, dtype=float))
        for name, values in candidate_values.items()
    }
    selected_key = min(
        selection_metrics,
        key=lambda name: (selection_metrics[name]['rmse'], selection_metrics[name]['mae']),
    )

    # Evaluate the selected model once on the most recent chronological window,
    # which was excluded from model selection.
    holdout_daily = daily.loc[daily.index < holdout[0][0]]
    if len(holdout_daily) < 20:
        raise RuntimeError('At least 20 training dates must precede the final holdout.')
    holdout_train = holdout_daily.to_numpy(dtype=float)
    holdout_steps = (holdout[-1][0] - holdout_daily.index[-1]).days
    holdout_baselines = _baseline_paths(holdout_train, holdout_steps)
    holdout_order = select_order(holdout_train)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        holdout_model = ARIMA(
            holdout_train,
            order=holdout_order,
            enforce_stationarity=False,
            enforce_invertibility=False,
        ).fit()
    holdout_arima = np.asarray(
        holdout_model.get_forecast(steps=holdout_steps).predicted_mean,
        dtype=float,
    )
    if not np.isfinite(holdout_arima).all():
        raise RuntimeError('ARIMA produced invalid values in the final holdout.')

    holdout_actual = np.asarray([price for _, price in holdout], dtype=float)
    holdout_predictions = {name: [] for name in candidate_values}
    for day, _ in holdout:
        lead = (day - holdout_daily.index[-1]).days - 1
        for name, path in holdout_baselines.items():
            holdout_predictions[name].append(float(path[lead]))
        holdout_predictions['ARIMA'].append(float(holdout_arima[lead]))
    candidate_metrics = {
        name: _metrics(holdout_actual, np.asarray(values, dtype=float))
        for name, values in holdout_predictions.items()
    }
    selected_metrics = candidate_metrics[selected_key]
    holdout_residuals = holdout_actual - np.asarray(
        holdout_predictions[selected_key], dtype=float
    )

    # Skip forecast steps that fall between the last observation and today.
    # The evaluation horizon above remains unchanged; only the deployed
    # forecast path is shifted so its first point is actually in the future.
    forecast_offset_days = max(0, int(forecast_offset_days))
    output_steps = forecast_offset_days + int(forecast_days)

    # Select and fit a final ARIMA only when it won chronological validation.
    daily_values = daily.to_numpy(dtype=float)
    final_model = None
    if selected_key == 'ARIMA':
        final_order = select_order(daily_values)
        selected_model_name = f'ARIMA({final_order[0]},{final_order[1]},{final_order[2]})'
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            final_model = ARIMA(
                daily_values,
                order=final_order,
                enforce_stationarity=False,
                enforce_invertibility=False,
            ).fit()
        forecast_result = final_model.get_forecast(steps=output_steps)
        selected_forecast = np.maximum(
            np.asarray(forecast_result.predicted_mean, dtype=float)[forecast_offset_days:], 0
        )
        interval = np.asarray(forecast_result.conf_int(alpha=0.20), dtype=float)[forecast_offset_days:]
        selected_lower = np.maximum(interval[:, 0], 0)
        selected_upper = np.maximum(interval[:, 1], 0)
    else:
        final_order = validation_orders[-1]
        selected_model_name = {
            'persistence': 'Persistence baseline',
            '7-day moving average': '7-day moving average',
            'linear drift': 'Linear drift baseline',
            'weekly seasonal naive': 'Weekly seasonal naive',
        }[selected_key]
        selected_forecast = _baseline_paths(daily_values, output_steps)[selected_key][forecast_offset_days:]
        error_lower, error_upper = np.quantile(holdout_residuals, [0.10, 0.90])
        selected_lower = np.maximum(selected_forecast + error_lower, 0)
        selected_upper = np.maximum(selected_forecast + error_upper, 0)

    baseline_metrics = candidate_metrics['persistence']
    beats_baseline = selected_metrics['rmse'] < baseline_metrics['rmse']
    return {
        'order': final_order,
        'model': final_model,
        'selectedModel': selected_model_name,
        'forecast': selected_forecast,
        'lower': selected_lower,
        'upper': selected_upper,
        'metrics': selected_metrics,
        'arimaMetrics': candidate_metrics['ARIMA'],
        'baselineMetrics': baseline_metrics,
        'candidateMetrics': candidate_metrics,
        'selectionMetrics': selection_metrics,
        'validationOrders': validation_orders,
        'validationDays': holdout_steps,
        'validationFoldSizeDays': fold_size,
        'validationObservations': len(holdout_actual),
        'validationFolds': fold_count,
        'beatsBaseline': beats_baseline,
    }

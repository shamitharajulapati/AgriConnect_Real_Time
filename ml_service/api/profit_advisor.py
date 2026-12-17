from datetime import datetime
from api.price_prediction import predict as predict_price


def advise(params: dict) -> dict:
    commodity = params.get('commodity', 'Tomato')
    state = params.get('state', 'Karnataka')

    forecast = predict_price({'commodity': commodity, 'state': state, 'days': 14})
    current_price = float(forecast['currentPrice'])
    points = forecast['points']
    confidence = forecast.get('confidence')

    price_7d = points[6]['price'] if len(points) > 6 else points[-1]['price']
    price_14d = points[13]['price'] if len(points) > 13 else points[-1]['price']

    change_7d = (price_7d - current_price) / current_price * 100
    change_14d = (price_14d - current_price) / current_price * 100

    factors = [
        f"7-day price outlook {'+' if change_7d >= 0 else ''}{change_7d:.1f}%",
        f"14-day price outlook {'+' if change_14d >= 0 else ''}{change_14d:.1f}%",
    ]

    if change_14d > change_7d + 2 and change_14d > 3:
        decision = 'hold14'
        projected_price = price_14d
        price_change_pct = change_14d
        reason = f'{commodity} market prices are projected to rise through day 14. This estimate excludes farm and selling costs.'
        factors.append('Upward trend strengthens beyond 7 days')
    elif change_7d > 3:
        decision = 'hold7'
        projected_price = price_7d
        price_change_pct = change_7d
        reason = f'{commodity} market prices are projected to rise this week. This estimate excludes farm and selling costs.'
        factors.append('Short-term upward momentum')
    else:
        decision = 'sellNow'
        projected_price = price_7d
        price_change_pct = change_7d
        reason = f'{commodity} market prices are projected to be flat or fall. This estimate excludes farm and selling costs.'
        factors.append('Limited upside, downside risk present')

    if confidence is not None:
        factors.append(f'Forecast confidence {round(confidence * 100)}%')

    return {
        'commodity': commodity,
        'state': state,
        'decision': decision,
        'currentPrice': round(current_price, 2),
        'projectedPrice': round(projected_price, 2),
        'priceChangePct': round(price_change_pct, 2),
        'confidence': round(confidence * 100) if confidence is not None else None,
        'reason': reason,
        'factors': factors,
        'lastObservedDate': forecast.get('lastObservedDate'),
        'historyDays': forecast.get('historyDays'),
        'historyFromDate': forecast.get('historyFromDate'),
        'estimateOnly': forecast.get('estimateOnly', False),
        'generatedAt': datetime.now().isoformat(),
    }

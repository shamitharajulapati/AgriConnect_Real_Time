# AgriConnect algorithm flowcharts

This archive contains 14 detailed flowchart images, one per implemented algorithm or algorithmic path. Each chart is supplied as an SVG source and will also be supplied as a PNG export.

## Index

01. **Agmarknet Market Data Sync** — Data ingestion. Server endpoint: POST /market/prices · Requires configured API and Supabase credentials
02. **Latest Market Price Cards** — Data selection. Flutter client reads Supabase market_prices; newest observations are processed first
03. **Runtime Price Forecast** — Forecasting · active ML service endpoint. Important: the active /predict endpoint uses a capped linear trend and volatility band; it does not load the ARIMA pickle files
04. **Mobile Price Estimate Fallback** — Forecasting · Flutter fallback. Used when the ML request fails and demo fallback is disabled; still based on stored market rows
05. **Profit Advisor Decision Rules** — Decision support. Advice is derived from forecasted price change; it is not a profit guarantee and does not include farm costs
06. **Market Activity Proxy** — Demand screen. Agmarknet records prices and market arrivals, not buyer orders; this calculates an activity proxy, not measured demand
07. **Crop Suitability Ranking** — Recommendation rules. Deterministic weighted matching rules; the score is not produced by a trained machine-learning classifier
08. **Price Alert Evaluation** — Alert rules. Client checks active, untriggered alerts when the alerts list is loaded and market prices can be fetched
09. **Analytics Aggregations** — Reporting calculations. Summaries are computed from the market-price rows currently returned to the analytics screen
10. **Voice Query Keyword Routing** — Voice helper fallback. Local rule-based intent routing; checks keywords rather than using a trained language model
11. **Offline ARIMA Training and Backtest** — Offline training artifacts · not the active forecast endpoint. Training script generates synthetic 200-day histories from seeded market anchors; runtime /predict currently uses the regression method in chart 03
12. **Demo Mock Data and Fallbacks** — Demo-only paths. MockApiService is used only when app configuration selects mock mode or a specific fallback branch calls it
13. **Mobile Profit Estimate Fallback** — Decision support · Flutter fallback. Used if the profit service request fails and ML demo fallback is disabled
14. **Mobile Market Activity Fallback** — Demand screen · Flutter fallback. Simplified when demand service fails: counts market rows, does not use the backend price signal

## Important implementation distinction

The current runtime price forecast in `ml_service/api/price_prediction.py` averages stored prices by date, fits a linear trend, caps the daily rate at ±2%, projects prices exponentially and builds a volatility band. It does **not** load the ARIMA pickle files. The ARIMA trainer in `ml_service/training/train_arima.py` creates synthetic histories from seeded anchor prices in `ml_service/training/historical_data.py`, evaluates candidate ARIMA orders, and saves offline model files.

Crop matching is weighted rule scoring (soil 0.35, temperature 0.25, rainfall 0.25, season 0.15), not a trained crop classifier. Demand is inferred from market-record activity and price movement, not buyer orders. The mock/demo flowchart documents code paths that activate only under their mock/demo configuration or explicit fallback branches.

## LaTeX use

Upload the PNGs to Overleaf, then include an image with:

\begin{verbatim}
\begin{figure}[ht]
  \centering
  \includegraphics[width=0.9\textwidth]{03_runtime_price_forecast.png}
  \caption{Runtime price forecast flow}
\end{figure}
\end{verbatim}

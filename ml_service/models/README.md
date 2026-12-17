# Forecast model artifacts

The ARIMA `.pkl` files already in this folder predate the real-data training
pipeline and were generated from synthetic sample histories. They are legacy
files: the live prediction endpoint does not load them, and they must not be
used as research results.

The live endpoint fits its ARIMA model from real, non-demo rows in Supabase at
prediction time. It requires at least 30 distinct observed price dates, plus
enough extra dates to validate the selected horizon (20 training dates plus
the full validation horizon). It reports expanding-window validation metrics
against a persistence baseline.

To create saved per-series models and a reproducible evaluation report after
enough real history has accumulated, set Supabase environment variables and run:

```powershell
python training/train_arima.py --commodity Tomato --state "Andhra Pradesh" --horizon 7
```

The command writes refreshed model artifacts and `arima_training_report.json`.
The report records the observation range, selected ARIMA orders, validation
metrics, and whether the model beat the persistence baseline. It is based only
on the real data available in Supabase at training time.

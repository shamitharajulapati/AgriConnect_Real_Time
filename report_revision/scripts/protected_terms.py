import os, re

ROOT = r"D:\AgriConnect_Real_Time\report_revision"
md = open(os.path.join(ROOT, "agriconnect_project_report.md"), encoding="utf-8").read()

# Exact protected terms from the brief (multi-word kept whole)
TERMS = [
    "Flutter", "Dart", "Riverpod", "Supabase", "Supabase Auth", "PostgreSQL",
    "Node.js", "Express", "Python", "Flask", "Agmarknet", "data.gov.in", "API",
    "ARIMA", "MAE", "RMSE", "MAPE", "modal price", "mandi", "NPK", "pH", "EPICS",
    "linear trend", "heuristic variability band", "weighted rules", "crop suitability",
    "Profit Advisor", "ROI", "emulator", "smoke test", "synthetic history",
    "out-of-time", "chronological holdout", "baseline", "residual correction",
    "boosting", "IoT",
]
# module / screen / endpoint / column names + technology tokens
TERMS += [
    "Supabase Auth", "Supabase Realtime", "Node/Express", "Flask service",
    "Market Price Monitoring", "Price Estimate", "Crop Recommendation",
    "Demand and Market Activity", "Analytics", "Alerts", "Dashboard",
    "Authentication", "Farmer Profile", "Language and Voice Accessibility",
    "Buyer Listings", "row-level security", "Google sign-in", "OAuth",
    "PostgreSQL records", "market_prices", "buyer_listings", "chat_rooms",
    "price_predictions", "Agmarknet market-price resource", "APMC", "quintal",
    "NumPy", "Git", "GitHub", "JSON", "REST", "HTTPS", "GARCH",
]
TERMS += ["FR-%02d" % i for i in range(1, 9)] + ["NFR-01", "NFR-02"]
TERMS += ["T%02d" % i for i in range(1, 17)]

present = sorted(set(t for t in TERMS if t and t in md))
missing = sorted(set(t for t in TERMS if t and t not in md))
with open(os.path.join(ROOT, "protected_terms.txt"), "w", encoding="utf-8") as fh:
    for t in present:
        fh.write(t + "\n")
print("protected terms:", len(present))
print("declared but not found (not written):", missing)

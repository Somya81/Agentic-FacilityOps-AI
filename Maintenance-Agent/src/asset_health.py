
import pandas as pd
import joblib

from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "FacilityOps_Maintenance_Simulated_Dataset.csv"
)

MODEL_PATH = (
    PROJECT_DIR / "models"
    / "predictive_maintenance_model.pkl"
)

OUTPUT_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "asset_health_report.csv"
)

# Load dataset and trained model
df = pd.read_csv(DATA_PATH)
model = joblib.load(MODEL_PATH)

# Select latest reading of every asset
df["timestamp"] = pd.to_datetime(df["timestamp"])

latest_data = (
    df.sort_values("timestamp")
    .groupby("asset_id")
    .tail(1)
    .copy()
)

features = [
    "temperature",
    "vibration",
    "pressure",
    "load_percentage",
    "runtime_hours",
    "asset_age_years",
    "days_since_maintenance",
    "asset_type",
    "building_id"
]

X = latest_data[features]

# Predict failure probability
failure_probability = model.predict_proba(X)[:, 1]

latest_data["failure_probability"] = failure_probability

# Calculate health score
latest_data["health_score"] = (
    (1 - latest_data["failure_probability"]) * 100
).round(2)

# Classify risk
def classify_risk(probability):
    if probability >= 0.70:
        return "High"
    elif probability >= 0.40:
        return "Medium"
    return "Low"

latest_data["risk_level"] = (
    latest_data["failure_probability"].apply(classify_risk)
)

latest_data["predicted_failure"] = (
    latest_data["failure_probability"] >= 0.5
).map({True: "Yes", False: "No"})

# Select report columns
report = latest_data[
    [
        "building_id",
        "asset_id",
        "asset_type",
        "timestamp",
        "health_score",
        "failure_probability",
        "risk_level",
        "predicted_failure"
    ]
].sort_values("health_score")

# Save report
report.to_csv(OUTPUT_PATH, index=False)

print("\n--- ASSET HEALTH REPORT ---")
print(report.to_string(index=False))

print("\nReport saved at:", OUTPUT_PATH)

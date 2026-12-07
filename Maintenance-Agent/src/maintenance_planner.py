
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]

REPORT_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "asset_health_report.csv"
)

OUTPUT_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "maintenance_plan.csv"
)

# Load asset health report
df = pd.read_csv(REPORT_PATH)

# Assign maintenance priority
def assign_priority(row):
    if row["failure_probability"] >= 0.70:
        return "Critical"
    elif row["failure_probability"] >= 0.40:
        return "High"
    elif row["failure_probability"] >= 0.20:
        return "Medium"
    return "Low"

# Generate maintenance recommendations
def recommend_action(row):
    if row["failure_probability"] >= 0.70:
        return "Urgent inspection and maintenance assessment"
    elif row["failure_probability"] >= 0.40:
        return "Schedule preventive maintenance"
    elif row["failure_probability"] >= 0.20:
        return "Inspect asset and monitor sensor readings"
    return "Continue routine monitoring"

df["maintenance_priority"] = df.apply(assign_priority, axis=1)
df["recommended_action"] = df.apply(recommend_action, axis=1)

# Sort by priority and failure probability
priority_order = {
    "Critical": 1,
    "High": 2,
    "Medium": 3,
    "Low": 4
}

df["priority_order"] = df["maintenance_priority"].map(priority_order)

df = df.sort_values(
    ["priority_order", "failure_probability"],
    ascending=[True, False]
)

# Create maintenance plan
maintenance_plan = df[
    [
        "building_id",
        "asset_id",
        "asset_type",
        "health_score",
        "failure_probability",
        "risk_level",
        "maintenance_priority",
        "recommended_action"
    ]
]

maintenance_plan.to_csv(OUTPUT_PATH, index=False)

print("\n--- MAINTENANCE PLAN ---")
print(maintenance_plan.to_string(index=False))

print("\n--- PRIORITY SUMMARY ---")
print(maintenance_plan["maintenance_priority"].value_counts())

print("\nPlan saved at:", OUTPUT_PATH)

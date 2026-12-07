
import pandas as pd
from pathlib import Path
from datetime import datetime

PROJECT_DIR = Path(__file__).resolve().parents[1]

PLAN_PATH = PROJECT_DIR / "data" / "processed" / "maintenance_plan.csv"
OUTPUT_PATH = PROJECT_DIR / "data" / "processed" / "work_orders.csv"

# Load maintenance plan
plan = pd.read_csv(PLAN_PATH)

# Generate work orders
work_orders = []

for _, row in plan.iterrows():

    if row["maintenance_priority"] == "Low":
        continue

    work_order = {
        "work_order_id": f"WO-{len(work_orders) + 1:04d}",
        "building_id": row["building_id"],
        "asset_id": row["asset_id"],
        "asset_type": row["asset_type"],
        "failure_probability": row["failure_probability"],
        "risk_level": row["risk_level"],
        "maintenance_priority": row["maintenance_priority"],
        "description": row["recommended_action"],
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "Pending"
    }

    work_orders.append(work_order)

# Save work orders
work_order_df = pd.DataFrame(work_orders)

work_order_df.to_csv(OUTPUT_PATH, index=False)

print("\nWork Order Generation Completed!")
print("Total Work Orders:", len(work_order_df))
print("Output saved to:", OUTPUT_PATH)

if not work_order_df.empty:
    print("\nGenerated Work Orders:")
    print(work_order_df.to_string(index=False))
else:
    print("No work orders generated. No assets have maintenance priority above Low.")

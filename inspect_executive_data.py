
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

FILES = [
    "Energy Agent/data/facility_energy_dataset.csv",
    "Energy Agent/data/hybrid_anomaly_results.csv",
    "Maintenance-Agent/data/processed/asset_health_report.csv",
    "Maintenance-Agent/data/processed/maintenance_plan.csv",
    "Maintenance-Agent/data/processed/work_orders.csv",
    "Occupancy-Agent/data/processed/occupancy_monitoring.csv",
    "Occupancy-Agent/data/processed/space_utilization_report.csv",
    "Occupancy-Agent/data/processed/overcrowding_alerts.csv",
    "Security-Agent/data/processed/access_monitoring.csv",
    "Security-Agent/data/processed/security_alerts.csv",
    "Cost-Optimization-Agent/data/processed/facility_cost_report.csv",
    "Cost-Optimization-Agent/data/processed/savings_estimation.csv",
]

for file in FILES:
    path = BASE_DIR / file

    print("\n" + "=" * 70)
    print("FILE:", file)

    if not path.exists():
        print("FILE NOT FOUND")
        continue

    df = pd.read_csv(path)

    print("Rows:", len(df))
    print("Columns:", list(df.columns))
    print("\nSample:")
    print(df.head(2).to_string(index=False))

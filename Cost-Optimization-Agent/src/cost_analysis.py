
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

ENERGY_DATA = BASE_DIR / "Energy Agent" / "data" / "facility_energy_dataset.csv"

MAINTENANCE_DATA = (
    BASE_DIR / "Maintenance-Agent" / "data" / "processed"
    / "FacilityOps_Maintenance_Simulated_Dataset.csv"
)

OUTPUT_DIR = BASE_DIR / "Cost-Optimization-Agent" / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Assumed cost rates (INR)
ELECTRICITY_RATE = 8.0       # ₹ per kWh
MAINTENANCE_COST_PER_EVENT = 2500.0


def analyze_energy_cost():
    df = pd.read_csv(ENERGY_DATA)

    # Identify energy consumption column
    possible_columns = ["energy_consumption", "energy_kwh", "electricity_kwh"]

    energy_column = next(
        (col for col in possible_columns if col in df.columns),
        None
    )

    if energy_column is None:
        raise ValueError(
            f"Energy column not found. Available columns: {list(df.columns)}"
        )

    df["energy_cost_inr"] = df[energy_column] * ELECTRICITY_RATE

    report = (
        df.groupby("building_id", as_index=False)
        .agg(
            total_energy_kwh=(energy_column, "sum"),
            total_energy_cost=("energy_cost_inr", "sum")
        )
    )

    return report


def analyze_maintenance_cost():
    df = pd.read_csv(MAINTENANCE_DATA)

    # Count synthetic failure events by building
    failures = df[df["failure"] == 1]

    report = (
        failures.groupby("building_id", as_index=False)
        .agg(maintenance_events=("failure", "sum"))
    )

    report["maintenance_cost_inr"] = (
        report["maintenance_events"] * MAINTENANCE_COST_PER_EVENT
    )

    return report


def generate_cost_report():
    energy = analyze_energy_cost()
    maintenance = analyze_maintenance_cost()

    report = pd.merge(
        energy,
        maintenance,
        on="building_id",
        how="outer"
    ).fillna(0)

    report["total_operational_cost_inr"] = (
        report["total_energy_cost"]
        + report["maintenance_cost_inr"]
    )

    output_file = OUTPUT_DIR / "facility_cost_report.csv"
    report.to_csv(output_file, index=False)

    print("\n===== FACILITY COST ANALYSIS =====")
    print(report.to_string(index=False))
    print(f"\nReport saved at: {output_file}")


if __name__ == "__main__":
    generate_cost_report()

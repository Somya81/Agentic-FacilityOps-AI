
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    BASE_DIR / "Cost-Optimization-Agent"
    / "data" / "processed" / "facility_cost_report.csv"
)

OUTPUT_FILE = (
    BASE_DIR / "Cost-Optimization-Agent"
    / "data" / "processed" / "savings_estimation.csv"
)

# Illustrative savings assumptions
ENERGY_SAVINGS_RATE = 0.10
MAINTENANCE_SAVINGS_RATE = 0.08


def estimate_savings():

    df = pd.read_csv(INPUT_FILE)

    df["potential_energy_savings"] = (
        df["total_energy_cost"] * ENERGY_SAVINGS_RATE
    )

    df["potential_maintenance_savings"] = (
        df["maintenance_cost_inr"] * MAINTENANCE_SAVINGS_RATE
    )

    df["total_potential_savings"] = (
        df["potential_energy_savings"]
        + df["potential_maintenance_savings"]
    )

    df["estimated_annual_savings"] = (
        df["total_potential_savings"] * 12
    )

    df.to_csv(OUTPUT_FILE, index=False)

    print("\n===== COST SAVINGS ESTIMATION =====")

    print(
        df[
            [
                "building_id",
                "potential_energy_savings",
                "potential_maintenance_savings",
                "total_potential_savings",
                "estimated_annual_savings"
            ]
        ].to_string(index=False)
    )

    print(f"\nSavings report saved at: {OUTPUT_FILE}")


if __name__ == "__main__":
    estimate_savings()

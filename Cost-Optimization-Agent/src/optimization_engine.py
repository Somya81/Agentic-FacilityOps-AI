
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "Cost-Optimization-Agent" / "data" / "processed"

COST_FILE = DATA_DIR / "facility_cost_report.csv"
SAVINGS_FILE = DATA_DIR / "savings_estimation.csv"

OUTPUT_FILE = DATA_DIR / "optimization_recommendations.csv"


def generate_recommendations():

    cost_df = pd.read_csv(COST_FILE)
    savings_df = pd.read_csv(SAVINGS_FILE)

    df = pd.merge(
        cost_df,
        savings_df[
            [
                "building_id",
                "total_potential_savings",
                "estimated_annual_savings"
            ]
        ],
        on="building_id",
        how="left"
    )

    recommendations = []

    for _, row in df.iterrows():

        actions = []

        if row["total_energy_cost"] > 100000:
            actions.append(
                "Review HVAC schedules and reduce unnecessary electricity usage"
            )

        if row["maintenance_cost_inr"] > 10000:
            actions.append(
                "Introduce preventive maintenance checks for critical assets"
            )

        if row["total_energy_cost"] <= 100000:
            actions.append(
                "Continue monitoring energy consumption and identify further savings"
            )

        if row["maintenance_cost_inr"] <= 10000:
            actions.append(
                "Maintain regular equipment inspections"
            )

        recommendations.append({
            "building_id": row["building_id"],
            "current_operational_cost": row["total_operational_cost_inr"],
            "potential_savings": row["total_potential_savings"],
            "estimated_annual_savings": row["estimated_annual_savings"],
            "recommended_actions": " | ".join(actions)
        })

    result = pd.DataFrame(recommendations)

    result.to_csv(OUTPUT_FILE, index=False)

    print("\n===== COST OPTIMIZATION RECOMMENDATIONS =====")
    print(result.to_string(index=False))

    print(f"\nRecommendations saved at: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_recommendations()

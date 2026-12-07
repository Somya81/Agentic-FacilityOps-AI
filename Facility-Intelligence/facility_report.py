
from pathlib import Path
from datetime import datetime
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

REPORT_DIR = BASE_DIR / "Facility-Intelligence" / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

INPUT_FILES = {
    "energy": BASE_DIR / "Energy Agent/data/hybrid_anomaly_results.csv",
    "maintenance": BASE_DIR / "Maintenance-Agent/data/processed/asset_health_report.csv",
    "work_orders": BASE_DIR / "Maintenance-Agent/data/processed/work_orders.csv",
    "occupancy": BASE_DIR / "Occupancy-Agent/data/processed/occupancy_monitoring.csv",
    "occupancy_alerts": BASE_DIR / "Occupancy-Agent/data/processed/overcrowding_alerts.csv",
    "security_alerts": BASE_DIR / "Security-Agent/data/processed/security_alerts.csv",
    "cost": BASE_DIR / "Cost-Optimization-Agent/data/processed/facility_cost_report.csv",
}


def load_reports():
    data = {}

    for name, path in INPUT_FILES.items():
        if not path.exists():
            raise FileNotFoundError(f"Missing {name} report: {path}")

        data[name] = pd.read_csv(path)

    return data


def generate_report(data):

    energy = data["energy"]
    maintenance = data["maintenance"]
    work_orders = data["work_orders"]
    occupancy = data["occupancy"]
    occupancy_alerts = data["occupancy_alerts"]
    security_alerts = data["security_alerts"]
    cost = data["cost"]

    metrics = [
        ("Report Generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        ("Energy Records", len(energy)),
        ("Energy Anomalies", int(energy["hybrid_anomaly"].sum())),
        ("Total Assets", len(maintenance)),
        (
            "High Risk Assets",
            int((maintenance["risk_level"].astype(str).str.lower() == "high").sum())
        ),
        (
            "Pending Work Orders",
            int((work_orders["status"].astype(str).str.lower() == "pending").sum())
        ),
        ("Occupancy Records", len(occupancy)),
        ("Overcrowding Alerts", len(occupancy_alerts)),
        ("Security Alerts", len(security_alerts)),
        (
            "Operational Cost (INR)",
            round(cost["total_operational_cost_inr"].sum(), 2)
        ),
    ]

    report = pd.DataFrame(metrics, columns=["Metric", "Value"])

    return report


def generate_recommendations(data):

    recommendations = []

    if data["energy"]["hybrid_anomaly"].sum() > 0:
        recommendations.append(
            "Review detected energy anomalies and investigate unusual consumption."
        )

    if len(data["occupancy_alerts"]) > 0:
        recommendations.append(
            "Review overcrowding alerts and improve room capacity management."
        )

    if len(data["security_alerts"]) > 0:
        recommendations.append(
            "Investigate security alerts and review access control records."
        )

    pending = (
        data["work_orders"]["status"].astype(str).str.lower() == "pending"
    ).sum()

    if pending > 0:
        recommendations.append(
            "Review pending maintenance work orders."
        )

    if not recommendations:
        recommendations.append(
            "No immediate issues detected by the current rule-based checks."
        )

    return pd.DataFrame(
        {"Recommendation": recommendations}
    )


def run_report_generator():

    print("\n========== FACILITY INTELLIGENCE REPORT ==========")

    print("Loading reports from all agents...")
    data = load_reports()

    print("Generating facility summary...")
    report = generate_report(data)

    print("Generating recommendations...")
    recommendations = generate_recommendations(data)

    report_path = REPORT_DIR / "facility_intelligence_report.csv"
    recommendations_path = REPORT_DIR / "facility_recommendations.csv"

    report.to_csv(report_path, index=False)
    recommendations.to_csv(recommendations_path, index=False)

    print("\n========== FACILITY SUMMARY ==========")
    print(report.to_string(index=False))

    print("\n========== RECOMMENDATIONS ==========")
    for i, item in enumerate(recommendations["Recommendation"], 1):
        print(f"{i}. {item}")

    print("\nReports saved successfully!")
    print(report_path)
    print(recommendations_path)


if __name__ == "__main__":
    run_report_generator()

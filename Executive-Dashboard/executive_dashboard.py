
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

PATHS = {
    "energy": BASE_DIR / "Energy Agent/data/hybrid_anomaly_results.csv",
    "health": BASE_DIR / "Maintenance-Agent/data/processed/asset_health_report.csv",
    "work_orders": BASE_DIR / "Maintenance-Agent/data/processed/work_orders.csv",
    "occupancy": BASE_DIR / "Occupancy-Agent/data/processed/occupancy_monitoring.csv",
    "overcrowding": BASE_DIR / "Occupancy-Agent/data/processed/overcrowding_alerts.csv",
    "security": BASE_DIR / "Security-Agent/data/processed/access_monitoring.csv",
    "security_alerts": BASE_DIR / "Security-Agent/data/processed/security_alerts.csv",
    "cost": BASE_DIR / "Cost-Optimization-Agent/data/processed/facility_cost_report.csv",
    "savings": BASE_DIR / "Cost-Optimization-Agent/data/processed/savings_estimation.csv",
}

st.title("🏢 Executive Facility Dashboard")
st.caption("Unified overview of Energy, Maintenance, Occupancy, Security and Cost Optimization")

# Load data
missing = [name for name, path in PATHS.items() if not path.exists()]

if missing:
    st.error("Some required reports are missing: " + ", ".join(missing))
    st.stop()

energy = pd.read_csv(PATHS["energy"])
health = pd.read_csv(PATHS["health"])
work_orders = pd.read_csv(PATHS["work_orders"])
occupancy = pd.read_csv(PATHS["occupancy"])
overcrowding = pd.read_csv(PATHS["overcrowding"])
security = pd.read_csv(PATHS["security"])
security_alerts = pd.read_csv(PATHS["security_alerts"])
cost = pd.read_csv(PATHS["cost"])
savings = pd.read_csv(PATHS["savings"])

# Calculate executive KPIs
total_cost = cost["total_operational_cost_inr"].sum()
annual_savings = savings["estimated_annual_savings"].sum()

total_energy = energy["electricity_kwh"].sum()
energy_anomalies = energy["hybrid_anomaly"].sum()
water_bill = energy["water_bill"].sum()

average_health = health["health_score"].mean()
pending_orders = (
    work_orders["status"].astype(str).str.lower() == "pending"
).sum()

average_occupancy = occupancy["occupancy_percentage"].mean()
overcrowding_count = len(overcrowding)

security_event_count = len(security)
security_alert_count = len(security_alerts)

# Executive KPI section
st.divider()
st.subheader("Executive Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Operational Cost", f"₹{total_cost:,.0f}")
c2.metric("Estimated Annual Savings", f"₹{annual_savings:,.0f}")
c3.metric("Energy Consumption", f"{total_energy:,.0f} kWh")
c4.metric("Security Alerts", f"{security_alert_count:,}")

c5, c6, c7, c8 = st.columns(4)

c5.metric("Average Asset Health", f"{average_health:.1f}%")
c6.metric("Pending Work Orders", int(pending_orders))
c7.metric("Average Occupancy", f"{average_occupancy:.1f}%")
c8.metric("Overcrowding Alerts", f"{overcrowding_count:,}")

st.caption(
    "Operational cost currently includes electricity and estimated maintenance "
    "costs. Water bill is displayed separately and is not added to this total."
)

st.divider()

# Agent-wise dashboards
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "⚡ Energy",
    "🔧 Maintenance",
    "🏢 Occupancy",
    "🔐 Security",
    "💰 Cost"
])

with tab1:
    st.subheader("Energy Intelligence")

    col1, col2, col3 = st.columns(3)
    col1.metric("Electricity Consumption", f"{total_energy:,.2f} kWh")
    col2.metric("Detected Anomalies", int(energy_anomalies))
    col3.metric("Water Bill", f"₹{water_bill:,.2f}")

    energy_by_building = (
        energy.groupby("building_id", as_index=False)
        .agg(
            electricity_kwh=("electricity_kwh", "sum"),
            electricity_bill=("electricity_bill", "sum")
        )
    )

    fig = px.bar(
        energy_by_building,
        x="building_id",
        y="electricity_kwh",
        title="Electricity Consumption by Building",
        labels={
            "building_id": "Building",
            "electricity_kwh": "Electricity (kWh)"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(energy_by_building, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Predictive Maintenance")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Assets", len(health))
    col2.metric("Average Health Score", f"{average_health:.1f}%")
    col3.metric("Pending Work Orders", int(pending_orders))

    risk_summary = (
        health["risk_level"].value_counts()
        .rename_axis("Risk Level")
        .reset_index(name="Asset Count")
    )

    fig = px.pie(
        risk_summary,
        names="Risk Level",
        values="Asset Count",
        title="Asset Risk Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Asset Health Report")
    st.dataframe(health, use_container_width=True, hide_index=True)

    st.subheader("Work Orders")
    st.dataframe(work_orders, use_container_width=True, hide_index=True)

with tab3:
    st.subheader("Occupancy Intelligence")

    status_summary = (
        occupancy["occupancy_status"].value_counts()
        .rename_axis("Occupancy Status")
        .reset_index(name="Records")
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Rooms", occupancy["room_id"].nunique())
    col2.metric("Average Occupancy", f"{average_occupancy:.1f}%")
    col3.metric("Overcrowding Records", overcrowding_count)

    fig = px.bar(
        status_summary,
        x="Occupancy Status",
        y="Records",
        title="Occupancy Status Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Space Utilization")
    utilization_file = (
        BASE_DIR / "Occupancy-Agent/data/processed/space_utilization_report.csv"
    )
    if utilization_file.exists():
        utilization = pd.read_csv(utilization_file)
        st.dataframe(utilization, use_container_width=True, hide_index=True)

    st.subheader("Recent Overcrowding Alerts")
    st.dataframe(overcrowding.tail(10), use_container_width=True, hide_index=True)

with tab4:
    st.subheader("Security Intelligence")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Access Events", len(security))
    col2.metric("Security Alerts", security_alert_count)
    col3.metric(
        "Suspicious Access Events",
        int((security["security_flag"] == "Suspicious").sum())
    )

    alert_summary = (
        security_alerts["alert_type"].value_counts()
        .rename_axis("Alert Type")
        .reset_index(name="Count")
    )

    fig = px.bar(
        alert_summary,
        x="Alert Type",
        y="Count",
        title="Security Alert Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Security Alert Records")
    st.dataframe(
        security_alerts.tail(20),
        use_container_width=True,
        hide_index=True
    )

with tab5:
    st.subheader("Cost Optimization")

    col1, col2 = st.columns(2)
    col1.metric("Total Operational Cost", f"₹{total_cost:,.2f}")
    col2.metric("Estimated Annual Savings", f"₹{annual_savings:,.2f}")

    fig = px.bar(
        cost,
        x="building_id",
        y=["total_energy_cost", "maintenance_cost_inr"],
        barmode="group",
        title="Building-wise Operational Cost",
        labels={
            "value": "Cost (INR)",
            "building_id": "Building",
            "variable": "Cost Category"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

    fig2 = px.bar(
        savings,
        x="building_id",
        y="estimated_annual_savings",
        title="Estimated Annual Savings by Building",
        labels={
            "building_id": "Building",
            "estimated_annual_savings": "Savings (INR)"
        }
    )
    st.plotly_chart(fig2, use_container_width=True)

    recommendation_file = (
        BASE_DIR / "Cost-Optimization-Agent/data/processed/"
        "optimization_recommendations.csv"
    )

    if recommendation_file.exists():
        recommendations = pd.read_csv(recommendation_file)
        st.subheader("Optimization Recommendations")
        st.dataframe(
            recommendations,
            use_container_width=True,
            hide_index=True
        )

# Download executive report
st.divider()
st.subheader("Download Executive Report")

executive_report = cost.merge(
    savings[["building_id", "estimated_annual_savings"]],
    on="building_id",
    how="left"
)

csv_data = executive_report.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Executive Cost Report",
    data=csv_data,
    file_name="facility_executive_cost_report.csv",
    mime="text/csv"
)

# Facility Intelligence Reports
st.divider()
st.header("📑 Facility Intelligence Reports")

intelligence_dir = (
    BASE_DIR / "Facility-Intelligence" / "reports"
)

facility_report_path = (
    intelligence_dir / "facility_intelligence_report.csv"
)

recommendations_path = (
    intelligence_dir / "facility_recommendations.csv"
)

if facility_report_path.exists():

    st.subheader("Consolidated Facility Report")

    facility_report = pd.read_csv(facility_report_path)

    st.dataframe(
        facility_report,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="📥 Download Facility Intelligence Report",
        data=facility_report.to_csv(index=False).encode("utf-8"),
        file_name="facility_intelligence_report.csv",
        mime="text/csv"
    )

else:
    st.warning(
        "Facility report not found. Run facility_report.py first."
    )


if recommendations_path.exists():

    st.subheader("Facility Recommendations")

    facility_recommendations = pd.read_csv(
        recommendations_path
    )

    st.dataframe(
        facility_recommendations,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="📥 Download Facility Recommendations",
        data=facility_recommendations.to_csv(index=False).encode("utf-8"),
        file_name="facility_recommendations.csv",
        mime="text/csv"
    )

else:
    st.warning(
        "Recommendations not found. Run facility_report.py first."
    )

st.caption("Agentic FacilityOps AI Platform | Executive Intelligence")

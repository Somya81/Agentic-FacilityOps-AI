
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"

st.set_page_config(
    page_title="Cost Optimization Dashboard",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Cost Optimization Dashboard")
st.caption("Facility Operations – Cost Analysis & Savings Intelligence")

cost_file = DATA_DIR / "facility_cost_report.csv"
savings_file = DATA_DIR / "savings_estimation.csv"
recommendations_file = DATA_DIR / "optimization_recommendations.csv"

if not all(p.exists() for p in [
    cost_file, savings_file, recommendations_file
]):
    st.error("Reports not found. Run cost_agent.py first.")
    st.stop()

cost_df = pd.read_csv(cost_file)
savings_df = pd.read_csv(savings_file)
recommendations_df = pd.read_csv(recommendations_file)

total_cost = cost_df["total_operational_cost_inr"].sum()
energy_cost = cost_df["total_energy_cost"].sum()
maintenance_cost = cost_df["maintenance_cost_inr"].sum()
annual_savings = savings_df["estimated_annual_savings"].sum()

# KPI metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Operational Cost", f"₹{total_cost:,.2f}")
col2.metric("Energy Cost", f"₹{energy_cost:,.2f}")
col3.metric("Maintenance Cost", f"₹{maintenance_cost:,.2f}")
col4.metric("Estimated Annual Savings", f"₹{annual_savings:,.2f}")

st.divider()

# Building-wise cost analysis
st.subheader("Building-wise Operational Cost")

fig = px.bar(
    cost_df,
    x="building_id",
    y=["total_energy_cost", "maintenance_cost_inr"],
    barmode="group",
    title="Energy vs Maintenance Cost",
    labels={
        "value": "Cost (INR)",
        "building_id": "Building",
        "variable": "Cost Category"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Savings analysis
st.subheader("Potential Annual Savings")

fig2 = px.bar(
    savings_df,
    x="building_id",
    y="estimated_annual_savings",
    text_auto=".2s",
    title="Estimated Annual Savings by Building",
    labels={
        "building_id": "Building",
        "estimated_annual_savings": "Savings (INR)"
    }
)

st.plotly_chart(fig2, use_container_width=True)

# Recommendations
st.subheader("Optimization Recommendations")

st.dataframe(
    recommendations_df,
    use_container_width=True,
    hide_index=True
)

# Detailed reports
with st.expander("View Cost Analysis Data"):
    st.dataframe(cost_df, use_container_width=True)

with st.expander("View Savings Estimation Data"):
    st.dataframe(savings_df, use_container_width=True)

st.success("Cost Optimization Analysis Loaded Successfully")


import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"

st.set_page_config(
    page_title="Security Intelligence",
    page_icon="🔐",
    layout="wide"
)

monitor_path = DATA_DIR / "access_monitoring.csv"
alerts_path = DATA_DIR / "security_alerts.csv"

if not monitor_path.exists() or not alerts_path.exists():
    st.error("Security data not found. Run the security monitoring script first.")
    st.stop()

df = pd.read_csv(monitor_path)
alerts = pd.read_csv(alerts_path)

st.title("🔐 Security Intelligence Agent")
st.caption("Access Monitoring | Unauthorized Access Detection | Security Alerts")

# KPI metrics
total_records = len(df)
denied = (df["access_status"] == "Denied").sum()
high_alerts = (df["security_flag"] == "High Alert").sum()
total_alerts = len(alerts)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Access Records", total_records)
col2.metric("Denied Access", denied)
col3.metric("High Alerts", high_alerts)
col4.metric("Total Security Alerts", total_alerts)

st.divider()

# Access status chart
st.subheader("Access Status Analysis")

status_counts = df["access_status"].value_counts().reset_index()
status_counts.columns = ["Status", "Count"]

fig1 = px.pie(
    status_counts,
    names="Status",
    values="Count",
    title="Granted vs Denied Access"
)

st.plotly_chart(fig1, use_container_width=True)

# Building analysis
st.subheader("Building-wise Access Analysis")

building_counts = df.groupby(
    ["building_id", "access_status"]
).size().reset_index(name="Count")

fig2 = px.bar(
    building_counts,
    x="building_id",
    y="Count",
    color="access_status",
    barmode="group",
    title="Access Records by Building"
)

st.plotly_chart(fig2, use_container_width=True)

# Access logs
st.subheader("Access Monitoring Logs")

st.dataframe(df, use_container_width=True)

# Security alerts
st.subheader("🚨 Security Alerts")

if alerts.empty:
    st.success("No security alerts detected.")
else:
    st.dataframe(alerts, use_container_width=True)

    alert_counts = alerts["alert_type"].value_counts().reset_index()
    alert_counts.columns = ["Alert Type", "Count"]

    fig3 = px.bar(
        alert_counts,
        x="Alert Type",
        y="Count",
        title="Security Alert Analysis"
    )

    st.plotly_chart(fig3, use_container_width=True)

# Download alerts
st.download_button(
    "Download Security Alerts CSV",
    data=alerts.to_csv(index=False),
    file_name="security_alerts.csv",
    mime="text/csv"
)

st.divider()
st.caption("Prototype using simulated access-control data.")

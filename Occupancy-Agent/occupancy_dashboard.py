
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

DATA_DIR = BASE_DIR / "data" / "processed"

monitor = pd.read_csv(DATA_DIR / "occupancy_monitoring.csv")
utilization = pd.read_csv(DATA_DIR / "space_utilization_report.csv")
alerts = pd.read_csv(DATA_DIR / "overcrowding_alerts.csv")
forecast = pd.read_csv(DATA_DIR / "occupancy_forecast.csv")

monitor["timestamp"] = pd.to_datetime(monitor["timestamp"])
forecast["timestamp"] = pd.to_datetime(forecast["timestamp"])



st.title("🏢 Occupancy Intelligence Dashboard")
st.caption("AI-Powered Facilty Occupancy Monitoring & Space Analytics")

# Sidebar filters
st.sidebar.header("Filters")

buildings = ["All"] + sorted(monitor["building_id"].unique().tolist())
selected_building = st.sidebar.selectbox("Select Building", buildings)

if selected_building != "All":
    monitor = monitor[monitor["building_id"] == selected_building]
    utilization = utilization[
        utilization["building_id"] == selected_building
    ]
    alerts = alerts[alerts["building_id"] == selected_building]
    forecast = forecast[
        forecast["building_id"] == selected_building
    ]

# KPI metrics
total_rooms = utilization["room_id"].nunique()
avg_occupancy = monitor["occupancy_percentage"].mean()
overcrowded_count = len(alerts)
total_records = len(monitor)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Rooms", total_rooms)
c2.metric("Average Occupancy", f"{avg_occupancy:.1f}%")
c3.metric("Overcrowding Alerts", overcrowded_count)
c4.metric("Total Records", total_records)

# Navigation
page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Occupancy Monitoring",
        "Space Utilization",
        "Overcrowding Alerts",
        "Occupancy Heatmap",
        "Occupancy Forecast",
        "AI Occupancy Assistant"
    ]
)

if page == "Overview":
    st.subheader("Occupancy Overview")

    status_counts = monitor["occupancy_status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Count"]

    fig = px.pie(
        status_counts,
        names="Status",
        values="Count",
        title="Occupancy Status Distribution",
        hole=0.4
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Room Utilization")
    st.dataframe(utilization, use_container_width=True)

elif page == "Occupancy Monitoring":
    st.subheader("Live-Style Occupancy Monitoring")

    fig = px.line(
        monitor.groupby("timestamp")["occupancy_count"].sum().reset_index(),
        x="timestamp",
        y="occupancy_count",
        title="Total Building Occupancy Over Time"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(monitor, use_container_width=True)

elif page == "Space Utilization":
    st.subheader("Space Utilization Analysis")

    fig = px.bar(
        utilization,
        x="room_id",
        y="average_utilization",
        color="utilization_status",
        title="Average Room Utilization",
        labels={"average_utilization": "Average Utilization (%)"}
    )
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(utilization, use_container_width=True)

elif page == "Overcrowding Alerts":
    st.subheader("Overcrowding Detection")

    st.metric("Total Alerts", len(alerts))

    if not alerts.empty:
        st.dataframe(alerts, use_container_width=True)
    else:
        st.success("No overcrowding detected.")

elif page == "Occupancy Heatmap":
    st.subheader("Occupancy Heatmap")

    heatmap_data = monitor.copy()
    heatmap_data["hour"] = heatmap_data["timestamp"].dt.hour
    heatmap_data["day"] = heatmap_data["timestamp"].dt.day_name()

    heatmap = heatmap_data.pivot_table(
        index="day",
        columns="hour",
        values="occupancy_percentage",
        aggfunc="mean"
    )

    day_order = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]
    heatmap = heatmap.reindex(day_order)

    fig = px.imshow(
        heatmap,
        labels=dict(x="Hour of Day", y="Day", color="Occupancy (%)"),
        title="Average Occupancy by Day and Hour",
        aspect="auto",
        color_continuous_scale="RdYlGn_r"
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "Occupancy Forecast":
    st.subheader("Occupancy Forecast")

    fig = px.line(
        forecast,
        x="timestamp",
        y=["occupancy_count", "predicted_occupancy"],
        title="Actual vs Predicted Occupancy"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        forecast[
            ["timestamp", "building_id", "room_id",
             "occupancy_count", "predicted_occupancy"]
        ],
        use_container_width=True
    )

elif page == "AI Occupancy Assistant":
    st.subheader("AI Occupancy Assistant")

    question = st.text_input("Ask an occupancy-related question")

    if st.button("Ask AI"):
        if question:
            from src.occupancy_agent import ask_occupancy_ai

            with st.spinner("Analyzing occupancy data..."):
                answer = ask_occupancy_ai(question)

            st.markdown("### AI Response")
            st.write(answer)
        else:
            st.warning("Please enter a question.")

st.sidebar.success("Occupancy Agent Active")

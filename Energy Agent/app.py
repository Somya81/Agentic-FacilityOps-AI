
import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIGURATION ----------------
from pathlib import Path

# Energy Agent folder location
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
st.set_page_config(
    page_title="FacilityOps Energy Dashboard",
    page_icon="⚡",
    layout="wide"
)

# ---------------- LOAD DATA ----------------

df = pd.read_csv(DATA_DIR / "facility_energy_dataset.csv")

anomaly_df = pd.read_csv(DATA_DIR / "hybrid_anomaly_results.csv")
anomaly_df["timestamp"] = pd.to_datetime(anomaly_df["timestamp"])

recommendation_df = pd.read_csv(DATA_DIR / "energy_recommendations.csv")
recommendation_df["timestamp"] = pd.to_datetime(
    recommendation_df["timestamp"]
)

forecast_df = pd.read_csv(DATA_DIR / "energy_forecast_results.csv")

# ---------------- SIDEBAR NAVIGATION ----------------

st.sidebar.title("⚡ FacilityOps")
st.sidebar.caption("Energy Intelligence Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Energy Analytics",
        "Anomaly Detection",
        "Recommendations",
        "Energy Forecast"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Module 1: Energy Intelligence")


# ---------------- OVERVIEW ----------------

if page == "Overview":

    st.title("⚡ Energy Dashboard")
    st.write(
        "Monitor building energy consumption and "
        "get insights into energy usage."
    )

    st.subheader("Overall Energy Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Buildings",
        df["building_id"].nunique()
    )

    col2.metric(
        "Total Records",
        len(df)
    )

    col3.metric(
        "Electricity (kWh)",
        f"{df['electricity_kwh'].sum():,.2f}"
    )

    col4.metric(
        "Water (Liters)",
        f"{df['water_liter'].sum():,.2f}"
    )

    st.divider()

    st.subheader("Building Overview")

    summary = df.groupby("building_id").agg(
        Total_Electricity=("electricity_kwh", "sum"),
        Total_Water=("water_liter", "sum"),
        Average_Occupancy=("occupancy", "mean")
    ).round(2)

    st.dataframe(summary, use_container_width=True)

    st.info(
        "Select a section from the sidebar to explore "
        "energy analytics, anomalies, recommendations and forecasting."
    )


# ---------------- ENERGY ANALYTICS ----------------

elif page == "Energy Analytics":

    st.title("📊 Energy Consumption Analytics")

    st.write(
        "Analyze electricity and water consumption "
        "across different buildings."
    )

    electricity = df.groupby("building_id")[
        "electricity_kwh"
    ].sum()

    water = df.groupby("building_id")[
        "water_liter"
    ].sum()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Electricity Consumption")
        st.bar_chart(electricity)

    with col2:
        st.subheader("Water Consumption")
        st.bar_chart(water)

    st.divider()

    st.subheader("Building-wise Energy Data")

    st.dataframe(
        df.groupby("building_id").agg(
            Total_Electricity=("electricity_kwh", "sum"),
            Total_Water=("water_liter", "sum"),
            Average_Temperature=("temperature_c", "mean"),
            Average_Occupancy=("occupancy", "mean")
        ).round(2),
        use_container_width=True
    )


# ---------------- ANOMALY DETECTION ----------------

elif page == "Anomaly Detection":

    st.title("🚨 Anomaly Detection")

    st.write(
        "Identify unusual energy and utility consumption "
        "using the hybrid anomaly detection system."
    )

    detected = anomaly_df[
        anomaly_df["hybrid_anomaly"] == True
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Detected Anomalies",
        len(detected)
    )

    col2.metric(
        "Total Records",
        len(anomaly_df)
    )

    col3.metric(
        "Buildings Monitored",
        anomaly_df["building_id"].nunique()
    )

    st.divider()

    st.subheader("Detected Anomaly Records")

    st.dataframe(
        detected[
            [
                "timestamp",
                "building_id",
                "electricity_kwh",
                "water_liter",
                "ground_truth_anomaly",
                "anomaly_reason"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Ground-truth labels are available because this is a simulated dataset. "
        "They are used for evaluation, not as live detection inputs."
    )


# ---------------- RECOMMENDATIONS ----------------

elif page == "Recommendations":

    st.title("💡 Energy-Saving Recommendations")

    st.write(
        "Suggested actions based on unusual sensor readings "
        "to help investigate possible energy wastage."
    )

    st.metric(
        "Total Recommendations",
        len(recommendation_df)
    )

    st.divider()

    st.subheader("Recommended Actions")

    display_columns = [
        "timestamp",
        "building_id",
        "alert_type",
        "occupancy",
        "electricity_kwh",
        "water_liter",
        "recommendation"
    ]

    # Use only columns available in the CSV
    display_columns = [
        col for col in display_columns
        if col in recommendation_df.columns
    ]

    st.dataframe(
        recommendation_df[display_columns],
        use_container_width=True,
        hide_index=True
    )


# ---------------- ENERGY FORECAST ----------------

elif page == "Energy Forecast":

    st.title("🔮 Energy Consumption Forecast")

    st.write(
        "Compare actual and predicted electricity consumption "
        "for Building B001."
    )

    st.subheader("Actual vs Predicted Consumption")

    st.line_chart(
        forecast_df[
            [
                "Actual Electricity (kWh)",
                "Predicted Electricity (kWh)"
            ]
        ]
    )

    st.divider()

    st.subheader("Forecast Results")

    st.dataframe(
        forecast_df[
            [
                "Actual Electricity (kWh)",
                "Predicted Electricity (kWh)"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "This is an initial forecasting prototype evaluated "
        "on historical test data, not a live future forecast."
    )




# ---------------- DASHBOARD STYLING ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F5F7FB;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #172554;
}

[data-testid="stSidebar"] * {
    color: white;
}

/* Main headings */
h1, h2, h3 {
    color: #172554;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

/* Dataframes */
[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #E2E8F0;
}

</style>
""", unsafe_allow_html=True)

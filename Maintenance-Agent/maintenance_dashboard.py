
import os
import streamlit as st
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv
from google import genai


# ==================================================
# PROJECT PATHS
# ==================================================

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data" / "processed"

PLAN_PATH = DATA_DIR / "maintenance_plan.csv"
WORK_ORDER_PATH = DATA_DIR / "work_orders.csv"
HEALTH_PATH = DATA_DIR / "asset_health_report.csv"

load_dotenv(PROJECT_DIR / ".env")


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="FacilityOps | Maintenance Intelligence",
    page_icon="🏢",
    layout="wide"
)


# ==================================================
# CUSTOM DESIGN
# ==================================================

st.markdown("""
<style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    .main-title {
        font-size: 30px;
        font-weight: 700;
        color: #172554;
    }

    .subtitle {
        color: #64748b;
        font-size: 14px;
        margin-bottom: 25px;
    }

    .metric-card {
        background: #f1f5f9;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }

    .metric-label {
        color: #64748b;
        font-size: 14px;
    }

    .metric-value {
        color: #0f172a;
        font-size: 28px;
        font-weight: 700;
    }

    .section-title {
        font-size: 21px;
        font-weight: 650;
        color: #172554;
        margin-top: 15px;
    }
</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():

    plan = pd.read_csv(PLAN_PATH)
    health = pd.read_csv(HEALTH_PATH)

    if WORK_ORDER_PATH.exists():
        orders = pd.read_csv(WORK_ORDER_PATH)
    else:
        orders = pd.DataFrame()

    return plan, health, orders


if not PLAN_PATH.exists() or not HEALTH_PATH.exists():

    st.error(
        "Required data files are missing. "
        "Run the maintenance pipeline first."
    )

    st.stop()


plan, health, orders = load_data()


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def metric_card(label, value):

    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
    """, unsafe_allow_html=True)


def percentage(series):

    return (
        pd.to_numeric(series, errors="coerce")
        .fillna(0) * 100
    )


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    st.markdown("## 🏢 FacilityOps")

    st.caption("Predictive Maintenance System")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Asset Health",
            "Risk Analysis",
            "Maintenance Plan",
            "Work Orders",
            "AI Maintenance Assistant"
        ]
    )

    st.divider()

    st.caption("AI-Powered Facility Intelligence")


# ==================================================
# COMMON METRICS
# ==================================================

total_assets = len(plan)

risk = plan["risk_level"].astype(str).str.lower()

priority = (
    plan["maintenance_priority"]
    .astype(str)
    .str.lower()
)

high_risk = risk.isin(["high", "critical"]).sum()

medium_risk = risk.eq("medium").sum()

low_risk = risk.eq("low").sum()

pending_orders = (
    orders["status"].astype(str).str.lower().eq("pending").sum()
    if not orders.empty else 0
)


# ==================================================
# OVERVIEW
# ==================================================

if page == "Overview":

    st.markdown(
        '<div class="main-title">'
        'Predictive Maintenance Dashboard'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Monitor equipment health, identify failure risks '
        'and manage maintenance activities.'
        '</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("Total Assets", total_assets)

    with c2:
        metric_card("High / Critical Risk", int(high_risk))

    with c3:
        metric_card("Medium Risk", int(medium_risk))

    with c4:
        metric_card("Pending Work Orders", int(pending_orders))

    st.divider()

    left, right = st.columns(2)

    with left:

        st.markdown("### Asset Risk Distribution")

        risk_data = pd.DataFrame(
            {
                "Assets": [
                    low_risk,
                    medium_risk,
                    high_risk
                ]
            },
            index=[
                "Low",
                "Medium",
                "High / Critical"
            ]
        )

        st.bar_chart(risk_data)

    with right:

        st.markdown("### Maintenance Priority")

        priority_data = (
            plan["maintenance_priority"]
            .value_counts()
            .reindex(
                ["Critical", "High", "Medium", "Low"],
                fill_value=0
            )
        )

        st.bar_chart(priority_data)

    st.divider()

    st.markdown("### Assets Requiring Attention")

    attention = plan[
        plan["maintenance_priority"]
        .astype(str)
        .str.lower() != "low"
    ].sort_values(
        "failure_probability",
        ascending=False
    )

    if attention.empty:

        st.success(
            "No assets currently require elevated maintenance priority."
        )

    else:

        st.dataframe(
            attention[
                [
                    "building_id",
                    "asset_id",
                    "asset_type",
                    "failure_probability",
                    "risk_level",
                    "maintenance_priority"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )


# ==================================================
# ASSET HEALTH
# ==================================================

elif page == "Asset Health":

    st.markdown("## Asset Health Monitoring")

    st.caption(
        "Health scores and predicted failure probabilities "
        "for all monitored assets."
    )

    building_filter = st.selectbox(
        "Select Building",
        ["All"] + sorted(
            plan["building_id"].dropna().unique().tolist()
        )
    )

    asset_data = plan.copy()

    if building_filter != "All":

        asset_data = asset_data[
            asset_data["building_id"] == building_filter
        ]

    st.metric(
        "Assets Displayed",
        len(asset_data)
    )

    st.dataframe(
        asset_data[
            [
                "building_id",
                "asset_id",
                "asset_type",
                "health_score",
                "failure_probability",
                "risk_level"
            ]
        ].sort_values("health_score"),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Health Score Comparison")

    chart_data = (
        asset_data
        .set_index("asset_id")[["health_score"]]
    )

    st.bar_chart(chart_data)


# ==================================================
# RISK ANALYSIS
# ==================================================

elif page == "Risk Analysis":

    st.markdown("## Failure Risk Analysis")

    st.caption(
        "Identify assets with higher model-predicted "
        "failure probability."
    )

    risk_data = plan.copy()

    risk_data["failure_probability"] = percentage(
        risk_data["failure_probability"]
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card("High / Critical", int(high_risk))

    with c2:
        metric_card("Medium", int(medium_risk))

    with c3:
        metric_card("Low", int(low_risk))

    st.markdown("### Highest Failure Risk Assets")

    st.dataframe(
        risk_data.sort_values(
            "failure_probability",
            ascending=False
        )[
            [
                "building_id",
                "asset_id",
                "asset_type",
                "failure_probability",
                "risk_level",
                "maintenance_priority"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Failure Probability (%)")

    chart_data = (
        risk_data.sort_values(
            "failure_probability",
            ascending=False
        )
        .head(10)
        .set_index("asset_id")[["failure_probability"]]
    )

    st.bar_chart(chart_data)


# ==================================================
# MAINTENANCE PLAN
# ==================================================

elif page == "Maintenance Plan":

    st.markdown("## Maintenance Planning")

    st.caption(
        "Recommended actions and maintenance priorities "
        "for facility assets."
    )

    selected_priority = st.selectbox(
        "Filter by Priority",
        ["All", "Critical", "High", "Medium", "Low"]
    )

    filtered_plan = plan.copy()

    if selected_priority != "All":

        filtered_plan = filtered_plan[
            filtered_plan["maintenance_priority"]
            .astype(str)
            .str.lower()
            == selected_priority.lower()
        ]

    st.metric(
        "Assets in Selected Priority",
        len(filtered_plan)
    )

    st.dataframe(
        filtered_plan[
            [
                "building_id",
                "asset_id",
                "asset_type",
                "failure_probability",
                "risk_level",
                "maintenance_priority",
                "recommended_action"
            ]
        ].sort_values(
            "failure_probability",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# WORK ORDERS
# ==================================================

elif page == "Work Orders":

    st.markdown("## Maintenance Work Orders")

    st.caption(
        "Generated maintenance tasks for assets "
        "requiring attention."
    )

    if orders.empty:

        st.info(
            "No work orders generated yet. "
            "Run work_order_generator.py."
        )

    else:

        c1, c2 = st.columns(2)

        with c1:

            metric_card(
                "Total Work Orders",
                len(orders)
            )

        with c2:

            metric_card(
                "Pending Orders",
                int(
                    orders["status"]
                    .astype(str)
                    .str.lower()
                    .eq("pending")
                    .sum()
                )
            )

        st.markdown("### Work Order Records")

        st.dataframe(
            orders,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Work Orders CSV",
            data=orders.to_csv(index=False),
            file_name="maintenance_work_orders.csv",
            mime="text/csv"
        )


# ==================================================
# AI MAINTENANCE ASSISTANT
# ==================================================

elif page == "AI Maintenance Assistant":

    st.markdown("## AI Maintenance Assistant")

    st.caption(
        "Ask questions about asset health, failure risks "
        "and maintenance recommendations."
    )

    st.info(
        "The AI assistant uses Gemini and your current "
        "maintenance reports to answer questions."
    )

    question = st.text_input(
        "Ask your maintenance question",
        placeholder=(
            "Which asset has the highest failure risk "
            "and what action is recommended?"
        )
    )

    if st.button("Ask AI", type="primary"):

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            api_key = os.getenv("GEMINI_API_KEY")

            if not api_key:

                st.error(
                    "GEMINI_API_KEY not found. "
                    "Check your Maintenance-Agent/.env file."
                )

            else:

                client = None

                try:

                    with st.spinner(
                        "AI is analyzing maintenance data..."
                    ):

                        client = genai.Client(
                            api_key=api_key
                        )

                        context = f"""
                        ASSET HEALTH REPORT:

                        {health.to_string(index=False)}

                        MAINTENANCE PLAN:

                        {plan.to_string(index=False)}

                        WORK ORDERS:

                        {orders.to_string(index=False)}
                        """

                        prompt = f"""
                        You are an AI Predictive Maintenance Assistant.

                        Use only the following facility data
                        to answer the user's question.

                        {context}

                        User Question:
                        {question}

                        Instructions:
                        - Answer using the provided data.
                        - Identify relevant assets and risk levels.
                        - Explain maintenance recommendations clearly.
                        - Never invent sensor readings or asset information.
                        - If information is unavailable, say so.
                        - Recommendations are advisory,
                          not confirmed diagnoses.
                        """

                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=prompt
                        )

                    st.success("AI Response")

                    st.markdown(response.text)

                except Exception as e:

                    st.error(
                        f"AI Maintenance Agent Error: {type(e).__name__}"
                    )

                    st.write(str(e))

                finally:

                    if client is not None:
                        client.close()


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "FacilityOps Predictive Maintenance | "
    "Model predictions and recommendations are advisory. "
    "Dataset uses simulated equipment readings."
)

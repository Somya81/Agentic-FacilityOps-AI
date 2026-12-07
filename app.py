
import streamlit as st

st.set_page_config(
    page_title="FacilityOps AI Platform",
    page_icon="🏢",
    layout="wide"
)

# Agent dashboard pages
energy_page = st.Page(
    "Energy Agent/app.py",
    title="Energy Agent",
    icon="⚡"
)

maintenance_page = st.Page(
    "Maintenance-Agent/maintenance_dashboard.py",
    title="Maintenance Agent",
    icon="🔧"
)

occupancy_page = st.Page(
    "Occupancy-Agent/occupancy_dashboard.py",
    title="Occupancy Agent",
    icon="🏢"
)

security_page = st.Page(
    "Security-Agent/security_dashboard.py",
    title="Security Agent",
    icon="🔐"
)

cost_page = st.Page(
    "Cost-Optimization-Agent/cost_dashboard.py",
    title="Cost Optimization",
    icon="💰"
)

executive_page = st.Page(
    "Executive-Dashboard/executive_dashboard.py",
    title="Executive Dashboard",
    icon="📊"
)
def home():
    st.title("🏢 Agentic FacilityOps AI Platform")
    st.subheader(
        "AI-Powered Building Operations & Facility Intelligence System"
    )

    st.write(
        "Monitor and manage building operations through intelligent AI agents."
    )

    st.divider()
    st.subheader("Facility Operations Agents")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("## ⚡")
        st.subheader("Energy Agent")
        st.write("Energy monitoring and optimization.")
        st.page_link(energy_page, label="Open Energy Dashboard",
                     use_container_width=True)

    with col2:
        st.markdown("## 🔧")
        st.subheader("Maintenance Agent")
        st.write("Asset health and predictive maintenance.")
        st.page_link(maintenance_page, label="Open Maintenance Dashboard",
                     use_container_width=True)

    with col3:
        st.markdown("## 🏢")
        st.subheader("Occupancy Agent")
        st.write("Occupancy monitoring and space utilization.")
        st.page_link(occupancy_page, label="Open Occupancy Dashboard",
                     use_container_width=True)

    col4, col5 = st.columns(2)

    with col4:
        st.markdown("## 🔐")
        st.subheader("Security Agent")
        st.write("Access monitoring and security alerts.")
        st.page_link(security_page, label="Open Security Dashboard",
                     use_container_width=True)

    with col5:
        st.markdown("## 💰")
        st.subheader("Cost Optimization Agent")
        st.write("Operational cost analysis and savings recommendations.")
        st.page_link(cost_page, label="Open Cost Dashboard",
                     use_container_width=True)

    st.divider()
    st.caption("Agentic FacilityOps AI Platform | Milestone 4")


home_page = st.Page(
    home,
    title="Home",
    icon="🏠",
    default=True
)

pages = [
    home_page,
    energy_page,
    maintenance_page,
    occupancy_page,
    security_page,
    cost_page,
    executive_page
]

pg = st.navigation(pages)
pg.run()

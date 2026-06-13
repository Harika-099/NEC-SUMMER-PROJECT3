import streamlit as st
import sqlite3
import pandas as pd
import os
import plotly.express as px

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Healthcare AI System",
    page_icon="🏥",
    layout="wide"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

/* Main App */
.stApp{
    background-color:#0F172A;
}

/* Sidebar */
[data-testid="stSidebar"]{
    background-color:#020617;
}

/* Metric Cards */
[data-testid="stMetric"]{
    background:#1E293B;
    border:1px solid #334155;
    padding:20px;
    border-radius:18px;
    box-shadow:0 4px 15px rgba(0,0,0,0.4);
}

/* Headers */
h1,h2,h3{
    color:white !important;
}

/* Buttons */
.stButton > button{
    border-radius:10px;
    font-weight:bold;
}

/* Tables */
[data-testid="stDataFrame"]{
    border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# DATABASE
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

# -----------------------------------
# SIDEBAR
# -----------------------------------

try:
    st.sidebar.image(
        "assets/hospital_logo.png",
        width=180
    )
except:
    pass

st.sidebar.title("🏥 Healthcare AI")

st.sidebar.success(
    "AI Powered Healthcare Prediction & Resource Management System"
)

if st.sidebar.button("🔄 Refresh Dashboard"):
    st.rerun()

# -----------------------------------
# LOAD DATA
# -----------------------------------

conn = get_connection()

try:
    patients = pd.read_sql_query(
        "SELECT * FROM patients",
        conn
    )
except:
    patients = pd.DataFrame()

try:
    doctors = pd.read_sql_query(
        "SELECT * FROM doctors",
        conn
    )
except:
    doctors = pd.DataFrame()

try:
    appointments = pd.read_sql_query(
        "SELECT * FROM appointments",
        conn
    )
except:
    appointments = pd.DataFrame()

try:
    beds = pd.read_sql_query(
        "SELECT * FROM beds",
        conn
    )
except:
    beds = pd.DataFrame()

conn.close()

# -----------------------------------
# HEADER
# -----------------------------------

st.title(
    "🏥 AI Powered Healthcare Prediction & Resource Management System"
)

st.markdown("""
### Welcome to the Intelligent Healthcare Platform

✅ Predict Diseases

✅ Recommend Treatments

✅ Manage Patients

✅ Optimize Hospital Resources

✅ Monitor Bed Availability

✅ Analyze Medical Reports

✅ Generate Healthcare Analytics
""")

st.markdown("---")

# -----------------------------------
# KPI CARDS
# -----------------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("👨 Patients", len(patients))

with c2:
    st.metric("👨‍⚕️ Doctors", len(doctors))

with c3:
    st.metric("📅 Appointments", len(appointments))

with c4:
    st.metric("🛏 Beds", len(beds))

# -----------------------------------
# LIVE ANALYTICS
# -----------------------------------

st.markdown("---")

a1, a2, a3 = st.columns(3)

with a1:
    st.metric(
        "🏥 Hospital Resources",
        len(doctors) + len(beds)
    )

with a2:
    st.metric(
        "👨 Active Patients",
        len(patients)
    )

with a3:
    st.metric(
        "📈 Hospital Activity",
        len(appointments)
    )

# -----------------------------------
# CHARTS
# -----------------------------------

st.markdown("---")

overview = pd.DataFrame({
    "Category": [
        "Patients",
        "Doctors",
        "Appointments",
        "Beds"
    ],
    "Count": [
        len(patients),
        len(doctors),
        len(appointments),
        len(beds)
    ]
})

col1, col2 = st.columns(2)

with col1:

    fig1 = px.bar(
        overview,
        x="Category",
        y="Count",
        text="Count",
        title="Hospital Overview"
    )

    fig1.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0F172A",
        plot_bgcolor="#0F172A",
        font_color="white",
        height=450
    )

    st.plotly_chart(
        fig1,
        width="stretch"
    )

with col2:

    fig2 = px.pie(
        overview,
        names="Category",
        values="Count",
        hole=0.5,
        title="Resource Distribution"
    )

    fig2.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0F172A",
        font_color="white",
        height=450
    )

    st.plotly_chart(
        fig2,
        width="stretch"
    )

# -----------------------------------
# MODULES
# -----------------------------------

st.markdown("---")

st.subheader("🚀 System Modules")

m1, m2, m3 = st.columns(3)

with m1:
    st.success("👤 Authentication")
    st.success("🏥 Patient Management")
    st.success("👨‍⚕️ Doctor Management")
    st.success("📅 Appointment Booking")
    st.success("📋 EHR Records")
    st.success("🧠 Disease Prediction")

with m2:
    st.info("💊 Treatment Recommendation")
    st.info("📈 Outcome Prediction")
    st.info("🛏 Bed Management")
    st.info("👩‍⚕️ Staff Scheduling")
    st.info("📦 Resource Allocation")

with m3:
    st.warning("📄 Medical Report Analysis")
    st.warning("🚨 Emergency Alerts")
    st.warning("🤖 AI Chatbot")
    st.warning("📊 Analytics Dashboard")
    st.warning("📑 Reports")

# -----------------------------------
# TABS
# -----------------------------------

st.markdown("---")

tab1, tab2 = st.tabs(
    ["📅 Recent Appointments", "📊 Reports"]
)

# -----------------------------------
# APPOINTMENTS
# -----------------------------------

with tab1:

    search = st.text_input(
        "🔍 Search Appointment"
    )

    filtered = appointments.copy()

    if search and not appointments.empty:

        filtered = appointments[
            appointments.astype(str)
            .apply(
                lambda x: x.str.contains(
                    search,
                    case=False,
                    na=False
                )
            )
            .any(axis=1)
        ]

    if not filtered.empty:

        st.dataframe(
            filtered.tail(10),
            width="stretch"
        )

    else:
        st.info(
            "No Appointments Available"
        )

# -----------------------------------
# REPORTS
# -----------------------------------

with tab2:

    st.subheader("📥 Download Reports")

    if not appointments.empty:

        st.download_button(
            "Download Appointment Report",
            appointments.to_csv(index=False),
            "appointments.csv",
            "text/csv"
        )

    if not patients.empty:

        st.download_button(
            "Download Patient Report",
            patients.to_csv(index=False),
            "patients.csv",
            "text/csv"
        )

# -----------------------------------
# FOOTER
# -----------------------------------

st.markdown("---")

st.success(
    "✅ Healthcare AI System Loaded Successfully"
)
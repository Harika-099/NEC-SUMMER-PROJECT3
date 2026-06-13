import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import os

# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="Healthcare Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Healthcare Analytics Dashboard")

# -----------------------------
# DATABASE
# -----------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DB_PATH = os.path.join(
    BASE_DIR,
    "database.db"
)

def get_connection():
    return sqlite3.connect(DB_PATH)

# -----------------------------
# LOAD DATA
# -----------------------------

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

# -----------------------------
# REFRESH BUTTON
# -----------------------------

if st.button("🔄 Refresh Dashboard"):
    st.rerun()

# -----------------------------
# KPI CARDS
# -----------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "👨 Patients",
        len(patients)
    )

with c2:
    st.metric(
        "👨‍⚕️ Doctors",
        len(doctors)
    )

with c3:
    st.metric(
        "📅 Appointments",
        len(appointments)
    )

with c4:
    st.metric(
        "🛏 Beds",
        len(beds)
    )

st.markdown("---")

# -----------------------------
# OVERVIEW CHART
# -----------------------------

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

st.subheader("📈 Hospital Overview")

fig = px.bar(
    overview,
    x="Category",
    y="Count",
    title="Healthcare Resources Overview"
)

st.plotly_chart(
    fig,
    width="stretch"
)

# -----------------------------
# TABS
# -----------------------------

tab1, tab2, tab3 = st.tabs([
    "📋 Patients",
    "📅 Appointments",
    "🛏 Resources"
])

# -----------------------------
# PATIENT TAB
# -----------------------------

with tab1:

    st.subheader("Patient Records")

    if not patients.empty:

        st.dataframe(
            patients,
            width="stretch"
        )

        csv = patients.to_csv(
            index=False
        )

        st.download_button(
            "📥 Download Patients",
            csv,
            "patients.csv",
            "text/csv"
        )

    else:
        st.info("No Patient Data Available")

# -----------------------------
# APPOINTMENTS TAB
# -----------------------------

with tab2:

    st.subheader("Appointment Records")

    if not appointments.empty:

        search = st.text_input(
            "Search Appointment"
        )

        filtered = appointments.copy()

        if search:

            filtered = appointments[
                appointments.astype(str)
                .apply(
                    lambda x:
                    x.str.contains(
                        search,
                        case=False,
                        na=False
                    )
                )
                .any(axis=1)
            ]

        st.dataframe(
            filtered,
            width="stretch"
        )

        if "status" in appointments.columns:

            status_df = (
                appointments["status"]
                .value_counts()
                .reset_index()
            )

            status_df.columns = [
                "Status",
                "Count"
            ]

            fig2 = px.pie(
                status_df,
                names="Status",
                values="Count",
                title="Appointment Status"
            )

            st.plotly_chart(
                fig2,
                width="stretch"
            )

    else:
        st.info("No Appointment Data")

# -----------------------------
# RESOURCE TAB
# -----------------------------

with tab3:

    st.subheader("Hospital Resources")

    if not beds.empty:

        st.dataframe(
            beds,
            width="stretch"
        )

        if "status" in beds.columns:

            bed_df = (
                beds["status"]
                .value_counts()
                .reset_index()
            )

            bed_df.columns = [
                "Status",
                "Count"
            ]

            fig3 = px.bar(
                bed_df,
                x="Status",
                y="Count",
                title="Bed Availability"
            )

            st.plotly_chart(
                fig3,
                width="stretch"
            )

    else:
        st.info("No Bed Data Available")

# -----------------------------
# FOOTER
# -----------------------------

st.markdown("---")

st.success(
    "✅ Analytics Dashboard Loaded Successfully"
)
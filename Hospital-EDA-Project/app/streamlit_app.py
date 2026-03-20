import streamlit as st
import pandas as pd
import plotly.express as px
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(to right, #1f4037, #99f2c8);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Page config
st.set_page_config(page_title="Hospital Analytics", layout="wide")

# Sidebar
st.sidebar.title("🏥 Analytics")
menu = st.sidebar.radio("Navigation", ["Upload Dataset", "Dashboard"])

# Title
st.title("Hospital Resource Utilization & Patient Flow Analysis")

# Upload Section
if menu == "Upload Dataset":
    uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"])

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        st.success("Dataset Uploaded Successfully!")
        st.dataframe(df.head())

        # Save temp
        df.to_csv("uploaded_data.csv", index=False)

# Dashboard Section
if menu == "Dashboard":
    try:
        df = pd.read_csv("uploaded_data.csv")

        # Rename columns (important)
        df = df.rename(columns={
            "Facility_Name": "Hospital Name",
            "CCS_Diagnosis_Description": "Diagnosis",
            "Length_of_Stay": "Length of Stay",
            "Total_Charges": "Total Charges"
        })

        # KPIs
        total_patients = df.shape[0]
        total_revenue = df["Total Charges"].sum()
        avg_stay = df["Length of Stay"].mean()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Patients", total_patients)
        col2.metric("Total Revenue", f"₹ {int(total_revenue):,}")
        col3.metric("Avg Stay", round(avg_stay, 2))

        st.markdown("---")

        # Charts row 1
        col1, col2 = st.columns(2)

        # Patient trend
        trend = df.groupby("Discharge_Year").size().reset_index(name="Patients")
        fig1 = px.line(trend, x="Discharge_Year", y="Patients", title="Patient Trend")
        col1.plotly_chart(fig1, use_container_width=True)

        # Gender pie
        fig2 = px.pie(df, names="Gender", title="Gender Distribution")
        col2.plotly_chart(fig2, use_container_width=True)

        # Charts row 2
        col3, col4 = st.columns(2)

        # Top diagnosis
        diag = df["Diagnosis"].value_counts().head(10).reset_index()
        diag.columns = ["Diagnosis", "Count"]
        fig3 = px.bar(diag, x="Diagnosis", y="Count", title="Top Diagnoses")
        col3.plotly_chart(fig3, use_container_width=True)

        # Revenue by hospital
        hosp = df.groupby("Hospital Name")["Total Charges"].sum().nlargest(10).reset_index()
        fig4 = px.bar(hosp, x="Hospital Name", y="Total Charges", title="Top Hospitals by Revenue")
        col4.plotly_chart(fig4, use_container_width=True)

        st.markdown("---")

        # Data preview
        st.subheader("Dataset Preview")
        st.dataframe(df.head(20))

    except:
        st.warning("Please upload dataset first from Upload section!")
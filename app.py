import streamlit as st
import pandas as pd
import mysql.connector

st.set_page_config(page_title="Hospital Analytics", layout="wide")

conn = mysql.connector.connect(
    host="db",
    user="root",
    password="root",
    database="hospital_db"
)

query = "SELECT * FROM patients"

df = pd.read_sql(query, conn)

# -----------------------------
# Dashboard Title
# -----------------------------

st.title("Hospital Analytics Dashboard")

# -----------------------------
# Metrics
# -----------------------------

total_patients = len(df)
total_revenue = df["bill_amount"].sum()
average_bill = df["bill_amount"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Patients", total_patients)
col2.metric("Total Revenue", f"₹{total_revenue}")
col3.metric("Average Bill", f"₹{average_bill:.2f}")

# -----------------------------
# Data Table
# -----------------------------

st.subheader("Patient Records")

st.dataframe(df)

# -----------------------------
# Charts
# -----------------------------

st.subheader("Revenue By Patient")

chart_data = df.set_index("name")["bill_amount"]

st.bar_chart(chart_data)
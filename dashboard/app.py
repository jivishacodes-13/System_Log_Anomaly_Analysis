import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page Configuration
st.set_page_config(
    page_title="System Log Analysis",
    page_icon="🔐",
    layout="wide"
)

# Load Dataset
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "Security_Logs_Sanitized.csv"

df = pd.read_csv(DATA_PATH)

df["Id"] = pd.to_numeric(df["Id"], errors="coerce")

df["TimeCreated"] = pd.to_datetime(
    df["TimeCreated"],
    dayfirst=True,
    errors="coerce"
)

# Event Mapping
event_names = {
    4624: "Successful Login",
    4625: "Failed Login",
    4672: "Special Privileges",
    4798: "User Group Enumeration",
    4799: "Local Group Enumeration",
    5379: "Credential Manager Access",
    5382: "Credential Vault Access"
}

df["Event Name"] = df["Id"].map(event_names).fillna("Other Event")

# Header
st.title("🔐 System Log Analysis Dashboard")

st.markdown(
    "### Windows Security Event Monitoring & Suspicious Activity Analysis"
)

st.divider()

# Key Metrics
total_events = len(df)

successful = (df["Id"] == 4624).sum()

failed = (df["Id"] == 4625).sum()

unique_events = df["Id"].nunique()

credential = df["Id"].isin([5379, 5382]).sum()

privileges = (df["Id"] == 4672).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", total_events)

col2.metric("Successful Logins", successful)

col3.metric("Failed Logins", failed)

col4.metric("Unique Event IDs", unique_events)

st.divider()

# Event Distribution
st.subheader("📊 Event Distribution")

event_counts = df["Event Name"].value_counts().reset_index()

event_counts.columns = ["Event Type", "Count"]

fig = px.bar(
    event_counts,
    x="Event Type",
    y="Count",
    color="Event Type",
    title="Frequency of Security Events",
    text="Count"
)

st.plotly_chart(fig, use_container_width=True)

# Login Analysis
st.subheader("🔑 Login Analysis")

login_data = pd.DataFrame({
    "Login Type": ["Successful Login", "Failed Login"],
    "Count": [successful, failed]
})

fig2 = px.pie(
    login_data,
    names="Login Type",
    values="Count",
    title="Login Event Distribution",
    hole=0.4
)

st.plotly_chart(fig2, use_container_width=True)

# Security Activity
st.subheader("🛡️ Security Activity")

col1, col2 = st.columns(2)

with col1:
    st.metric("Credential Access Events", credential)

with col2:
    st.metric("Special Privilege Events", privileges)

# Timeline
st.subheader("🕒 Event Timeline")

timeline = (
    df.dropna(subset=["TimeCreated"])
    .set_index("TimeCreated")
    .resample("10s")
    .size()
    .reset_index(name="Event Count")
)

fig3 = px.line(
    timeline,
    x="TimeCreated",
    y="Event Count",
    title="Security Events Over Time",
    markers=True
)

st.plotly_chart(fig3, use_container_width=True)

# Event Records
st.subheader("📋 Security Event Records")

st.dataframe(
    df[[
        "TimeCreated",
        "Id",
        "Event Name",
        "LevelDisplayName",
        "MachineName"
    ]],
    use_container_width=True
)

# Recommendations
st.subheader("⚠️ Security Recommendations")

recommendations = [
    "Review repeated Credential Manager access events.",
    "Investigate unusual user and group enumeration.",
    "Verify special privilege assignments.",
    "Monitor successful login activity.",
    "Continue monitoring failed authentication attempts."
]

for recommendation in recommendations:
    st.write("•", recommendation)

st.divider()

st.caption(
    "System Log Analysis Project | Windows Security Logs | Python & Streamlit"
)
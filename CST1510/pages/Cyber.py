import streamlit as st
import pandas as pd
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

from app.data.incidents import get_all_incidents, insert_incident


st.title("Incident Monitoring Center")


with st.spinner("Fetching incident records..."):
    data = get_all_incidents()

if not isinstance(data, pd.DataFrame) or data.empty:
    st.warning("No incident data available.")
    st.stop()

records = data.copy()


hidden_cols = [c for c in ["created_at"] if c in records.columns]
records.drop(columns=hidden_cols, inplace=True, errors="ignore")
records.fillna("N/A", inplace=True)

st.subheader("Recorded Incidents")
st.dataframe(records, use_container_width=True)


st.subheader("Severity Distribution")

severity_stats = (
    records["severity"]
    .value_counts()
    .rename_axis("severity")
    .reset_index(name="count")
)

st.bar_chart(severity_stats.set_index("severity"))


st.subheader("Report New Incident")

with st.form("incident_entry_form"):
    col1, col2 = st.columns(2)

    with col1:
        incident_type = st.text_input("Incident Category")
        severity = st.selectbox("Severity Level", ["Low", "Medium", "High"])

    with col2:
        status = st.selectbox("Current Status", ["Open", "In Progress", "Resolved", "Closed"])
        incident_date = st.date_input("Incident Date")

    description = st.text_area("Incident Description")

    submitted = st.form_submit_button("Submit Incident")

    if submitted:
        payload = {
            "date": incident_date,
            "incident_type": incident_type,
            "severity": severity,
            "status": status,
            "description": description,
            "reported_by": st.session_state.get("username"),
        }

        insert_incident(**payload)
        st.success("Incident successfully recorded.")
        st.rerun()

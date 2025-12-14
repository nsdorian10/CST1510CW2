import sys
from pathlib import Path
import os
import streamlit as st
import google.generativeai as genai


BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from app.data.incidents import get_all_incidents


st.title("Incident Intelligence Panel")
st.caption("AI-assisted analysis of recorded cybersecurity incidents")


GEMINI_KEY = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")
if not GEMINI_KEY:
    st.error("AI services are unavailable. Gemini API key not configured.")
    st.stop()

genai.configure(api_key=GEMINI_KEY)
ai_model = genai.GenerativeModel("models/gemini-2.0-pro")



data = get_all_incidents()
if data.empty:
    st.info("No incident records found.")
    st.stop()



def label(row):
    return f"#{row['id']} | {row['incident_type']} [{row['severity']}]"

incident_map = {label(r): r for _, r in data.iterrows()}
selection = st.selectbox("Select an incident", list(incident_map.keys()))
current = incident_map[selection]


st.markdown("### Incident Overview")
st.markdown(f"**Type:** {current['incident_type']}")
st.markdown(f"**Severity:** {current['severity']}")
st.markdown(f"**Status:** {current['status']}")
st.markdown("**Description:**")
st.info(current["description"])



if st.button("Generate AI Analysis"):
    analysis_prompt = f"""
You are acting as a cybersecurity risk analyst.

Review the incident below and provide a structured explanation covering:
1. What likely occurred
2. Why this incident is dangerous
3. Immediate response actions
4. Preventive measures for the future

Incident Type: {current['incident_type']}
Severity Level: {current['severity']}
Current Status: {current['status']}

Incident Description:
{current['description']}
"""

    try:
        with st.spinner("Running AI analysis..."):
            result = ai_model.generate_content(analysis_prompt)

        st.markdown("### AI Assessment")
        st.write(result.text)

    except Exception as err:
        st.warning(
            "The AI service could not process this request at the moment.\n\n"
            f"Details: {err}"
        )

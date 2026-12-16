import streamlit as st

from maya_page import render

st.set_page_config(
    page_title="Guardian Group — Maya AI Advisor",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Live POC agent "Guardian Group Insurance Advisor".
AGENT_ID = "agent_1601kvbas7m8f7wrsn0q4tfp4tjb"

render(
    agent_id=AGENT_ID,
    lang_pills=["🇳🇱 NL", "🇬🇧 EN"],
)

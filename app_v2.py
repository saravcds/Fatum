import streamlit as st

from maya_page import agent_id_from_secrets, render

st.set_page_config(
    page_title="Guardian Group — Maya AI Advisor (v2)",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Maya v2: runs on the ElevenLabs test agent "Maya TEST - Papiamento".
# The live POC (app.py) stays on agent_1601kvbas7m8f7wrsn0q4tfp4tjb.
# To point this page at another agent without a code change, set MAYA_AGENT_ID in Streamlit secrets.
AGENT_ID = agent_id_from_secrets("agent_4801m9ydec13eht82r530hpa2pdr")

render(
    agent_id=AGENT_ID,
    lang_pills=["🇨🇼 PAP", "🇳🇱 NL", "🇬🇧 EN"],
    sub_suffix=" &middot; v2",
    voice_hint="Talk to Maya in Papiamentu, Dutch or English",
    chat_placeholder="Skirbi, typ of type a message&#x2026;",
    # DEMO ONLY: maya3d-demo.glb is the Ready Player Me "brunette" avatar from TalkingHead,
    # licensed CC BY-NC 4.0 (non-commercial). Swap back to "app/static/maya3d.glb" (CC0)
    # or a commercially licensed model before any client or public launch.
    avatar_3d="app/static/maya3d-demo.glb",
)

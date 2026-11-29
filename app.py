import streamlit as st

from frontend.styles import apply_styles, init_session_state

st.set_page_config(
    page_title="PitchRank AI",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_session_state()
apply_styles()

with st.sidebar:
    st.title("🏆 PitchRank AI")
    st.caption("AI-powered hackathon judging assistant")
    st.divider()
    st.markdown("### Competition")
    st.write(st.session_state.competition.get("name", "No competition selected"))
    st.divider()
    st.caption("Prototype • 3 teams")

st.title("PitchRank AI")
st.write("Welcome to your AI-powered hackathon judging workspace.")
st.info(
    "Use the sidebar to configure judging requirements, manage student presentations, "
    "and evaluate teams."
)
st.page_link("pages/1_Dashboard.py", label="Open Dashboard", icon="🏠")

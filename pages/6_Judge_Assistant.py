import streamlit as st

from frontend.styles import apply_styles, init_session_state

init_session_state()
apply_styles()

st.title("🎙️ Voice Judge Assistant")
st.info("This page will be implemented in Stage 6.")

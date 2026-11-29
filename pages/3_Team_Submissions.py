import streamlit as st

from frontend.styles import apply_styles, init_session_state

init_session_state()
apply_styles()

st.title("📂 Student Presentations")
st.info("This page will be implemented in Stage 3.")

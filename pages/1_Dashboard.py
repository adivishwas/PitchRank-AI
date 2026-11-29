import streamlit as st

from frontend.styles import apply_styles, init_session_state

init_session_state()
apply_styles()

st.title("🏆 Competition Dashboard")
st.markdown("Manage your hackathon teams and review their evaluation progress.")

teams = st.session_state.teams
evaluations = st.session_state.evaluations
total_teams = len(teams)
evaluated_teams = len(evaluations)
completion = (evaluated_teams / total_teams * 100) if total_teams else 0

st.subheader(st.session_state.competition.get("name", "No competition selected"))

registered_col, evaluated_col, progress_col = st.columns(3)
registered_col.metric("Registered Teams", total_teams)
evaluated_col.metric("Evaluated Teams", evaluated_teams)
progress_col.metric("Evaluation Progress", f"{completion:.0f}%")

st.divider()
st.subheader("Judging Workflow")
requirements_col, submissions_col = st.columns(2)
with requirements_col:
    st.markdown("### 1. Judge Requirements")
    st.markdown(
        '<p class="pitchrank-muted">Define the competition context and the criteria used to score each team.</p>',
        unsafe_allow_html=True,
    )
    st.page_link(
        "pages/2_Judge_Requirements.py",
        label="Configure Requirements",
        icon="⚙️",
    )
with submissions_col:
    st.markdown("### 2. Student Presentations")
    st.markdown(
        '<p class="pitchrank-muted">Register teams and keep their presentations ready for review.</p>',
        unsafe_allow_html=True,
    )
    st.page_link(
        "pages/3_Team_Submissions.py",
        label="Manage Submissions",
        icon="📂",
    )

st.divider()
st.subheader("Evaluation Results")
evaluations_col, leaderboard_col = st.columns(2)
with evaluations_col:
    st.page_link("pages/4_Evaluation.py", label="View AI Evaluations", icon="🤖")
with leaderboard_col:
    st.page_link("pages/5_Leaderboard.py", label="View Leaderboard", icon="🏅")

st.page_link("pages/6_Judge_Assistant.py", label="Open Voice Judge Assistant", icon="🎙️")

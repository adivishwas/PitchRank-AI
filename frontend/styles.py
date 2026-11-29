import streamlit as st


def apply_styles():
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        [data-testid="stSidebar"] {
            border-right: 1px solid #E5E7EB;
        }
        .pitchrank-card {
            background: #F8FAFC;
            padding: 1.2rem;
            border-radius: 12px;
            border: 1px solid #E2E8F0;
        }
        .pitchrank-muted {
            color: #64748B;
            font-size: 0.9rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def init_session_state():
    if "competition" not in st.session_state:
        st.session_state.competition = {
            "name": "College Innovation Hackathon",
            "domain": "",
            "problem_statement": "",
        }
    if "judge_profile" not in st.session_state:
        st.session_state.judge_profile = {}
    if "teams" not in st.session_state:
        st.session_state.teams = []
    if "evaluations" not in st.session_state:
        st.session_state.evaluations = {}
    if "rankings" not in st.session_state:
        st.session_state.rankings = []

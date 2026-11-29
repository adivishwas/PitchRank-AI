"""
frontend/styles.py
==================
Shared styles, session-state initialisation, weighted-score math,
and sidebar renderer for PitchRank AI.

Every page must call init_session_state(), apply_styles(), and render_sidebar()
at the top so refreshing any sub-page never causes a KeyError or loses styling.
"""

from __future__ import annotations
import streamlit as st


# ---------------------------------------------------------------------------
# CSS STYLES
# ---------------------------------------------------------------------------

def apply_styles() -> None:
    """Inject global CSS into the Streamlit app."""
    st.markdown(
        """
        <style>
        /* Root light-mode enforcement */
        [data-testid="stAppViewContainer"] {
            background-color: #F8FAFC !important;
            color: #0F172A !important;
        }

        [data-testid="stHeader"] {
            background-color: #F8FAFC !important;
        }

        [data-testid="stSidebar"] {
            background-color: #FFFFFF !important;
            color: #0F172A !important;
            border-right: 1px solid #E5E7EB;
        }

        [data-testid="stMain"] {
            background-color: #F8FAFC !important;
            color: #0F172A !important;
        }

        /* Layout */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        /* Sidebar */
        [data-testid="stSidebar"] {
            border-right: 1px solid #E5E7EB;
        }

        /* Standard card component */
        .pitchrank-card {
            background: #FFFFFF !important;
            padding: 1.4rem 1.6rem;
            border-radius: 12px;
            border: 1px solid #E2E8F0 !important;
            margin-bottom: 1rem;
            color: #0F172A !important;
        }

        .pitchrank-card strong, .pitchrank-card b, .pitchrank-card h1, .pitchrank-card h2, .pitchrank-card h3, .pitchrank-card h4 {
            color: #0F172A !important;
        }

        .pitchrank-card p, .pitchrank-card span, .pitchrank-card div {
            color: #0F172A;
        }

        /* Muted text */
        .pitchrank-muted {
            color: #64748B !important;
            font-size: 0.9rem;
            line-height: 1.5;
        }

        /* Badge */
        .pitchrank-badge {
            display: inline-block;
            background: #EFF6FF;
            color: #1D4ED8;
            font-size: 0.78rem;
            font-weight: 600;
            padding: 2px 10px;
            border-radius: 999px;
            border: 1px solid #BFDBFE;
            margin-right: 4px;
            margin-bottom: 4px;
        }

        /* Evidence / Citation blocks — left accent border */
        .pitchrank-evidence {
            background: #EEF2FF !important;
            border-left: 4px solid #4F46E5 !important;
            padding: 0.6rem 0.8rem;
            margin: 0.5rem 0;
            color: #1E293B !important;
            font-size: 0.88rem;
            font-style: italic;
            border-radius: 0 6px 6px 0;
        }

        /* Warning / missing info block */
        .pitchrank-warning {
            background: #FFFBEB !important;
            border: 1px solid #F59E0B !important;
            border-left: 4px solid #D97706 !important;
            border-radius: 8px;
            padding: 1rem 1.2rem;
            margin: 0.8rem 0;
            color: #78350F !important;
        }

        .pitchrank-warning strong, .pitchrank-warning b, .pitchrank-warning h1, .pitchrank-warning h2, .pitchrank-warning h3, .pitchrank-warning h4 {
            color: #92400E !important;
        }

        .pitchrank-warning p, .pitchrank-warning span, .pitchrank-warning li, .pitchrank-warning div {
            color: #78350F !important;
        }

        /* Wispr Flow optimised text areas */
        textarea {
            font-size: 1.05rem !important;
            line-height: 1.6 !important;
        }

        /* Podium cards */
        .podium-gold   { border-left: 4px solid #F59E0B; background: #FFFBEB; border-radius: 10px; padding: 1rem; color: #0F172A !important; }
        .podium-silver { border-left: 4px solid #94A3B8; background: #F8FAFC; border-radius: 10px; padding: 1rem; color: #0F172A !important; }
        .podium-bronze { border-left: 4px solid #B45309; background: #FEF3C7; border-radius: 10px; padding: 1rem; color: #0F172A !important; }

        /* Score banner */
        .score-banner {
            background: linear-gradient(135deg, #667EEA 0%, #764BA2 100%);
            color: white;
            padding: 1.5rem 2rem;
            border-radius: 14px;
            text-align: center;
            margin-bottom: 1.5rem;
        }

        /* Chip buttons row */
        .stButton > button {
            border-radius: 999px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# SESSION STATE INITIALISATION
# ---------------------------------------------------------------------------

def init_session_state() -> None:
    """
    Safely initialise all shared session-state keys if they are missing.
    Call this at the top of app.py and every page in pages/.
    """
    if "competition" not in st.session_state:
        st.session_state.competition = {
            "name": "College Innovation Hackathon 2026",
            "domain": "Multi-Domain Innovation",
            "sub_domain": "AI, IoT & Social Impact",
            "problem_statement": (
                "Build practical, scalable technology solutions for real-world "
                "challenges in India."
            ),
        }

    if "judge_profile" not in st.session_state:
        st.session_state.judge_profile = {
            "mandatory_requirements": [
                "Working prototype or MVP must be demonstrated",
                "Solution must address a real problem in the Indian context",
                "Team must present a clear problem statement with supporting data",
            ],
            "preferred_requirements": [
                "Real-world pilot data or user validation preferred",
                "Open-source or affordable technology stack is a plus",
                "Scalability roadmap beyond the hackathon",
            ],
            "keywords": ["innovation", "social impact", "india", "scalable", "prototype"],
            "criteria": [
                {"name": "Innovation", "weight": 25},
                {"name": "Problem Relevance", "weight": 20},
                {"name": "Feasibility", "weight": 20},
                {"name": "Technical Approach", "weight": 20},
                {"name": "Real-World Impact", "weight": 15},
            ],
        }

    if "teams" not in st.session_state:
        st.session_state.teams = []

    if "evaluations" not in st.session_state:
        st.session_state.evaluations = {}

    if "rankings" not in st.session_state:
        st.session_state.rankings = []

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    if "tts_enabled" not in st.session_state:
        st.session_state.tts_enabled = True

    if "assistant_query_input" not in st.session_state:
        st.session_state.assistant_query_input = ""

    if "judge_dictation_area" not in st.session_state:
        st.session_state.judge_dictation_area = ""


# ---------------------------------------------------------------------------
# WEIGHTED SCORE MATH
# ---------------------------------------------------------------------------

def calculate_weighted_score(scores: dict, criteria: list) -> float:
    """
    Deterministic weighted-score calculation on a 0–10 scale.

    Parameters
    ----------
    scores : dict
        {criterion_name: float}  — individual scores (0–10).
    criteria : list
        [{"name": str, "weight": int}] — weights should sum to 100.

    Returns
    -------
    float
        Weighted score on a 0–10 scale (rounded to 2 decimal places).
        Returns 0.0 if criteria is empty or total weight is 0.
    """
    total_weight = sum(c.get("weight", 0) for c in criteria)
    if total_weight == 0:
        return 0.0

    weighted_sum = 0.0
    for c in criteria:
        name = c.get("name", "")
        weight = c.get("weight", 0)
        score = scores.get(name, 0.0)
        # Clamp score to [0, 10]
        score = max(0.0, min(10.0, float(score)))
        weighted_sum += score * weight

    return round(weighted_sum / total_weight, 2)


# ---------------------------------------------------------------------------
# RANKINGS RECOMPUTATION
# ---------------------------------------------------------------------------

def recompute_rankings() -> None:
    """
    Recalculate st.session_state.rankings sorted descending by weighted score.
    Call whenever evaluations or judge criteria weights change.
    """
    criteria = st.session_state.judge_profile.get("criteria", [])
    teams = st.session_state.teams
    evaluations = st.session_state.evaluations

    ranked = []
    for team in teams:
        tid = team["team_id"]
        if tid in evaluations:
            ev = evaluations[tid]
            raw_scores = {
                c["name"]: ev.get("scores", {}).get(c["name"], {}).get("score", 0.0)
                for c in criteria
            }
            wscore = calculate_weighted_score(raw_scores, criteria)
            ranked.append({
                "team_id": tid,
                "team_name": team["team_name"],
                "project_title": team["project_title"],
                "domain": team["domain"],
                "weighted_score": wscore,
                "scores": {c["name"]: raw_scores[c["name"]] for c in criteria},
            })

    ranked.sort(key=lambda x: x["weighted_score"], reverse=True)
    st.session_state.rankings = ranked


# ---------------------------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------------------------

def render_sidebar() -> None:
    """
    Render the consistent sidebar across all pages.
    Shows competition info, live stats, and demo control buttons.
    """
    with st.sidebar:
        st.title("🏆 PitchRank AI")
        st.caption("Voice-First AI Judge Assistant • Powered by Wispr Flow")
        st.divider()

        # Active competition
        comp = st.session_state.competition
        st.markdown(f"**{comp.get('name', 'No Competition')}**")
        st.markdown(
            f"<span style='color:#64748B; font-size:0.85rem;'>{comp.get('domain', '')} "
            f"• {comp.get('sub_domain', '')}</span>",
            unsafe_allow_html=True,
        )

        st.divider()

        # Live status
        teams = st.session_state.teams
        evaluations = st.session_state.evaluations
        n_teams = len(teams)
        n_eval = len(evaluations)

        col1, col2 = st.columns(2)
        col1.metric("Teams", n_teams)
        col2.metric("Evaluated", n_eval)

        st.divider()

        # Demo buttons
        if st.button("🚀 Load Demo Hackathon (5 Teams)", use_container_width=True):
            _load_demo_hackathon()

        if st.button("🔄 Reset Workspace", use_container_width=True):
            _reset_workspace()

        st.divider()

        # Navigation shortcuts
        st.markdown("**Navigate**")
        st.page_link("app.py", label="🏠 Home")
        st.page_link("pages/1_Dashboard.py", label="📊 Dashboard")
        st.page_link("pages/2_Judge_Requirements.py", label="⚙️ Judge Requirements")
        st.page_link("pages/3_Team_Submissions.py", label="📂 Team Submissions")
        st.page_link("pages/4_Evaluation.py", label="🤖 AI Evaluation")
        st.page_link("pages/5_Leaderboard.py", label="🏅 Leaderboard")
        st.page_link("pages/6_Judge_Assistant.py", label="🎙️ Voice Assistant")


def _load_demo_hackathon() -> None:
    """Load 5 demo teams and pre-evaluate 3 of them."""
    from frontend.mock_services import get_demo_teams, evaluate_team

    demo_teams = get_demo_teams()
    st.session_state.teams = demo_teams

    # Pre-evaluate 3 teams (leave 2 pending for live demo)
    pre_eval_ids = ["krishisense", "medmitra", "civicpulse"]
    for team in demo_teams:
        if team["team_id"] in pre_eval_ids:
            ev = evaluate_team(team, st.session_state.judge_profile)
            st.session_state.evaluations[team["team_id"]] = ev
            # Update team status
            team["status"] = "evaluated"

    recompute_rankings()
    st.success("✅ Demo hackathon loaded! 5 teams registered, 3 pre-evaluated.")
    st.rerun()


def _reset_workspace() -> None:
    """Clear all teams, evaluations, rankings and chat history."""
    st.session_state.teams = []
    st.session_state.evaluations = {}
    st.session_state.rankings = []
    st.session_state.chat_history = []
    st.success("🔄 Workspace reset. Ready for a fresh demo.")
    st.rerun()

"""
pages/1_Dashboard.py — Competition Dashboard
PitchRank AI • Voice-First AI Judge Assistant
"""

import streamlit as st

st.set_page_config(
    page_title="Dashboard — PitchRank AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

from frontend.styles import init_session_state, apply_styles, render_sidebar, calculate_weighted_score

init_session_state()
apply_styles()
render_sidebar()

# ---------------------------------------------------------------------------
# HEADER
# ---------------------------------------------------------------------------
st.markdown("# 📊 Competition Dashboard")

comp = st.session_state.competition
teams = st.session_state.teams
evaluations = st.session_state.evaluations
criteria = st.session_state.judge_profile.get("criteria", [])

# ---------------------------------------------------------------------------
# COMPETITION HEADER CARD
# ---------------------------------------------------------------------------
st.markdown(
    f"""
    <div class='pitchrank-card'>
        <strong style='font-size:1.2rem;'>🏆 {comp.get('name', 'No Competition Selected')}</strong><br/>
        <span class='pitchrank-muted'>
            <strong>Domain:</strong> {comp.get('domain', '—')} &nbsp;|&nbsp;
            <strong>Sub-domain:</strong> {comp.get('sub_domain', '—')}
        </span><br/><br/>
        <span style='color:#374151;'><strong>Problem Statement:</strong><br/>
        {comp.get('problem_statement', 'Not configured yet.')}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

st.divider()

# ---------------------------------------------------------------------------
# KPI METRICS
# ---------------------------------------------------------------------------
total_teams = len(teams)
evaluated_count = len(evaluations)
completion = round(evaluated_count / total_teams * 100) if total_teams else 0

# Find current leader
leader_name = "Pending"
leader_score = 0.0
if st.session_state.rankings:
    top = st.session_state.rankings[0]
    leader_name = top["team_name"]
    leader_score = top["weighted_score"]

k1, k2, k3, k4 = st.columns(4)
k1.metric("📋 Registered Teams", total_teams)
k2.metric("✅ Evaluated Teams", evaluated_count)
k3.metric("📈 Evaluation Progress", f"{completion}%")
k4.metric(
    "🥇 Current Leader",
    leader_name,
    delta=f"{leader_score:.2f}/10" if leader_score > 0 else None,
)

st.divider()

# ---------------------------------------------------------------------------
# JUDGING WORKFLOW CARDS (2×2 GRID)
# ---------------------------------------------------------------------------
st.markdown("## Judging Workflow")

wf1, wf2 = st.columns(2)

with wf1:
    st.markdown(
        """
        <div class='pitchrank-card'>
            <strong style='font-size:1.05rem;'>⚙️ 1. Judge Requirements</strong><br/>
            <p class='pitchrank-muted'>
            Use Wispr Flow to dictate your judging criteria, mandatory requirements,
            and evaluation weights. The AI parses your voice dictation into a structured profile.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/2_Judge_Requirements.py", label="Configure Requirements →", icon="⚙️")

with wf2:
    st.markdown(
        """
        <div class='pitchrank-card'>
            <strong style='font-size:1.05rem;'>📂 2. Team Submissions</strong><br/>
            <p class='pitchrank-muted'>
            Register student teams, upload slide decks and pitch recordings,
            and paste or dictate Wispr Notetaker transcripts for each presentation.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/3_Team_Submissions.py", label="Manage Submissions →", icon="📂")

wf3, wf4 = st.columns(2)

with wf3:
    st.markdown(
        """
        <div class='pitchrank-card'>
            <strong style='font-size:1.05rem;'>🤖 3. AI Evaluations</strong><br/>
            <p class='pitchrank-muted'>
            Run AI evaluation on each team. Review criterion-by-criterion scores with
            slide and audio evidence. Override scores as a human judge.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/4_Evaluation.py", label="View AI Evaluations →", icon="🤖")

with wf4:
    st.markdown(
        """
        <div class='pitchrank-card'>
            <strong style='font-size:1.05rem;'>🏅 4. Leaderboard & Comparison</strong><br/>
            <p class='pitchrank-muted'>
            Dynamic rankings with podium view. Re-rank by any single criterion.
            Side-by-side team comparison. Export results as CSV.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/5_Leaderboard.py", label="View Leaderboard →", icon="🏅")

# Voice Assistant callout
st.divider()
st.markdown(
    """
    <div class='pitchrank-card' style='border-left: 4px solid #6366F1; background:#F5F3FF;'>
        <strong style='font-size:1.1rem; color:#4F46E5;'>🎙️ Voice Judge Assistant</strong><br/>
        <p class='pitchrank-muted'>
        Ask questions in English, Hindi, Marathi, or Hinglish. Rank teams by any criterion,
        compare two teams side-by-side, explore missing information guardrails, and get
        spoken answers via browser TTS.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.page_link("pages/6_Judge_Assistant.py", label="🎙️ Open Voice Judge Assistant", icon="🎙️")

st.divider()

# ---------------------------------------------------------------------------
# QUICK TEAMS OVERVIEW TABLE
# ---------------------------------------------------------------------------
st.markdown("## Teams Overview")

if not teams:
    st.info(
        "No teams loaded yet. Click **'🚀 Load Demo Hackathon (5 Teams)'** in the sidebar "
        "to get started instantly, or go to Team Submissions to add teams manually."
    )
else:
    import pandas as pd

    rows = []
    for team in teams:
        tid = team["team_id"]
        is_evaluated = tid in evaluations
        score_str = "—"
        if is_evaluated and criteria:
            ev = evaluations[tid]
            raw_scores = {
                c["name"]: ev.get("scores", {}).get(c["name"], {}).get("score", 0.0)
                for c in criteria
            }
            wscore = calculate_weighted_score(raw_scores, criteria)
            score_str = f"{wscore:.2f}/10"

        slides_info = team.get("slides_filename") or "—"
        audio_info = team.get("audio_filename") or "—"
        files_str = ""
        if team.get("slides_filename"):
            files_str += f"📑 {team['slides_filename']} "
        if team.get("audio_filename"):
            files_str += f"🎵 {team['audio_filename']}"
        if not files_str:
            files_str = "—"

        rows.append({
            "Team": team["team_name"],
            "Project Title": team["project_title"],
            "Domain": team["domain"],
            "Files": files_str,
            "Status": "✅ Evaluated" if is_evaluated else "⏳ Pending",
            "Weighted Score": score_str,
        })

    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

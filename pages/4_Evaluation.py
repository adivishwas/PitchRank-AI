"""
pages/4_Evaluation.py — AI Evaluation Engine
PitchRank AI • Voice-First AI Judge Assistant
"""

import streamlit as st

st.set_page_config(
    page_title="AI Evaluation — PitchRank AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

from frontend.styles import init_session_state, apply_styles, render_sidebar, calculate_weighted_score, recompute_rankings
from frontend.mock_services import evaluate_team

init_session_state()
apply_styles()
render_sidebar()

st.markdown("# 🤖 AI Evaluation")
st.markdown(
    "<p class='pitchrank-muted'>Run AI-powered evaluation on each team. "
    "Review criterion-by-criterion scores with slide and audio evidence. "
    "Apply judge overrides to adjust scores.</p>",
    unsafe_allow_html=True,
)

st.divider()

teams = st.session_state.teams
evaluations = st.session_state.evaluations
criteria = st.session_state.judge_profile.get("criteria", [])

if not teams:
    st.info(
        "No teams loaded yet. Click **'🚀 Load Demo Hackathon (5 Teams)'** in the sidebar "
        "to get started, or go to **Team Submissions** to register teams."
    )
    st.page_link("pages/3_Team_Submissions.py", label="→ Go to Team Submissions", icon="📂")
    st.stop()

# ---------------------------------------------------------------------------
# TOP BAR — Team Selector + Evaluate Buttons
# ---------------------------------------------------------------------------
team_names = [f"{i+1}. {t['team_name']} — {t['project_title']}" for i, t in enumerate(teams)]
team_ids = [t["team_id"] for t in teams]
team_map = {t["team_id"]: t for t in teams}

col_sel, col_eval, col_batch = st.columns([3, 2, 2])

with col_sel:
    selected_idx = st.selectbox(
        "Select Team to Evaluate",
        options=range(len(teams)),
        format_func=lambda i: team_names[i],
        key="eval_team_selector",
    )

selected_team = teams[selected_idx]
selected_tid = selected_team["team_id"]
is_evaluated = selected_tid in evaluations

with col_eval:
    st.markdown("<br/>", unsafe_allow_html=True)
    if st.button("🤖 Run AI Evaluation", type="primary", use_container_width=True):
        with st.spinner(f"Evaluating {selected_team['team_name']}..."):
            ev = evaluate_team(selected_team, st.session_state.judge_profile)
        st.session_state.evaluations[selected_tid] = ev
        # Update team status
        for t in st.session_state.teams:
            if t["team_id"] == selected_tid:
                t["status"] = "evaluated"
                break
        recompute_rankings()
        st.success(f"✅ {selected_team['team_name']} evaluated successfully!")
        st.rerun()

with col_batch:
    st.markdown("<br/>", unsafe_allow_html=True)
    pending_teams = [t for t in teams if t["team_id"] not in evaluations]
    if st.button(
        f"⚡ Evaluate All Pending ({len(pending_teams)})",
        use_container_width=True,
        disabled=len(pending_teams) == 0,
    ):
        with st.spinner(f"Evaluating {len(pending_teams)} pending teams..."):
            for t in pending_teams:
                ev = evaluate_team(t, st.session_state.judge_profile)
                st.session_state.evaluations[t["team_id"]] = ev
                for team_obj in st.session_state.teams:
                    if team_obj["team_id"] == t["team_id"]:
                        team_obj["status"] = "evaluated"
        recompute_rankings()
        st.success(f"✅ All {len(pending_teams)} pending teams evaluated!")
        st.rerun()

st.divider()

# ---------------------------------------------------------------------------
# EVALUATION REPORT
# ---------------------------------------------------------------------------
if not is_evaluated:
    st.markdown(
        f"""
        <div class='pitchrank-card' style='text-align:center; padding:2rem; background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>
            <span style='font-size:2.5rem;'>⏳</span><br/>
            <strong style='font-size:1.2rem; color:#0F172A !important;'>{selected_team['team_name']} has not been evaluated yet.</strong><br/>
            <span class='pitchrank-muted' style='color:#64748B;'>Click <strong>"🤖 Run AI Evaluation"</strong> above to generate an AI-powered report.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    ev = evaluations[selected_tid]

    # --- Compute weighted score ---
    raw_scores = {
        c["name"]: ev.get("scores", {}).get(c["name"], {}).get("score", 0.0)
        for c in criteria
    }
    # Apply any judge overrides stored in session state
    override_key = f"overrides_{selected_tid}"
    overrides = st.session_state.get(override_key, {})
    for crit_name, override_score in overrides.items():
        raw_scores[crit_name] = override_score

    wscore = calculate_weighted_score(raw_scores, criteria)
    pct = wscore * 10  # 0-100%

    # --- SCORE BANNER ---
    st.markdown(
        f"""
        <div class='score-banner'>
            <div style='font-size:0.9rem; opacity:0.85; margin-bottom:0.3rem;'>
                {selected_team['team_name']} — {selected_team['project_title']}
            </div>
            <div style='font-size:3rem; font-weight:700;'>{wscore:.2f} / 10</div>
            <div style='font-size:1.1rem; opacity:0.9;'>{pct:.1f}% Overall Weighted Score</div>
            <div style='font-size:0.85rem; margin-top:0.5rem; opacity:0.75;'>
                {'✅ Evaluated' if is_evaluated else '⏳ Pending'} &nbsp;|&nbsp;
                Domain: {selected_team.get('domain', '—')}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- IDEA SUMMARY ---
    st.markdown("### 💡 Idea Summary")
    col_sum1, col_sum2 = st.columns(2)
    with col_sum1:
        st.markdown(
            f"""
            <div class='pitchrank-card' style='background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>
                <strong style='color:#0F172A !important;'>🎯 Problem</strong><br/>
                <span style='color:#0F172A;'>{ev.get('problem', '—')}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            f"""
            <div class='pitchrank-card' style='background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>
                <strong style='color:#0F172A !important;'>💡 Proposed Solution</strong><br/>
                <span style='color:#0F172A;'>{ev.get('solution', '—')}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col_sum2:
        st.markdown(
            f"""
            <div class='pitchrank-card' style='background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>
                <strong style='color:#0F172A !important;'>📝 Summary</strong><br/>
                <span style='color:#0F172A;'>{ev.get('summary', '—')}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        tech_badges = "".join(
            f"<span class='pitchrank-badge'>{tech}</span>"
            for tech in ev.get("tech_stack", [])
        )
        st.markdown(
            f"<div class='pitchrank-card' style='background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'><strong style='color:#0F172A !important;'>🛠️ Tech Stack</strong><br/>{tech_badges}</div>",
            unsafe_allow_html=True,
        )

    st.divider()

    # --- CRITERION BREAKDOWN ---
    st.markdown("### 📊 Criterion-by-Criterion Breakdown")

    scores_data = ev.get("scores", {})
    for crit in criteria:
        crit_name = crit["name"]
        crit_weight = crit["weight"]
        crit_score_data = scores_data.get(crit_name, {})
        base_score = crit_score_data.get("score", 0.0)
        # Apply override if present
        display_score = overrides.get(crit_name, base_score)
        reason = crit_score_data.get("reason", "No reasoning provided.")
        evidence = crit_score_data.get("evidence", "No evidence cited.")

        score_color = "#16A34A" if display_score >= 7 else ("#D97706" if display_score >= 5 else "#DC2626")

        st.markdown(
            f"""
            <div class='pitchrank-card' style='background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>
                <div style='display:flex; justify-content:space-between; align-items:center;'>
                    <strong style='font-size:1.05rem; color:#0F172A !important;'>{crit_name}</strong>
                    <span style='font-size:1.4rem; font-weight:700; color:{score_color};'>
                        {display_score:.1f} / 10 &nbsp;
                        <span style='font-size:0.85rem; color:#6B7280;'>Weight: {crit_weight}%</span>
                    </span>
                </div>
                <p style='margin-top:0.5rem; color:#0F172A;'>{reason}</p>
                <div class='pitchrank-evidence' style='background:#EEF2FF; border-left:4px solid #4F46E5; color:#1E293B !important;'>📎 {evidence}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    # --- STRENGTHS & WEAKNESSES ---
    st.markdown("### 💪 Strengths & Weaknesses")
    col_sw1, col_sw2 = st.columns(2)

    with col_sw1:
        st.markdown("**✅ Strengths**")
        for s in ev.get("strengths", []):
            st.markdown(f"- {s}")

    with col_sw2:
        st.markdown("**⚠️ Weaknesses**")
        for w in ev.get("weaknesses", []):
            st.markdown(f"- {w}")

    st.divider()

    # --- MISSING INFO ---
    missing = ev.get("missing_info", [])
    if missing:
        st.markdown("### ⚠️ Missing Information / Unverified Gaps")
        st.markdown(
            "<div class='pitchrank-warning' style='background:#FFFBEB; border:1px solid #F59E0B; border-left:4px solid #D97706; padding:1rem 1.2rem; border-radius:8px; margin:0.8rem 0; color:#78350F !important;'>"
            "<strong style='color:#92400E !important; font-size:1.05rem;'>⚠️ The following information was NOT found in the team's slides or audio pitch. "
            "PitchRank AI does not invent missing details.</strong><br/>"
            + "".join(f"<div style='color:#78350F !important; margin-top:0.35rem;'>• {m}</div>" for m in missing)
            + "</div>",
            unsafe_allow_html=True,
        )
        st.divider()

    # --- HUMAN-IN-THE-LOOP OVERRIDE PANEL ---
    st.markdown("### 🧑‍⚖️ Human-in-the-Loop Judge Override Panel")
    st.markdown(
        "<p class='pitchrank-muted'>Adjust any criterion score based on your direct observation. "
        "Override scores are applied to the weighted calculation immediately.</p>",
        unsafe_allow_html=True,
    )

    with st.expander("⚙️ Adjust Scores (Judge Override)", expanded=True):
        new_overrides = {}
        for crit in criteria:
            crit_name = crit["name"]
            current_score = overrides.get(crit_name, scores_data.get(crit_name, {}).get("score", 5.0))
            new_overrides[crit_name] = st.slider(
                f"{crit_name} (AI Score: {scores_data.get(crit_name, {}).get('score', 0):.1f})",
                min_value=1.0,
                max_value=10.0,
                value=float(current_score),
                step=0.5,
                key=f"override_slider_{selected_tid}_{crit_name}",
            )

        judge_note = st.text_area(
            "🗒️ Judge Note",
            value=ev.get("judge_notes", ""),
            height=90,
            placeholder="Add your personal observation, rationale for override, or Q&A notes here...",
            key=f"judge_note_{selected_tid}",
        )

        if st.button("✅ Apply Judge Overrides", type="primary", key=f"apply_overrides_{selected_tid}"):
            st.session_state[override_key] = new_overrides
            # Persist judge notes into the evaluation
            st.session_state.evaluations[selected_tid]["judge_notes"] = judge_note
            # Update raw scores in evaluation for ranking computation
            for crit_name, new_score in new_overrides.items():
                if crit_name in st.session_state.evaluations[selected_tid]["scores"]:
                    st.session_state.evaluations[selected_tid]["scores"][crit_name]["score"] = new_score
            recompute_rankings()
            st.success("✅ Judge overrides applied. Leaderboard updated.")
            st.rerun()

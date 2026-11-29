"""
pages/5_Leaderboard.py — Dynamic Rankings & Team Comparison
PitchRank AI • Voice-First AI Judge Assistant
"""

import streamlit as st

st.set_page_config(
    page_title="Leaderboard — PitchRank AI",
    page_icon="🏅",
    layout="wide",
    initial_sidebar_state="expanded",
)

from frontend.styles import init_session_state, apply_styles, render_sidebar, calculate_weighted_score, recompute_rankings

init_session_state()
apply_styles()
render_sidebar()

st.markdown("# 🏅 Leaderboard & Team Comparison")
st.divider()

teams = st.session_state.teams
evaluations = st.session_state.evaluations
criteria = st.session_state.judge_profile.get("criteria", [])
rankings = st.session_state.rankings

# ---------------------------------------------------------------------------
# EMPTY STATE
# ---------------------------------------------------------------------------
if not evaluations:
    st.markdown(
        """
        <div class='pitchrank-card' style='text-align:center; padding:2.5rem; background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>
            <span style='font-size:3rem;'>🏅</span><br/>
            <strong style='font-size:1.3rem; color:#0F172A !important;'>No teams evaluated yet!</strong><br/>
            <p class='pitchrank-muted' style='color:#64748B;'>
            Evaluate teams first to see the leaderboard.<br/>
            Or click <strong>"🚀 Load Demo Hackathon (5 Teams)"</strong> in the sidebar for instant results.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/4_Evaluation.py", label="→ Go to AI Evaluation", icon="🤖")
    st.stop()

# Ensure rankings are fresh
recompute_rankings()
rankings = st.session_state.rankings

# ---------------------------------------------------------------------------
# RANKING CONTROLS
# ---------------------------------------------------------------------------
st.markdown("## 🎚️ Ranking Controls")

crit_names = [c["name"] for c in criteria]
rank_options = ["Overall Weighted Score"] + crit_names

rank_by = st.selectbox(
    "Rank teams by:",
    options=rank_options,
    key="leaderboard_rank_by",
)

# Build sorted list based on selection
def get_display_score(team_id: str, rank_mode: str) -> float:
    ev = evaluations.get(team_id, {})
    if rank_mode == "Overall Weighted Score":
        raw_scores = {
            c["name"]: ev.get("scores", {}).get(c["name"], {}).get("score", 0.0)
            for c in criteria
        }
        return calculate_weighted_score(raw_scores, criteria)
    else:
        return ev.get("scores", {}).get(rank_mode, {}).get("score", 0.0)

evaluated_teams = [t for t in teams if t["team_id"] in evaluations]
sorted_teams = sorted(
    evaluated_teams,
    key=lambda t: get_display_score(t["team_id"], rank_by),
    reverse=True,
)

st.divider()

# ---------------------------------------------------------------------------
# TOP 3 PODIUM
# ---------------------------------------------------------------------------
if sorted_teams:
    st.markdown("## 🥇 Podium")
    podium_classes = ["podium-gold", "podium-silver", "podium-bronze"]
    podium_emojis = ["🥇", "🥈", "🥉"]
    podium_labels = ["1st Place", "2nd Place", "3rd Place"]

    top3 = sorted_teams[:3]
    # Pad to 3 for display
    while len(top3) < 3:
        top3.append(None)

    # Display order: 2nd, 1st, 3rd (classic podium look)
    podium_order = [1, 0, 2]
    pod_cols = st.columns(3)
    for col_idx, rank_idx in enumerate(podium_order):
        with pod_cols[col_idx]:
            if rank_idx < len(top3) and top3[rank_idx] is not None:
                team = top3[rank_idx]
                score = get_display_score(team["team_id"], rank_by)
                ev = evaluations.get(team["team_id"], {})
                strengths = ev.get("strengths", [])
                highlight = strengths[0] if strengths else team.get("project_title", "")
                css_class = podium_classes[rank_idx]
                emoji = podium_emojis[rank_idx]
                label = podium_labels[rank_idx]

                st.markdown(
                    f"""
                    <div class='{css_class}'>
                        <div style='font-size:1.8rem; text-align:center;'>{emoji}</div>
                        <div style='text-align:center; font-size:0.8rem; color:#6B7280;'>{label}</div>
                        <strong style='font-size:1.05rem;'>{team['team_name']}</strong><br/>
                        <span class='pitchrank-muted'>{team['domain']}</span><br/>
                        <span style='font-size:1.5rem; font-weight:700;'>{score:.2f}/10</span><br/>
                        <span class='pitchrank-muted' style='font-size:0.82rem;'>✨ {highlight[:80]}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

st.divider()

# ---------------------------------------------------------------------------
# FULL RANKINGS TABLE
# ---------------------------------------------------------------------------
import pandas as pd

st.markdown(f"## 📋 Full Rankings — {rank_by}")

rows = []
for rank_idx, team in enumerate(sorted_teams):
    tid = team["team_id"]
    ev = evaluations.get(tid, {})
    display_score = get_display_score(tid, rank_by)
    overall = calculate_weighted_score(
        {c["name"]: ev.get("scores", {}).get(c["name"], {}).get("score", 0.0) for c in criteria},
        criteria,
    )
    row = {
        "Rank": rank_idx + 1,
        "Team": team["team_name"],
        "Project Title": team["project_title"],
        "Domain": team["domain"],
    }
    for c in criteria:
        row[c["name"]] = f"{ev.get('scores', {}).get(c['name'], {}).get('score', 0.0):.1f}"
    row["Weighted Score"] = f"{overall:.2f}/10"
    rows.append(row)

df = pd.DataFrame(rows)
st.dataframe(df, use_container_width=True, hide_index=True)

# ---------------------------------------------------------------------------
# BAR CHART
# ---------------------------------------------------------------------------
st.markdown(f"### 📊 Score Comparison — {rank_by}")

chart_data = {
    team["team_name"]: get_display_score(team["team_id"], rank_by)
    for team in sorted_teams
}

chart_df = pd.DataFrame.from_dict(
    {"Team": list(chart_data.keys()), "Score": list(chart_data.values())}
)
st.bar_chart(chart_df.set_index("Team"), y="Score", use_container_width=True)

# ---------------------------------------------------------------------------
# CSV EXPORT
# ---------------------------------------------------------------------------
st.divider()
csv_data = df.to_csv(index=False)
st.download_button(
    label="⬇️ Export Leaderboard (CSV)",
    data=csv_data,
    file_name="pitchrank_leaderboard.csv",
    mime="text/csv",
    use_container_width=True,
)

st.divider()

# ---------------------------------------------------------------------------
# SIDE-BY-SIDE TEAM COMPARISON
# ---------------------------------------------------------------------------
st.markdown("## 🆚 Side-by-Side Team Comparison")

eval_team_names = [f"{t['team_name']} ({t['domain']})" for t in evaluated_teams]
eval_team_ids = [t["team_id"] for t in evaluated_teams]

if len(evaluated_teams) < 2:
    st.info("Need at least 2 evaluated teams for comparison.")
else:
    col_cmp1, col_cmp2 = st.columns(2)
    with col_cmp1:
        team_a_idx = st.selectbox(
            "Team A",
            options=range(len(evaluated_teams)),
            format_func=lambda i: eval_team_names[i],
            key="compare_team_a",
        )
    with col_cmp2:
        default_b = 1 if team_a_idx == 0 else 0
        team_b_idx = st.selectbox(
            "Team B",
            options=range(len(evaluated_teams)),
            format_func=lambda i: eval_team_names[i],
            index=default_b,
            key="compare_team_b",
        )

    if team_a_idx == team_b_idx:
        st.warning("Please select two different teams to compare.")
    else:
        team_a = evaluated_teams[team_a_idx]
        team_b = evaluated_teams[team_b_idx]
        ev_a = evaluations[team_a["team_id"]]
        ev_b = evaluations[team_b["team_id"]]

        overall_a = calculate_weighted_score(
            {c["name"]: ev_a.get("scores", {}).get(c["name"], {}).get("score", 0.0) for c in criteria},
            criteria,
        )
        overall_b = calculate_weighted_score(
            {c["name"]: ev_b.get("scores", {}).get(c["name"], {}).get("score", 0.0) for c in criteria},
            criteria,
        )

        # Overall score header
        col_a_hdr, col_vs, col_b_hdr = st.columns([5, 1, 5])
        with col_a_hdr:
            delta_a = round(overall_a - overall_b, 2)
            st.metric(
                f"🅰️ {team_a['team_name']}",
                f"{overall_a:.2f}/10",
                delta=f"{delta_a:+.2f} vs {team_b['team_name']}" if delta_a != 0 else "Tied",
                delta_color="normal",
            )
        with col_vs:
            st.markdown(
                "<div style='text-align:center; font-size:1.5rem; padding-top:1rem;'>VS</div>",
                unsafe_allow_html=True,
            )
        with col_b_hdr:
            delta_b = round(overall_b - overall_a, 2)
            st.metric(
                f"🅱️ {team_b['team_name']}",
                f"{overall_b:.2f}/10",
                delta=f"{delta_b:+.2f} vs {team_a['team_name']}" if delta_b != 0 else "Tied",
                delta_color="normal",
            )

        st.divider()

        # Criterion-by-criterion comparison table
        st.markdown("#### 📊 Criterion Comparison")
        crit_rows = []
        for c in criteria:
            cname = c["name"]
            sa = ev_a.get("scores", {}).get(cname, {}).get("score", 0.0)
            sb = ev_b.get("scores", {}).get(cname, {}).get("score", 0.0)
            advantage = team_a["team_name"] if sa > sb else (team_b["team_name"] if sb > sa else "Tied")
            crit_rows.append({
                "Criterion": cname,
                "Weight": f"{c['weight']}%",
                team_a["team_name"]: f"{sa:.1f}",
                team_b["team_name"]: f"{sb:.1f}",
                "Advantage": advantage,
            })
        st.dataframe(pd.DataFrame(crit_rows), use_container_width=True, hide_index=True)

        # Detail cards
        st.divider()
        col_detail_a, col_detail_b = st.columns(2)

        def render_team_card(col, team, ev, label):
            with col:
                st.markdown(f"#### {label} {team['team_name']}")
                tech_badges = "".join(
                    f"<span class='pitchrank-badge'>{t}</span>"
                    for t in ev.get("tech_stack", [])
                )
                st.markdown(
                    f"<div class='pitchrank-card' style='background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>"
                    f"<strong style='color:#0F172A !important;'>Domain:</strong> {team['domain']}<br/>"
                    f"<strong style='color:#0F172A !important;'>Tech Stack:</strong><br/>{tech_badges}"
                    f"</div>",
                    unsafe_allow_html=True,
                )
                st.markdown("**✅ Strengths:**")
                for s in ev.get("strengths", [])[:3]:
                    st.markdown(f"- {s}")
                st.markdown("**⚠️ Weaknesses:**")
                for w in ev.get("weaknesses", [])[:3]:
                    st.markdown(f"- {w}")
                missing = ev.get("missing_info", [])
                if missing:
                    st.markdown("**🔍 Missing Info:**")
                    for m in missing[:2]:
                        st.markdown(
                            f"<div class='pitchrank-warning' style='margin:0.3rem 0; background:#FFFBEB; border:1px solid #F59E0B; border-left:4px solid #D97706; color:#78350F !important; padding:0.5rem 0.8rem; border-radius:6px;'>⚠️ {m}</div>",
                            unsafe_allow_html=True,
                        )

        render_team_card(col_detail_a, team_a, ev_a, "🅰️")
        render_team_card(col_detail_b, team_b, ev_b, "🅱️")

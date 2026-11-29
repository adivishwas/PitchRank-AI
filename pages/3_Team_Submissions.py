"""
pages/3_Team_Submissions.py — Team Submissions Manager
PitchRank AI • Voice-First AI Judge Assistant
"""

import streamlit as st
import uuid

st.set_page_config(
    page_title="Team Submissions — PitchRank AI",
    page_icon="📂",
    layout="wide",
    initial_sidebar_state="expanded",
)

from frontend.styles import init_session_state, apply_styles, render_sidebar

init_session_state()
apply_styles()
render_sidebar()


# ---------------------------------------------------------------------------
# WIDGET ON_CLICK CALLBACKS
# ---------------------------------------------------------------------------
def _delete_team(tid: str) -> None:
    st.session_state.teams = [t for t in st.session_state.teams if t["team_id"] != tid]
    if tid in st.session_state.evaluations:
        del st.session_state.evaluations[tid]
    st.session_state.rankings = [r for r in st.session_state.rankings if r["team_id"] != tid]


st.markdown("# 📂 Team Submissions")
st.markdown(
    "<p class='pitchrank-muted'>Register hackathon teams, upload presentation materials, "
    "and add Wispr Flow-transcribed judge notes.</p>",
    unsafe_allow_html=True,
)

st.divider()

tab_add, tab_manage = st.tabs(["➕ Add New Team Submission", "📋 Manage Submitted Teams"])

# ---------------------------------------------------------------------------
# TAB 1 — ADD NEW TEAM
# ---------------------------------------------------------------------------
with tab_add:
    st.markdown("### Register a New Team")

    col_t1, col_t2 = st.columns(2)
    with col_t1:
        team_name_input = st.text_input(
            "Team Name *",
            placeholder="e.g., KrishiSense",
            key="new_team_name",
        )
        project_title_input = st.text_input(
            "Project Title *",
            placeholder="e.g., Smart IoT Soil Sensor for Maharashtra Farms",
            key="new_project_title",
        )

    with col_t2:
        domain_options = [
            "AgriTech / IoT",
            "HealthTech / AI",
            "FinTech / Voice AI",
            "EdTech / AI",
            "CivicTech / Computer Vision",
            "ClimaTech",
            "EduTech",
            "Other",
        ]
        domain_input = st.selectbox(
            "Domain *",
            options=domain_options,
            key="new_team_domain",
        )
        members_input = st.text_input(
            "Team Members (comma-separated)",
            placeholder="e.g., Rahul Patil, Sneha More, Vishal Jadhav",
            key="new_team_members",
        )

    st.markdown("#### 📁 Upload Presentation Materials")
    st.markdown(
        "<p class='pitchrank-muted'>Files are stored as metadata only (UI demo). "
        "Actual file parsing happens in the AI backend (Stage 7 integration).</p>",
        unsafe_allow_html=True,
    )

    col_f1, col_f2 = st.columns(2)
    with col_f1:
        slides_file = st.file_uploader(
            "📑 PPT / PDF Presentation",
            type=["ppt", "pptx", "pdf"],
            key="new_slides_upload",
            help="Upload the team's slide deck. Accepted formats: PPT, PPTX, PDF.",
        )

    with col_f2:
        audio_file = st.file_uploader(
            "🎵 Recorded Pitch Audio",
            type=["mp3", "wav", "m4a", "ogg"],
            key="new_audio_upload",
            help="Upload the team's pitch audio recording.",
        )

    st.markdown("#### 🎙️ Wispr Flow Presentation Transcript / Judge Notes")
    st.info(
        "💡 **Wispr Flow Tip:** Click inside the text area below and use your Wispr Flow hotkey "
        "to dictate live notes during the presentation, or paste a Wispr Notetaker transcript. "
        "Review and correct any misheard technical terms (team names, tech stack, model names) "
        "before submitting."
    )
    transcript_input = st.text_area(
        "Transcript or Judge Notes",
        height=180,
        placeholder=(
            "Paste Wispr Notetaker transcript here, or dictate live notes via Wispr Flow...\n\n"
            "Example: 'Team presented a soil moisture sensor using ESP32 and LoRa. "
            "Tested on 12 farms in Nashik. Water savings of 38 percent demonstrated...'"
        ),
        key="new_transcript",
    )

    st.markdown("---")

    if st.button("✅ Submit Team", type="primary", use_container_width=True):
        if not team_name_input.strip():
            st.error("⚠️ Team Name is required.")
        elif not project_title_input.strip():
            st.error("⚠️ Project Title is required.")
        else:
            # Build team dict
            team_id = team_name_input.strip().lower().replace(" ", "_") + "_" + str(uuid.uuid4())[:6]
            members_list = [m.strip() for m in members_input.split(",") if m.strip()]

            new_team = {
                "team_id": team_id,
                "team_name": team_name_input.strip(),
                "project_title": project_title_input.strip(),
                "domain": domain_input,
                "members": members_list,
                "slides_filename": slides_file.name if slides_file else None,
                "slides_size_kb": round(slides_file.size / 1024) if slides_file else None,
                "audio_filename": audio_file.name if audio_file else None,
                "audio_size_kb": round(audio_file.size / 1024) if audio_file else None,
                "transcript": transcript_input.strip(),
                "slide_summary": "",
                "status": "pending",
            }

            st.session_state.teams.append(new_team)
            st.success(
                f"✅ **{team_name_input.strip()}** has been registered successfully! "
                f"Go to the **AI Evaluation** page to evaluate this team."
            )
            st.balloons()

# ---------------------------------------------------------------------------
# TAB 2 — MANAGE SUBMITTED TEAMS
# ---------------------------------------------------------------------------
with tab_manage:
    st.markdown("### Submitted Teams")

    teams = st.session_state.teams
    evaluations = st.session_state.evaluations

    if not teams:
        st.info(
            "No teams registered yet. "
            "Use the **'➕ Add New Team Submission'** tab above, or click "
            "**'🚀 Load Demo Hackathon (5 Teams)'** in the sidebar."
        )
    else:
        # Track indices to delete (collect then delete to avoid index shift issues)
        delete_id = None

        for i, team in enumerate(teams):
            tid = team["team_id"]
            is_evaluated = tid in evaluations
            status_badge = "✅ Evaluated" if is_evaluated else "⏳ Pending"

            with st.expander(
                f"**{i+1}. {team['team_name']}** — {team['project_title']} | {status_badge}",
                expanded=False,
            ):
                col_meta, col_actions = st.columns([3, 1])

                with col_meta:
                    st.markdown(f"**Domain:** {team.get('domain', '—')}")
                    members_str = ", ".join(team.get("members", [])) or "—"
                    st.markdown(f"**Team Members:** {members_str}")

                    # Files
                    if team.get("slides_filename"):
                        kb = team.get("slides_size_kb", "?")
                        st.markdown(f"📑 **Slides:** `{team['slides_filename']}` ({kb} KB)")
                    else:
                        st.markdown("📑 **Slides:** Not uploaded")

                    if team.get("audio_filename"):
                        kb = team.get("audio_size_kb", "?")
                        st.markdown(f"🎵 **Audio:** `{team['audio_filename']}` ({kb} KB)")
                    else:
                        st.markdown("🎵 **Audio:** Not uploaded")

                with col_actions:
                    st.markdown(f"**Status:** {status_badge}")
                    st.button("🗑️ Delete Team", key=f"del_team_{tid}", on_click=_delete_team, args=(tid,))

                # Editable transcript
                st.markdown("#### 🎙️ Presentation Transcript / Judge Notes")
                st.caption(
                    "Edit to fix misheard technical terms or accent errors from Wispr Flow dictation. "
                    "Click **Save Transcript Edits** to persist changes."
                )
                edited_transcript = st.text_area(
                    "Transcript",
                    value=team.get("transcript", ""),
                    height=150,
                    key=f"transcript_{tid}",
                    label_visibility="collapsed",
                )

                if st.button("💾 Save Transcript Edits", key=f"save_transcript_{tid}"):
                    # Update in place
                    for t in st.session_state.teams:
                        if t["team_id"] == tid:
                            t["transcript"] = edited_transcript
                            break
                    st.success("✅ Transcript updated.")
                    st.rerun()

        st.divider()
        st.markdown(f"**Total Teams Registered:** {len(teams)} &nbsp;|&nbsp; **Evaluated:** {len(evaluations)}")

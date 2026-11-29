"""
pages/6_Judge_Assistant.py — Voice Judge Assistant
PitchRank AI • Voice-First AI Judge Assistant

Supports English, Hindi, Marathi, and Hinglish queries via Wispr Flow dictation.
"""

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Voice Judge Assistant — PitchRank AI",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

from frontend.styles import init_session_state, apply_styles, render_sidebar, calculate_weighted_score
from frontend.mock_services import answer_judge_query

init_session_state()
apply_styles()
render_sidebar()

if "assistant_query_input" not in st.session_state:
    st.session_state["assistant_query_input"] = ""


# ---------------------------------------------------------------------------
# WIDGET ON_CLICK CALLBACKS
# ---------------------------------------------------------------------------
def _clear_query() -> None:
    st.session_state["assistant_query_input"] = ""


def _set_query(query: str) -> None:
    st.session_state["assistant_query_input"] = query


def _clear_chat_history() -> None:
    st.session_state.chat_history = []


st.markdown("# 🎙️ Voice Judge Assistant")
st.markdown(
    "<p class='pitchrank-muted'>"
    "Ask questions about teams in <strong>English, Hindi, Marathi, or Hinglish</strong>. "
    "Use Wispr Flow to dictate your query, review it, then click <strong>Ask PitchRank AI</strong>."
    "</p>",
    unsafe_allow_html=True,
)

st.divider()

# ---------------------------------------------------------------------------
# TTS TOGGLE
# ---------------------------------------------------------------------------
col_tts, col_stop = st.columns([3, 1])
with col_tts:
    tts_enabled = st.toggle(
        "🔊 Spoken AI Answers (Browser TTS)",
        value=st.session_state.tts_enabled,
        help="When enabled, PitchRank AI will read answers aloud using your browser's text-to-speech. "
             "Toggle off if your browser doesn't support TTS or if you prefer silent mode.",
    )
    st.session_state.tts_enabled = tts_enabled

with col_stop:
    if st.button("⏹️ Stop Speaking", use_container_width=True):
        components.html(
            """
            <script>
            if (window.speechSynthesis) {
                window.speechSynthesis.cancel();
            }
            </script>
            """,
            height=0,
        )

st.divider()

# ---------------------------------------------------------------------------
# QUICK VOICE COMMAND CHIPS
# ---------------------------------------------------------------------------
st.markdown("### ⚡ Quick Commands")
st.markdown(
    "<p class='pitchrank-muted'>Click a chip to instantly run a common judge query:</p>",
    unsafe_allow_html=True,
)

quick_commands = [
    "Rank all teams based only on innovation",
    "Compare Team 1 and Team 2",
    "Explain the idea presented by Team 5",
    "What are the weaknesses of Team 3?",
    "Which team has the most practical solution?",
    "What is Team 3's revenue model?",
]

# Display chips in rows of 3
chip_cols_row1 = st.columns(3)
chip_cols_row2 = st.columns(3)
chip_all_cols = chip_cols_row1 + chip_cols_row2

for idx, (cmd, col) in enumerate(zip(quick_commands, chip_all_cols)):
    with col:
        st.button(
            cmd,
            key=f"chip_{idx}",
            on_click=_set_query,
            args=(cmd,),
            use_container_width=True,
        )

st.divider()

# ---------------------------------------------------------------------------
# WISPR FLOW QUERY AREA
# ---------------------------------------------------------------------------
st.markdown("### 🎙️ Ask PitchRank AI")
st.markdown(
    """
    <div class='pitchrank-card' style='background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>
        <strong style='color:#0F172A !important;'>How to use Wispr Flow here:</strong><br/>
        <span class='pitchrank-muted' style='color:#64748B;'>
        1. Click inside the text area below.<br/>
        2. Press your Wispr Flow global hotkey to start dictating in <strong>English, Hindi, Marathi, or Hinglish</strong>.<br/>
        3. Review and edit the transcribed text (fix any misheard team names or numbers).<br/>
        4. Click <strong>"Ask PitchRank AI"</strong> to submit.
        </span>
    </div>
    """,
    unsafe_allow_html=True,
)

query_input = st.text_area(
    "🎙️ Speak your question with Wispr Flow (or type & edit below)",
    height=110,
    placeholder=(
        "Examples:\n"
        "• 'Rank all teams based only on innovation'\n"
        "• 'Compare Team 2 and Team 4'\n"
        "• 'Innovation ke basis pe rank karo'\n"
        "• 'KrishiSense aur MedMitra compare karo'\n"
        "• 'What are the weaknesses of Team 3?'"
    ),
    key="assistant_query_input",
    help="Supports English, Hindi, Marathi, and Hinglish. Review before submitting.",
)

col_ask, col_clear = st.columns([3, 1])
with col_ask:
    ask_clicked = st.button("💬 Ask PitchRank AI", type="primary", use_container_width=True)
with col_clear:
    st.button("🗑️ Clear Input", on_click=_clear_query, use_container_width=True)

# ---------------------------------------------------------------------------
# PROCESS QUERY
# ---------------------------------------------------------------------------
if ask_clicked and query_input.strip():
    teams = st.session_state.teams
    evaluations = st.session_state.evaluations
    judge_profile = st.session_state.judge_profile

    with st.spinner("PitchRank AI is thinking..."):
        response = answer_judge_query(
            query=query_input.strip(),
            teams=teams,
            evaluations=evaluations,
            judge_profile=judge_profile,
        )

    # Add to chat history
    st.session_state.chat_history.append({
        "query": query_input.strip(),
        "response": response,
    })

    # TTS — speak the answer aloud
    if st.session_state.tts_enabled:
        spoken = response.get("spoken_answer", "")
        # Escape for JS string
        safe_spoken = spoken.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
        components.html(
            f"""
            <script>
            (function() {{
                if (!window.speechSynthesis) return;
                window.speechSynthesis.cancel();
                var utterance = new SpeechSynthesisUtterance("{safe_spoken}");
                utterance.lang = 'en-IN';
                utterance.rate = 0.95;
                utterance.pitch = 1.0;
                window.speechSynthesis.speak(utterance);
            }})();
            </script>
            """,
            height=0,
        )

elif ask_clicked and not query_input.strip():
    st.warning("⚠️ Please enter a question before clicking Ask.")

st.divider()

# ---------------------------------------------------------------------------
# CONVERSATION HISTORY
# ---------------------------------------------------------------------------
st.markdown("### 💬 Conversation History")

if not st.session_state.chat_history:
    st.markdown(
        "<div class='pitchrank-card' style='text-align:center; padding:1.5rem; background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>"
        "<span style='font-size:2rem;'>💬</span><br/>"
        "<span class='pitchrank-muted' style='color:#64748B;'>No questions asked yet. Use a Quick Command chip above "
        "or dictate your question using Wispr Flow.</span>"
        "</div>",
        unsafe_allow_html=True,
    )
else:
    # Show newest first
    for i, entry in enumerate(reversed(st.session_state.chat_history)):
        q = entry["query"]
        resp = entry["response"]
        ui_action = resp.get("ui_action", "none")
        action_data = resp.get("action_data", {})
        detailed = resp.get("detailed_answer", "")

        # User message
        with st.chat_message("user"):
            st.markdown(f"**{q}**")

        # Assistant message
        with st.chat_message("assistant"):
            # Render based on ui_action
            if ui_action == "clarify":
                st.info(detailed)

            elif ui_action == "missing_info":
                st.markdown(
                    f"<div class='pitchrank-warning' style='background:#FFFBEB; border:1px solid #F59E0B; border-left:4px solid #D97706; padding:1rem 1.2rem; border-radius:8px; margin:0.8rem 0; color:#78350F !important;'>"
                    f"<strong style='color:#92400E !important; font-size:1.05rem;'>⚠️ Missing Information / Unverified Gaps:</strong><br/>"
                    f"<div style='color:#78350F !important; margin-top:0.35rem;'>{detailed}</div>"
                    f"</div>",
                    unsafe_allow_html=True,
                )

            elif ui_action == "rerank":
                st.markdown(detailed)
                # Render the reranked table
                rows = action_data.get("rows", [])
                if rows:
                    import pandas as pd
                    st.markdown("**📊 Dynamic Ranking Table:**")
                    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

            elif ui_action == "compare":
                st.markdown(detailed)
                # Render criterion comparison
                crit_comp = action_data.get("crit_comparison", [])
                if crit_comp:
                    import pandas as pd
                    st.markdown("**📊 Criterion Comparison:**")
                    st.dataframe(pd.DataFrame(crit_comp), use_container_width=True, hide_index=True)

                # Side-by-side detail cards
                t1 = action_data.get("team1")
                t2 = action_data.get("team2")
                ev1 = action_data.get("eval1", {})
                ev2 = action_data.get("eval2", {})
                o1 = action_data.get("overall_1", 0)
                o2 = action_data.get("overall_2", 0)

                if t1 and t2:
                    cmp_col_a, cmp_col_b = st.columns(2)
                    with cmp_col_a:
                        st.markdown(f"**🅰️ {t1['team_name']}** — {o1:.2f}/10")
                        for s in ev1.get("strengths", [])[:2]:
                            st.markdown(f"✅ {s}")
                        for w in ev1.get("weaknesses", [])[:2]:
                            st.markdown(f"⚠️ {w}")
                    with cmp_col_b:
                        st.markdown(f"**🅱️ {t2['team_name']}** — {o2:.2f}/10")
                        for s in ev2.get("strengths", [])[:2]:
                            st.markdown(f"✅ {s}")
                        for w in ev2.get("weaknesses", [])[:2]:
                            st.markdown(f"⚠️ {w}")

            else:
                # Default — markdown render
                st.markdown(detailed)

        # Separator between exchanges (except the last)
        if i < len(st.session_state.chat_history) - 1:
            st.divider()

    # Clear history button
    st.divider()
    st.button("🗑️ Clear Conversation History", on_click=_clear_chat_history, use_container_width=True)

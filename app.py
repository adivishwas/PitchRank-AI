"""
app.py — PitchRank AI Landing Page
Voice-First AI Judge Assistant • Powered by Wispr Flow
"""

import streamlit as st

# MUST be first Streamlit command
st.set_page_config(
    page_title="PitchRank AI — Voice-First AI Judge Assistant",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="expanded",
)

from frontend.styles import init_session_state, apply_styles, render_sidebar

init_session_state()
apply_styles()
render_sidebar()

# ---------------------------------------------------------------------------
# HERO SECTION
# ---------------------------------------------------------------------------
col_hero, col_logo = st.columns([3, 1])
with col_hero:
    st.markdown("# 🏆 PitchRank AI")
    st.markdown(
        "### Voice-First AI Judge Assistant — Powered by Wispr Flow",
    )
    st.markdown(
        "<p class='pitchrank-muted'>"
        "Evaluate hackathon teams faster, smarter, and more fairly. "
        "Dictate your requirements, ask questions in English, Hindi, Marathi, or Hinglish — "
        "PitchRank AI handles the rest."
        "</p>",
        unsafe_allow_html=True,
    )

with col_logo:
    st.markdown(
        """
        <div style='text-align:center; padding:1rem;'>
            <span style='font-size:4rem;'>🎙️</span><br/>
            <span style='font-size:0.8rem; color:#6366F1; font-weight:600;'>
            Wispr Flow Powered
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()

# ---------------------------------------------------------------------------
# 4-STEP JUDGING FLOW
# ---------------------------------------------------------------------------
st.markdown("## How It Works — 4 Simple Steps")

s1, s2, s3, s4 = st.columns(4)

with s1:
    st.markdown(
        """
        <div class='pitchrank-card' style='text-align:center;'>
            <div style='font-size:2rem;'>⚙️</div>
            <strong>Step 1</strong><br/>
            <span style='font-size:1rem; font-weight:600;'>Set Requirements</span><br/>
            <span class='pitchrank-muted'>Dictate your judging criteria via Wispr Flow in any Indian language.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s2:
    st.markdown(
        """
        <div class='pitchrank-card' style='text-align:center;'>
            <div style='font-size:2rem;'>📂</div>
            <strong>Step 2</strong><br/>
            <span style='font-size:1rem; font-weight:600;'>Load Teams</span><br/>
            <span class='pitchrank-muted'>Upload slide decks, audio pitches, and Wispr-transcribed notes.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s3:
    st.markdown(
        """
        <div class='pitchrank-card' style='text-align:center;'>
            <div style='font-size:2rem;'>🤖</div>
            <strong>Step 3</strong><br/>
            <span style='font-size:1rem; font-weight:600;'>AI Evaluation</span><br/>
            <span class='pitchrank-muted'>AI scores each team with slide &amp; audio evidence. You can override any score.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s4:
    st.markdown(
        """
        <div class='pitchrank-card' style='text-align:center;'>
            <div style='font-size:2rem;'>🎙️</div>
            <strong>Step 4</strong><br/>
            <span style='font-size:1rem; font-weight:600;'>Ask Anything</span><br/>
            <span class='pitchrank-muted'>Voice-query the AI Judge Assistant in English, Hindi, Marathi, or Hinglish.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()

# ---------------------------------------------------------------------------
# QUICK START OPTIONS
# ---------------------------------------------------------------------------
st.markdown("## Get Started")

qs_col1, qs_col2 = st.columns(2)

with qs_col1:
    st.markdown(
        """
        <div class='pitchrank-card'>
            <strong style='font-size:1.1rem;'>🚀 Demo Mode (Recommended)</strong><br/>
            <span class='pitchrank-muted'>
            Click <strong>"🚀 Load Demo Hackathon (5 Teams)"</strong> in the sidebar to instantly
            load 5 realistic Indian hackathon teams (AgriTech, HealthTech, FinTech, EdTech, CivicTech)
            with 3 pre-evaluated and 2 pending for live demo.
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/1_Dashboard.py", label="📊 Open Dashboard", icon="📊")

with qs_col2:
    st.markdown(
        """
        <div class='pitchrank-card'>
            <strong style='font-size:1.1rem;'>🎙️ Try the Voice Assistant</strong><br/>
            <span class='pitchrank-muted'>
            After loading demo teams, go to the Voice Judge Assistant to ask questions
            like <em>"Rank teams by innovation"</em> or <em>"Compare Team 1 and Team 2"</em>
            in English, Hindi, or Hinglish.
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/6_Judge_Assistant.py", label="🎙️ Open Voice Judge Assistant", icon="🎙️")

st.divider()

# ---------------------------------------------------------------------------
# FOOTER INFO
# ---------------------------------------------------------------------------
st.markdown(
    "<div class='pitchrank-muted' style='text-align:center; margin-top:1rem;'>"
    "PitchRank AI • Built for the Wispr Flow Hackathon India 2026 • "
    "Frontend: Streamlit • AI Backend: Gemini API (Stage 7 integration) • "
    "Voice: Wispr Flow system-wide dictation"
    "</div>",
    unsafe_allow_html=True,
)

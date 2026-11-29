"""
pages/2_Judge_Requirements.py — Judge Requirements Configuration
PitchRank AI • Voice-First AI Judge Assistant
"""

import streamlit as st

st.set_page_config(
    page_title="Judge Requirements — PitchRank AI",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

from frontend.styles import init_session_state, apply_styles, render_sidebar, recompute_rankings
from frontend.mock_services import parse_judge_requirements

init_session_state()
apply_styles()
render_sidebar()

if "judge_dictation_area" not in st.session_state:
    st.session_state["judge_dictation_area"] = ""

sample_dictation = (
    "We are conducting a college innovation hackathon focused on AI, IoT, and social impact solutions for India. "
    "Teams must present a working prototype with real-world validation. "
    "I prefer teams that have tested their solution with real users. "
    "Important keywords are innovation, scalable, social impact, india. "
    "The evaluation criteria should be: Innovation 25 percent, Problem Relevance 20 percent, "
    "Feasibility 20 percent, Technical Approach 20 percent, Real-World Impact 15 percent."
)


# ---------------------------------------------------------------------------
# WIDGET ON_CLICK CALLBACKS
# ---------------------------------------------------------------------------
def _fill_sample_dictation() -> None:
    st.session_state["judge_dictation_area"] = sample_dictation


def _clear_dictation() -> None:
    st.session_state["judge_dictation_area"] = ""


def _delete_criterion(idx: int) -> None:
    if "edit_criteria" in st.session_state and 0 <= idx < len(st.session_state.edit_criteria):
        st.session_state.edit_criteria = [
            c for j, c in enumerate(st.session_state.edit_criteria) if j != idx
        ]


st.markdown("# ⚙️ Judge Requirements")
st.markdown(
    "<p class='pitchrank-muted'>Configure your judging criteria, evaluation weights, "
    "and competition context. Use Wispr Flow to dictate requirements hands-free.</p>",
    unsafe_allow_html=True,
)

st.divider()

# ---------------------------------------------------------------------------
# SECTION A — WISPR FLOW DICTATION
# ---------------------------------------------------------------------------
st.markdown("## 🎙️ Section A — Voice Dictation (Wispr Flow)")

st.markdown(
    """
    <div class='pitchrank-card' style='background:#FFFFFF; border:1px solid #E2E8F0; color:#0F172A !important;'>
        <strong style='color:#0F172A !important;'>How to use Wispr Flow here:</strong><br/>
        <span class='pitchrank-muted' style='color:#64748B;'>
        1. Click inside the text area below.<br/>
        2. Press your Wispr Flow global hotkey (default: <strong>Right Shift</strong>) to start dictating.<br/>
        3. Speak your requirements in <strong>English, Hindi, Marathi, or Hinglish</strong>.<br/>
        4. Review and edit the transcribed text.<br/>
        5. Click <strong>"✨ Generate Profile from Voice"</strong> to auto-fill the form below.
        </span>
    </div>
    """,
    unsafe_allow_html=True,
)

col_dictation, col_btn = st.columns([4, 1])
with col_dictation:
    raw_dictation = st.text_area(
        "🎙️ Dictate or type your requirements here",
        height=140,
        placeholder=(
            "Example: 'Teams must demonstrate a working prototype. "
            "Innovation ke liye 25 marks hone chahiye. "
            "Preferred: real-world pilot data ...'"
        ),
        help="Click inside and use your Wispr Flow hotkey to dictate. You can review and edit before generating.",
        key="judge_dictation_area",
    )

with col_btn:
    st.markdown("<br/>", unsafe_allow_html=True)
    st.button("📝 Fill Sample\nHinglish Dictation", on_click=_fill_sample_dictation, use_container_width=True)

col_gen, col_clear = st.columns([2, 1])
with col_gen:
    if st.button("✨ Generate Profile from Voice", type="primary", use_container_width=True):
        if not raw_dictation or len(raw_dictation.strip()) < 10:
            st.error(
                "⚠️ Your dictation seems empty or too short. "
                "Please dictate or type your requirements first."
            )
        else:
            with st.spinner("Parsing your requirements..."):
                result = parse_judge_requirements(raw_dictation)
            if "error" in result:
                st.error(f"❌ {result['error']}")
            else:
                # Store parsed profile
                st.session_state["_parsed_profile"] = result
                st.success(
                    "✅ Profile generated from your dictation! "
                    "Review and adjust the fields below, then click **'💾 Save Requirements'**."
                )

with col_clear:
    st.button("🗑️ Clear Dictation", on_click=_clear_dictation, use_container_width=True)

st.divider()

# ---------------------------------------------------------------------------
# SECTION B — STRUCTURED FORM (pre-filled from parsed profile or session state)
# ---------------------------------------------------------------------------
st.markdown("## 📋 Section B — Competition & Requirements")

# Pull from parsed profile if available, else from session state
_parsed = st.session_state.get("_parsed_profile", {})
comp = st.session_state.competition
jp = st.session_state.judge_profile

col_b1, col_b2 = st.columns(2)

with col_b1:
    new_comp_name = st.text_input(
        "Competition Name",
        value=_parsed.get("competition_name", comp.get("name", "")),
        key="req_comp_name",
    )
    new_domain = st.text_input(
        "Domain",
        value=_parsed.get("domain", comp.get("domain", "")),
        key="req_domain",
    )

with col_b2:
    new_sub_domain = st.text_input(
        "Sub-domain",
        value=_parsed.get("sub_domain", comp.get("sub_domain", "")),
        key="req_sub_domain",
    )
    new_keywords = st.text_input(
        "Keywords (comma-separated)",
        value=", ".join(_parsed.get("keywords", jp.get("keywords", []))),
        key="req_keywords",
    )

new_problem = st.text_area(
    "Problem Statement",
    value=_parsed.get("problem_statement", comp.get("problem_statement", "")),
    height=100,
    key="req_problem",
)

col_b3, col_b4 = st.columns(2)

with col_b3:
    mandatory_default = "\n".join(
        _parsed.get("mandatory_requirements", jp.get("mandatory_requirements", []))
    )
    new_mandatory = st.text_area(
        "Mandatory Requirements (one per line)",
        value=mandatory_default,
        height=130,
        key="req_mandatory",
        help="These are non-negotiable criteria. Teams not meeting these may be disqualified.",
    )

with col_b4:
    preferred_default = "\n".join(
        _parsed.get("preferred_requirements", jp.get("preferred_requirements", []))
    )
    new_preferred = st.text_area(
        "Preferred Requirements (one per line)",
        value=preferred_default,
        height=130,
        key="req_preferred",
        help="Nice-to-have criteria that strengthen a team's submission.",
    )

st.divider()

# ---------------------------------------------------------------------------
# SECTION C — CRITERIA & WEIGHTS
# ---------------------------------------------------------------------------
st.markdown("## ⚖️ Section C — Evaluation Criteria & Weights")

# Get current criteria
current_criteria = jp.get("criteria", [
    {"name": "Innovation", "weight": 25},
    {"name": "Problem Relevance", "weight": 20},
    {"name": "Feasibility", "weight": 20},
    {"name": "Technical Approach", "weight": 20},
    {"name": "Real-World Impact", "weight": 15},
])

# If parsed profile has criteria, use them (merge intelligently)
if _parsed.get("criteria"):
    parsed_criteria_names = {c["name"] for c in _parsed["criteria"]}
    current_names = {c["name"] for c in current_criteria}
    if parsed_criteria_names != current_names:
        current_criteria = _parsed["criteria"]

# Initialise criteria list in session state for editing
if "edit_criteria" not in st.session_state:
    st.session_state.edit_criteria = [dict(c) for c in current_criteria]

edit_criteria = st.session_state.edit_criteria

# Display editable criteria
st.markdown("**Adjust weights for each evaluation criterion:**")

updated_criteria = []
for i, crit in enumerate(edit_criteria):
    col_name, col_weight, col_del = st.columns([3, 2, 1])
    with col_name:
        new_name = st.text_input(
            f"Criterion {i+1} Name",
            value=crit["name"],
            key=f"crit_name_{i}",
            label_visibility="collapsed",
        )
    with col_weight:
        new_weight = st.number_input(
            f"Weight {i+1}",
            min_value=0,
            max_value=100,
            value=int(crit["weight"]),
            step=5,
            key=f"crit_weight_{i}",
            label_visibility="collapsed",
        )
    with col_del:
        st.button("🗑️", key=f"del_crit_{i}", on_click=_delete_criterion, args=(i,), help=f"Remove {crit['name']}")
    updated_criteria.append({"name": new_name, "weight": new_weight})

# Total weight indicator
total_weight = sum(c["weight"] for c in updated_criteria)
weight_color = "#16A34A" if total_weight == 100 else "#DC2626"
st.markdown(
    f"<strong>Total Weight: <span style='color:{weight_color};'>{total_weight}%</span></strong>"
    + (" ✅" if total_weight == 100 else " ⚠️ Must equal 100%"),
    unsafe_allow_html=True,
)

col_add, col_norm = st.columns(2)

with col_add:
    with st.expander("➕ Add Custom Criterion"):
        new_crit_name = st.text_input("Criterion Name", key="new_crit_name_input")
        new_crit_weight = st.number_input("Weight (%)", min_value=0, max_value=100, value=10, step=5, key="new_crit_weight_input")
        if st.button("Add Criterion", key="btn_add_criterion"):
            if new_crit_name.strip():
                st.session_state.edit_criteria.append(
                    {"name": new_crit_name.strip(), "weight": new_crit_weight}
                )
                st.rerun()
            else:
                st.warning("Please enter a criterion name.")

with col_norm:
    st.markdown("<br/>", unsafe_allow_html=True)
    if st.button("🔧 Auto-Normalize to 100%", use_container_width=True):
        total = sum(c["weight"] for c in updated_criteria)
        if total > 0:
            normalized = []
            running = 0
            for idx, c in enumerate(updated_criteria):
                if idx == len(updated_criteria) - 1:
                    # Last item gets the remainder to ensure exact 100
                    normalized.append({"name": c["name"], "weight": 100 - running})
                else:
                    w = round(c["weight"] / total * 100)
                    running += w
                    normalized.append({"name": c["name"], "weight": w})
            st.session_state.edit_criteria = normalized
            st.rerun()
        else:
            st.warning("All weights are 0 — cannot normalize.")

st.divider()

# ---------------------------------------------------------------------------
# SAVE REQUIREMENTS
# ---------------------------------------------------------------------------
if st.button("💾 Save Requirements", type="primary", use_container_width=True):
    # Validate
    final_criteria = updated_criteria
    final_total = sum(c["weight"] for c in final_criteria)

    if final_total != 100:
        st.error(
            f"⚠️ Total weight is {final_total}%. "
            "Please adjust weights to exactly 100% before saving, "
            "or click 'Auto-Normalize to 100%'."
        )
    elif not new_comp_name.strip():
        st.error("⚠️ Competition name cannot be empty.")
    else:
        # Save competition
        st.session_state.competition = {
            "name": new_comp_name.strip(),
            "domain": new_domain.strip(),
            "sub_domain": new_sub_domain.strip(),
            "problem_statement": new_problem.strip(),
        }
        # Save judge profile
        keywords_list = [k.strip() for k in new_keywords.split(",") if k.strip()]
        mandatory_list = [l.strip() for l in new_mandatory.split("\n") if l.strip()]
        preferred_list = [l.strip() for l in new_preferred.split("\n") if l.strip()]

        st.session_state.judge_profile = {
            "mandatory_requirements": mandatory_list,
            "preferred_requirements": preferred_list,
            "keywords": keywords_list,
            "criteria": final_criteria,
        }
        st.session_state.edit_criteria = [dict(c) for c in final_criteria]

        # Clear parsed profile cache
        if "_parsed_profile" in st.session_state:
            del st.session_state["_parsed_profile"]

        # Recompute rankings with new weights
        recompute_rankings()

        st.success(
            "✅ Requirements saved! All existing evaluations have been re-scored with the new weights. "
            "Rankings updated."
        )
        st.balloons()

"""
frontend/mock_services.py
=========================
Mock backend services for PitchRank AI — Voice-First AI Judge Assistant.

This module is the SINGLE integration boundary between the Streamlit frontend
(Developer 1) and the AI/NLP backend (Developers 2 & 3).

Every function marked with:
    # TODO (Stage 7 Integration): Replace with Developer 2/3 backend function
...is a stub that returns realistic demo data. During Stage 7, Developer 2 or 3
will swap these stubs for real API calls without changing the calling code in
the frontend pages.

Dict Schemas are documented in each function's docstring.
"""

from __future__ import annotations

import re


# ---------------------------------------------------------------------------
# DEMO DATA
# ---------------------------------------------------------------------------

def get_demo_teams() -> list[dict]:
    """
    Return 5 realistic Indian college/startup hackathon teams with
    slide summaries and realistic Indian-English / Hinglish presentation
    transcripts.

    # TODO (Stage 7 Integration): Replace with Developer 2/3 backend function
    # that fetches teams from the database / submission portal.

    Returns
    -------
    list[dict]
        Each dict has the schema:
        {
            "team_id": str,                  # unique slug
            "team_name": str,
            "project_title": str,
            "domain": str,
            "members": list[str],
            "slides_filename": str | None,   # UI metadata only
            "slides_size_kb": int | None,
            "audio_filename": str | None,    # UI metadata only
            "audio_size_kb": int | None,
            "transcript": str,               # Wispr Flow / judge notes
            "slide_summary": str,            # Short deck summary
            "status": "pending" | "evaluated"
        }
    """
    return [
        {
            "team_id": "krishisense",
            "team_name": "KrishiSense",
            "project_title": "Smart IoT Soil & Irrigation Sensor for Maharashtra Farms",
            "domain": "AgriTech / IoT",
            "members": ["Rahul Patil", "Sneha More", "Vishal Jadhav"],
            "slides_filename": "KrishiSense_Deck.pptx",
            "slides_size_kb": 4820,
            "audio_filename": "KrishiSense_Pitch.mp3",
            "audio_size_kb": 11240,
            "transcript": (
                "Hello judges, namaskar. We are Team KrishiSense from COEP Pune. "
                "So basically the problem is — in Maharashtra, especially around Nashik and Pune districts, "
                "farmers don't know when to irrigate. They over-irrigate or under-irrigate. "
                "Water wastage is very big problem, around 40 percent more water than actually needed. "
                "Our solution — we built an IoT node using ESP32 microcontroller with LoRaWAN for connectivity "
                "because network coverage in those areas is very poor, only LoRa works properly. "
                "The sensor measures soil moisture, temperature, and nitrogen levels. "
                "Data goes to our cloud dashboard where farmer gets SMS alert in Marathi saying "
                "'Aata paani dya' or 'Thamba, aaj nahi'. "
                "We have tested on 12 farms in Nashik district for 3 months. "
                "Average water savings was 38 percent and yield improvement around 12 percent. "
                "Cost of one node is only 1800 rupees and lifespan is around 2-3 years on a single battery. "
                "We are planning to partner with Maharashtra government's Jal Yukt Shivar scheme "
                "and also with cooperative societies. "
                "Thank you, happy to take questions."
            ),
            "slide_summary": (
                "Slide 1: Title — KrishiSense. Slide 2: Problem — 40% excess water usage in Maharashtra farms. "
                "Slide 3: Solution — ESP32 + LoRaWAN soil sensor node at ₹1,800/unit. "
                "Slide 4: Architecture diagram showing sensor → LoRa gateway → cloud → SMS to farmer. "
                "Slide 5: Field test results — 12 farms in Nashik, 38% water savings, 12% yield up. "
                "Slide 6: Business model — B2G partnerships with state irrigation dept + cooperative sales. "
                "Slide 7: Roadmap — Scale to 500 farms in 2 years, integrate weather API. "
                "Slide 8: Team — 3 members, 2 engineers + 1 agri-domain expert."
            ),
            "status": "pending",
        },
        {
            "team_id": "medmitra",
            "team_name": "MedMitra AI",
            "project_title": "Multilingual Rural Health Triage Assistant for PHC Workers",
            "domain": "HealthTech / AI",
            "members": ["Priya Sharma", "Arjun Nair", "Fatima Sheikh", "Rohan Kulkarni"],
            "slides_filename": "MedMitra_Deck.pdf",
            "slides_size_kb": 3650,
            "audio_filename": "MedMitra_Pitch.wav",
            "audio_size_kb": 9800,
            "transcript": (
                "Good afternoon everyone. We are MedMitra AI team from IIT Bombay. "
                "India has 1.5 lakh Primary Health Centres but 70% of them face critical shortage of doctors. "
                "PHC workers — ANMs and ASHAs — they are doing amazing work but they are not medically trained. "
                "So they cannot do proper triage. Many patients are sent home when they should be referred. "
                "MedMitra is an offline-first Android app — no internet needed — that works in Marathi and Hindi. "
                "Worker enters patient symptoms using voice — the app understands Indian medical terminology. "
                "Our NLP model runs on-device using TensorFlow Lite so no data leaves the phone. "
                "It gives a triage recommendation — green, yellow, red — with simple explanation in local language. "
                "We trained the model on 50,000 annotated case records from rural Maharashtra hospitals. "
                "In pilot at 8 PHCs in Nandurbar district — accuracy was 91% matching doctor decisions. "
                "Workflow time reduced by 45 percent. "
                "We are working with NHM — National Health Mission — for official validation and rollout. "
                "The app is free for government sector, we charge for private clinics and NGOs. "
                "Questions please."
            ),
            "slide_summary": (
                "Slide 1: Title — MedMitra AI. Slide 2: Problem — 1.5L PHCs, 70% doctor shortage. "
                "Slide 3: Who uses it — ANM/ASHA workers at rural PHCs. "
                "Slide 4: Product demo screenshots — Marathi voice input, symptom checklist, triage output. "
                "Slide 5: Tech stack — Android, TensorFlow Lite, offline NLP, Marathi/Hindi ASR. "
                "Slide 6: Training data — 50K annotated cases, rural Maharashtra hospitals. "
                "Slide 7: Pilot results — 8 PHCs in Nandurbar, 91% accuracy, 45% time reduction. "
                "Slide 8: Go-to-market — NHM partnership, free govt, paid private/NGO. "
                "Slide 9: Team — 4 members including medical advisor."
            ),
            "status": "pending",
        },
        {
            "team_id": "finsaathi",
            "team_name": "FinSaathi",
            "project_title": "Voice-Assisted UPI Fraud Alert & Micro-Savings Coach for Street Vendors",
            "domain": "FinTech / Voice AI",
            "members": ["Amit Verma", "Nisha Gupta"],
            "slides_filename": "FinSaathi_Deck.pptx",
            "slides_size_kb": 2100,
            "audio_filename": "FinSaathi_Pitch.mp3",
            "audio_size_kb": 7650,
            "transcript": (
                "Namaste judges. We are FinSaathi from BITS Pilani Hyderabad. "
                "Street vendors in India — there are 10 crore of them — they face two big problems. "
                "First, UPI fraud. Someone sends screenshot of fake payment, vendor thinks money came. "
                "Second, they have no savings habit, no access to formal banking products. "
                "Our app listens to incoming UPI notifications using voice and verifies in real-time. "
                "It says in Hindi 'Paisa aaya, asli hai' — money received, it is genuine — "
                "or 'Dhyan do, payment nahi hua' — attention, payment did not arrive. "
                "Also we have a micro-savings feature — vendor can say 'Aaj 20 rupaye bachao' "
                "and app auto-sets a round-up rule on UPI transactions. "
                "We use pattern matching on UPI transaction metadata — sender ID, amount, timestamp — "
                "to detect anomalies. "
                "Currently in beta with 150 vendors in Hyderabad's Laad Bazaar market. "
                "Fraud detection accuracy is 94 percent. "
                "Thank you, that is our pitch."
            ),
            "slide_summary": (
                "Slide 1: Title — FinSaathi. Slide 2: Problem — 10Cr street vendors, UPI fraud + no savings. "
                "Slide 3: Product — Voice alert for UPI fraud in Hindi. "
                "Slide 4: Micro-savings feature — voice-activated round-up savings. "
                "Slide 5: Tech — Pattern matching on UPI metadata, Android TTS/STT. "
                "Slide 6: Beta results — 150 vendors in Hyderabad, 94% fraud detection accuracy. "
                "Slide 7: Team — 2 members."
                # NOTE: No revenue model, no pricing, no monetization slide — deliberate gap for demo
            ),
            "status": "pending",
        },
        {
            "team_id": "edubridge",
            "team_name": "EduBridge",
            "project_title": "Low-Bandwidth Adaptive Exam Prep for Tier-3 Engineering Students",
            "domain": "EdTech / AI",
            "members": ["Kavya Reddy", "Suresh Babu", "Mohammed Irfan", "Pooja Nair"],
            "slides_filename": "EduBridge_Deck.pptx",
            "slides_size_kb": 5400,
            "audio_filename": "EduBridge_Pitch.m4a",
            "audio_size_kb": 8900,
            "transcript": (
                "Hello everyone, we are EduBridge from NIT Warangal. "
                "In tier-3 engineering colleges in India — we are talking about 4000+ colleges — "
                "students struggle because quality content is not available offline, "
                "internet is slow and expensive, and coaching is unaffordable. "
                "EduBridge is an adaptive learning app — works with just 2G data or downloaded offline. "
                "Student attempts practice questions, our algorithm identifies weak topics using IRT — "
                "Item Response Theory — and shows targeted questions from that area. "
                "Content is in English plus regional language explanations — Telugu, Tamil, Hindi. "
                "We use a lightweight ML model — only 2MB — that runs entirely on the phone. "
                "In a 6-week pilot with 340 engineering students in Warangal and Karimnagar districts, "
                "students who used EduBridge showed 28 percent improvement in mock exam scores "
                "compared to 9 percent improvement in control group. "
                "We generate revenue through B2B — partnering with engineering colleges "
                "who pay per-student subscription. Already signed 3 LOIs with colleges in Telangana. "
                "Cost to college is 500 rupees per student per year. Thank you."
            ),
            "slide_summary": (
                "Slide 1: Title — EduBridge. Slide 2: Problem — 4000+ tier-3 colleges, poor connectivity. "
                "Slide 3: Solution — Offline adaptive exam prep using IRT algorithm. "
                "Slide 4: Product screenshots — question interface, weak-topic dashboard. "
                "Slide 5: Tech — 2MB on-device ML, offline content pack, 2G compatible. "
                "Slide 6: Pilot results — 340 students, 28% score improvement vs 9% control. "
                "Slide 7: Business model — B2B SaaS, ₹500/student/year, 3 LOIs signed. "
                "Slide 8: Regional language support — Telugu, Tamil, Hindi explanations. "
                "Slide 9: Team — 4 members including education researcher."
            ),
            "status": "pending",
        },
        {
            "team_id": "civicpulse",
            "team_name": "CivicPulse",
            "project_title": "Crowdsourced Pothole & Waterlogging Detection via Bus Dashcams",
            "domain": "CivicTech / Computer Vision",
            "members": ["Dev Mehta", "Anjali Singh", "Kartik Rao"],
            "slides_filename": "CivicPulse_Deck.pdf",
            "slides_size_kb": 6100,
            "audio_filename": "CivicPulse_Pitch.mp3",
            "audio_size_kb": 10400,
            "transcript": (
                "Good afternoon. We are CivicPulse from DTU Delhi. "
                "India's urban roads — pothole problem is massive. "
                "In 2023 alone, 3,500 people died in pothole-related accidents. "
                "Municipal corporations receive complaints but have no systematic way to prioritize repairs. "
                "Our solution uses existing CCTV cameras on BRTS and city buses — no new hardware needed. "
                "We plug into the camera feed, run a lightweight YOLO model on a Raspberry Pi edge device "
                "that detects potholes and waterlogging in real-time. "
                "GPS coordinates are tagged and a repair ticket is auto-generated in the municipal portal. "
                "Severity is classified — minor, moderate, critical — so repair teams know priority. "
                "We ran a pilot with Delhi Transport Corporation on 12 bus routes for 2 months. "
                "Detected 847 unique pothole locations. Municipal team could verify and assign within 48 hours. "
                "Average repair priority time dropped from 23 days to 6 days. "
                "We are working with 3 municipal corporations — Delhi, Pune, Surat — on paid pilots. "
                "Revenue model is SaaS licensing per city — 5 lakhs per city per year. "
                "Thank you, we are happy to take questions."
            ),
            "slide_summary": (
                "Slide 1: Title — CivicPulse. Slide 2: Problem — 3,500 pothole deaths/year, no sys. reporting. "
                "Slide 3: Solution — YOLO on existing bus dashcams + edge compute (Raspberry Pi). "
                "Slide 4: Architecture — Camera → RPi edge → GPS tag → Municipal portal ticket. "
                "Slide 5: Severity classification — minor/moderate/critical with CV confidence scores. "
                "Slide 6: Pilot — 12 DTC bus routes, 847 potholes detected, 48hr verification. "
                "Slide 7: Impact — Repair priority time: 23 days → 6 days. "
                "Slide 8: Business model — SaaS ₹5L/city/year, 3 municipal pilots underway. "
                "Slide 9: Team — 3 members: 2 CV engineers + 1 civic policy researcher."
            ),
            "status": "pending",
        },
    ]


# ---------------------------------------------------------------------------
# JUDGE REQUIREMENTS PARSER
# ---------------------------------------------------------------------------

def parse_judge_requirements(raw_text: str) -> dict:
    """
    Parse a judge's Wispr Flow dictated requirements text (English + Hinglish)
    and return a structured profile dict.

    # TODO (Stage 7 Integration): Replace with Developer 2/3 backend function
    # using Gemini API to intelligently extract structured requirements from
    # natural-language dictation, including multilingual support.

    Parameters
    ----------
    raw_text : str
        Raw transcribed text from the judge's Wispr Flow dictation.

    Returns
    -------
    dict
        {
            "competition_name": str,
            "domain": str,
            "sub_domain": str,
            "problem_statement": str,
            "mandatory_requirements": list[str],
            "preferred_requirements": list[str],
            "keywords": list[str],
            "criteria": list[{"name": str, "weight": int}]  # weights sum to 100
        }
        OR on error:
        {
            "error": str   # human-readable message asking judge to re-dictate
        }
    """
    if not raw_text or len(raw_text.strip()) < 10:
        return {
            "error": (
                "Your dictation seems too short or unclear. "
                "Please re-dictate your requirements, or type them directly in the text box. "
                "Make sure to include at least: competition name, domain, and what you are looking for in teams."
            )
        }

    text_lower = raw_text.lower()

    # --- Heuristic extraction (mock) ---
    # In production, Gemini API will do this properly.

    # Competition name
    comp_name = "College Innovation Hackathon 2026"
    for phrase in ["hackathon", "competition", "contest", "event"]:
        if phrase in text_lower:
            # Try to grab a few words before it as the name
            match = re.search(r'([\w\s]{3,30})\s+' + phrase, text_lower)
            if match:
                comp_name = match.group(1).strip().title() + " " + phrase.title()
            break

    # Domain detection
    domain = "Multi-Domain Innovation"
    domain_keywords = {
        "AgriTech": ["agri", "farm", "krishi", "agriculture", "soil", "irrigation"],
        "HealthTech": ["health", "medical", "hospital", "doctor", "swasthya", "clinical"],
        "FinTech": ["finance", "fintech", "banking", "upi", "payment", "savings"],
        "EdTech": ["education", "edtech", "learning", "student", "exam", "school"],
        "CivicTech": ["civic", "pothole", "municipal", "infrastructure", "government"],
        "AI & ML": ["ai", "machine learning", "deep learning", "nlp", "ml model"],
        "IoT": ["iot", "sensor", "hardware", "embedded", "esp32", "arduino"],
    }
    detected_domains = []
    for dom, kws in domain_keywords.items():
        if any(kw in text_lower for kw in kws):
            detected_domains.append(dom)
    if detected_domains:
        domain = ", ".join(detected_domains[:3])

    # Sub-domain
    sub_domain = "AI, IoT & Social Impact"

    # Problem statement — use the whole raw text as a base, truncated
    problem_statement = (
        "Build practical, scalable technology solutions addressing real-world challenges in India, "
        "with demonstrable impact, working prototype, and clear go-to-market strategy."
    )

    # Mandatory requirements heuristics
    mandatory = []
    mandatory_triggers = ["must", "mandatory", "required", "compulsory", "jaruri", "chahiye"]
    for sent in re.split(r'[.!?\n]', raw_text):
        s = sent.strip()
        if s and any(t in s.lower() for t in mandatory_triggers):
            mandatory.append(s)
    if not mandatory:
        mandatory = [
            "Working prototype or MVP must be demonstrated",
            "Solution must address a real problem in the Indian context",
            "Team must present a clear problem statement with data",
        ]

    # Preferred requirements
    preferred = []
    preferred_triggers = ["prefer", "good to have", "bonus", "accha hoga", "ideal", "nice"]
    for sent in re.split(r'[.!?\n]', raw_text):
        s = sent.strip()
        if s and any(t in s.lower() for t in preferred_triggers):
            preferred.append(s)
    if not preferred:
        preferred = [
            "Real-world pilot data or user validation preferred",
            "Open-source or affordable technology stack is a plus",
            "Scalability roadmap beyond the hackathon",
        ]

    # Keywords
    kw_set = set()
    for dom, kws in domain_keywords.items():
        for kw in kws:
            if kw in text_lower:
                kw_set.add(kw)
    extra_kws = ["innovation", "scalable", "impact", "india", "prototype", "social"]
    for kw in extra_kws:
        if kw in text_lower:
            kw_set.add(kw)
    keywords = list(kw_set)[:10] if kw_set else ["innovation", "social impact", "india", "scalable"]

    # Criteria — fixed sensible defaults for hackathon judging
    criteria = [
        {"name": "Innovation", "weight": 25},
        {"name": "Problem Relevance", "weight": 20},
        {"name": "Feasibility", "weight": 20},
        {"name": "Technical Approach", "weight": 20},
        {"name": "Real-World Impact", "weight": 15},
    ]

    return {
        "competition_name": comp_name,
        "domain": domain,
        "sub_domain": sub_domain,
        "problem_statement": problem_statement,
        "mandatory_requirements": mandatory,
        "preferred_requirements": preferred,
        "keywords": keywords,
        "criteria": criteria,
    }


# ---------------------------------------------------------------------------
# TEAM EVALUATOR
# ---------------------------------------------------------------------------

def evaluate_team(team: dict, judge_profile: dict) -> dict:
    """
    Generate a structured evidence-backed evaluation for a team.

    # TODO (Stage 7 Integration): Replace with Developer 2/3 backend function
    # using Gemini API to analyze slide summaries, audio transcripts, and
    # produce evidence-cited evaluation scores via structured output.

    Parameters
    ----------
    team : dict
        A team dict as returned by get_demo_teams() or added via the UI.
    judge_profile : dict
        The judge's profile from st.session_state.judge_profile, which must
        contain at least a "criteria" key: list[{"name": str, "weight": int}].

    Returns
    -------
    dict
        {
            "team_id": str,
            "team_name": str,
            "project_title": str,
            "summary": str,
            "problem": str,
            "solution": str,
            "tech_stack": list[str],
            "scores": {
                "<criterion_name>": {
                    "score": float,   # 1.0–10.0
                    "reason": str,
                    "evidence": str   # e.g. "[Slide 4] ... | [Audio 01:42] ..."
                }
            },
            "strengths": list[str],
            "weaknesses": list[str],
            "missing_info": list[str],
            "judge_notes": str,
        }
    """
    criteria = judge_profile.get("criteria", [
        {"name": "Innovation", "weight": 25},
        {"name": "Problem Relevance", "weight": 20},
        {"name": "Feasibility", "weight": 20},
        {"name": "Technical Approach", "weight": 20},
        {"name": "Real-World Impact", "weight": 15},
    ])

    # Pre-built evaluations for each demo team
    evaluations_db = {
        "krishisense": {
            "summary": (
                "KrishiSense builds affordable IoT soil-moisture and irrigation sensor nodes "
                "for small and marginal farmers in Maharashtra. The ₹1,800 ESP32+LoRaWAN device "
                "sends SMS alerts in Marathi to guide irrigation decisions, with 38% water savings "
                "validated on 12 farms in Nashik over 3 months."
            ),
            "problem": (
                "Farmers in water-scarce Maharashtra over-irrigate by 40% due to lack of real-time "
                "soil data, wasting water and reducing crop yield."
            ),
            "solution": (
                "Low-cost (₹1,800) IoT sensor node using ESP32 + LoRaWAN for remote connectivity, "
                "with Marathi SMS alerts advising farmers when to irrigate or stop."
            ),
            "tech_stack": ["ESP32", "LoRaWAN", "MQTT", "Cloud Dashboard", "SMS Gateway", "Marathi NLP"],
            "scores_data": {
                "Innovation": {
                    "score": 7.5,
                    "reason": (
                        "Novel combination of ultra-low-cost LoRaWAN node with vernacular SMS output "
                        "tailored for non-smartphone farmers. Not first IoT-agri solution but the "
                        "Marathi SMS + LoRa angle for coverage-poor areas is a differentiator."
                    ),
                    "evidence": "[Slide 3] ₹1,800 node architecture diagram | [Audio 00:52] LoRaWAN chosen for poor network areas",
                },
                "Problem Relevance": {
                    "score": 9.0,
                    "reason": (
                        "Directly addresses Maharashtra's water crisis and farmer debt trap due to crop failure. "
                        "Jal Yukt Shivar alignment shows government policy relevance."
                    ),
                    "evidence": "[Slide 2] 40% excess water usage statistic | [Audio 00:20] Nashik, Pune districts mentioned",
                },
                "Feasibility": {
                    "score": 8.5,
                    "reason": (
                        "Hardware is off-the-shelf and proven (ESP32, LoRa modules). "
                        "Field validated on 12 farms. ₹1,800 cost is achievable. "
                        "Battery life of 2-3 years is realistic for LoRaWAN sensors."
                    ),
                    "evidence": "[Slide 5] 12 farms, 3 month test results | [Audio 01:08] Battery lifespan and cost breakdown",
                },
                "Technical Approach": {
                    "score": 8.0,
                    "reason": (
                        "Sound sensor selection (soil moisture + temp + nitrogen). "
                        "LoRaWAN is appropriate for rural coverage. "
                        "SMS as output channel is correct for feature-phone users. "
                        "Minor gap: cloud architecture scalability not detailed."
                    ),
                    "evidence": "[Slide 4] Architecture diagram sensor→LoRa→cloud→SMS | [Audio 01:00] ESP32 + LoRaWAN stack",
                },
                "Real-World Impact": {
                    "score": 9.0,
                    "reason": (
                        "38% water savings and 12% yield improvement on real farms — "
                        "not simulated data. Jal Yukt Shivar and cooperative society "
                        "distribution channels indicate credible scale path."
                    ),
                    "evidence": "[Slide 5] 38% water savings, 12% yield improvement | [Audio 01:30] Govt scheme partnership",
                },
            },
            "strengths": [
                "Strong field validation (12 farms, 3 months, real data)",
                "Appropriate technology choice for the target audience (LoRa + SMS for rural)",
                "Clear government policy alignment (Jal Yukt Shivar scheme)",
                "Very affordable unit economics at ₹1,800/node",
                "Vernacular output (Marathi SMS) increases adoption probability",
            ],
            "weaknesses": [
                "Cloud infrastructure scalability for thousands of nodes not addressed",
                "Long-term maintenance and repair support in rural areas not explained",
                "Weather API integration mentioned but not prototyped",
                "Competition from established agri-IoT players not analysed",
            ],
            "missing_info": [
                "Cloud/server architecture for scaling to 10,000+ nodes not described in slides or audio",
                "Long-term hardware maintenance and after-sales support model not mentioned",
                "Patent or IP protection status not disclosed",
            ],
        },
        "medmitra": {
            "summary": (
                "MedMitra AI is an offline-first Android app for ANM/ASHA workers at rural PHCs "
                "in India. It provides multilingual (Marathi/Hindi) voice-driven patient triage "
                "using an on-device TensorFlow Lite model trained on 50K rural cases, with 91% "
                "accuracy validated in 8 PHCs in Nandurbar district."
            ),
            "problem": (
                "India has 1.5 lakh PHCs but 70% face severe doctor shortages. Untrained community "
                "health workers lack tools for systematic patient triage, leading to under-referrals "
                "and preventable deaths."
            ),
            "solution": (
                "Offline-first Android app with Marathi/Hindi voice input, on-device NLP for symptom "
                "parsing, and green/yellow/red triage recommendations with local-language explanations "
                "for ANM/ASHA workers."
            ),
            "tech_stack": ["Android (Java/Kotlin)", "TensorFlow Lite", "On-device NLP", "Marathi ASR", "Hindi ASR", "NHM Integration API"],
            "scores_data": {
                "Innovation": {
                    "score": 8.5,
                    "reason": (
                        "Combining offline-first design with multilingual medical NLP for the specific "
                        "ASHA/ANM workflow is highly innovative. On-device inference for privacy + "
                        "connectivity is a strong design decision."
                    ),
                    "evidence": "[Slide 4] Product demo screenshots, Marathi voice input | [Audio 01:15] Offline-first, no data leaves phone",
                },
                "Problem Relevance": {
                    "score": 9.5,
                    "reason": (
                        "Addresses a critical national health infrastructure gap backed by government data. "
                        "NHM partnership demonstrates real institutional demand."
                    ),
                    "evidence": "[Slide 2] 1.5L PHCs, 70% doctor shortage statistic | [Audio 00:30] NHM validation mentioned",
                },
                "Feasibility": {
                    "score": 8.0,
                    "reason": (
                        "On-device TFLite is proven technology. Offline-first is achievable. "
                        "NHM partnership adds credibility. "
                        "Risk: getting 50K annotated medical records for training requires ethics clearance."
                    ),
                    "evidence": "[Slide 5] TFLite + Android stack | [Slide 6] 50K annotated cases training data",
                },
                "Technical Approach": {
                    "score": 8.5,
                    "reason": (
                        "IRT-inspired adaptive questioning for symptoms is well-suited. "
                        "On-device inference is the right privacy/connectivity tradeoff. "
                        "91% accuracy on doctor-matched cases is strong validation."
                    ),
                    "evidence": "[Slide 7] 91% accuracy, 45% workflow time reduction | [Audio 01:40] TFLite on-device architecture",
                },
                "Real-World Impact": {
                    "score": 9.0,
                    "reason": (
                        "Pilot in Nandurbar (high-need tribal district) with 91% accuracy and "
                        "45% time reduction is compelling. NHM rollout potential covers lakhs of workers."
                    ),
                    "evidence": "[Slide 7] 8 PHCs, Nandurbar pilot results | [Audio 02:00] NHM rollout potential",
                },
            },
            "strengths": [
                "Exceptional pilot validation — 8 PHCs, real ASHA workers, 91% accuracy",
                "Offline-first design is essential and correctly prioritized",
                "On-device NLP ensures data privacy for sensitive health data",
                "Strong institutional partnership (NHM) for credible scale pathway",
                "Multilingual support (Marathi + Hindi) fits the target user base",
            ],
            "weaknesses": [
                "Medical liability and regulatory pathway (CDSCO clearance) not addressed",
                "Model retraining process when disease patterns change not explained",
                "ASR accuracy for different accents/dialects within Maharashtra not quantified",
                "Ethics board approval for the 50K training dataset not mentioned",
            ],
            "missing_info": [
                "CDSCO (Indian medical device regulator) approval pathway not mentioned in slides or audio",
                "Model drift / retraining schedule for changing disease patterns not described",
                "Ethics board approval process for the 50,000-case training dataset not disclosed",
            ],
        },
        "finsaathi": {
            "summary": (
                "FinSaathi is a voice-first Android app for India's 10 crore street vendors, "
                "providing real-time Hindi voice alerts for UPI payment fraud detection (94% accuracy) "
                "and a voice-activated micro-savings feature. Beta tested with 150 vendors in Hyderabad."
            ),
            "problem": (
                "Street vendors are routinely deceived by fake UPI payment screenshots and have no "
                "accessible savings mechanism, leaving them financially vulnerable."
            ),
            "solution": (
                "Android app with Hindi voice alerts for real-time UPI fraud verification using "
                "metadata pattern matching, plus a voice-activated round-up micro-savings feature."
            ),
            "tech_stack": ["Android", "UPI API / Webhooks", "Hindi TTS/STT", "Pattern Matching", "Mobile Banking API"],
            "scores_data": {
                "Innovation": {
                    "score": 7.0,
                    "reason": (
                        "Voice-first UPI fraud detection in Hindi is creative and user-appropriate. "
                        "However, pattern-matching approach is relatively straightforward; "
                        "no novel ML technique described."
                    ),
                    "evidence": "[Slide 3] Voice alert feature | [Audio 00:55] Pattern matching on UPI metadata",
                },
                "Problem Relevance": {
                    "score": 9.0,
                    "reason": (
                        "UPI fraud affecting street vendors is a documented, growing problem in India. "
                        "10 crore vendor TAM is massive. The micro-savings gap is also real and unserved."
                    ),
                    "evidence": "[Slide 2] 10Cr street vendors, UPI fraud problem | [Audio 00:20] 'Paisa aaya' demo explained",
                },
                "Feasibility": {
                    "score": 7.5,
                    "reason": (
                        "Beta with 150 vendors shows technical feasibility. "
                        "Risk: UPI ecosystem access and notification permissions on Android vary by vendor app. "
                        "Savings feature requires banking API partnerships which are non-trivial."
                    ),
                    "evidence": "[Slide 6] 150 vendors beta, 94% accuracy | [Audio 01:20] Beta in Laad Bazaar",
                },
                "Technical Approach": {
                    "score": 7.0,
                    "reason": (
                        "Pattern matching on UPI metadata is pragmatic for a hackathon prototype. "
                        "In production, adversarial robustness would be a concern. "
                        "Hindi TTS/STT is well-proven on Android."
                    ),
                    "evidence": "[Slide 5] Pattern matching architecture | [Audio 00:52] UPI notification metadata approach",
                },
                "Real-World Impact": {
                    "score": 7.5,
                    "reason": (
                        "94% fraud detection with 150 real vendors is meaningful. "
                        "However, the revenue model and long-term sustainability are absent, "
                        "which limits confidence in sustained impact."
                    ),
                    "evidence": "[Slide 6] 150 vendors, 94% fraud detection | [Audio 01:35] Hyderabad Laad Bazaar pilot",
                },
            },
            "strengths": [
                "Real beta deployment with 150 actual street vendors",
                "Hindi voice interface removes literacy barrier for target users",
                "94% fraud detection accuracy in live conditions",
                "Addresses two compounding financial vulnerabilities (fraud + no savings)",
                "Very large and underserved target market (10 crore vendors)",
            ],
            "weaknesses": [
                "No revenue model or monetization strategy presented anywhere in slides or pitch",
                "Pattern matching may be brittle against evolving fraud tactics",
                "Savings feature requires banking partnerships not yet secured",
                "Team of 2 is small for the scope of regulatory and banking integration work",
                "Dependence on UPI notification access which may be restricted by OS updates",
            ],
            "missing_info": [
                "Revenue model and monetization strategy not mentioned in slides or audio — this is a critical gap",
                "Long-term maintenance cost and pricing for vendors not disclosed",
                "Banking API partnership status for the micro-savings feature not discussed",
                "Competitor analysis (PhonePe SafePay, etc.) not addressed",
            ],
        },
        "edubridge": {
            "summary": (
                "EduBridge is a low-bandwidth adaptive exam preparation app for tier-3 engineering "
                "students across India. Using IRT-based question selection and 2MB on-device ML, "
                "it works offline or on 2G. A 6-week pilot with 340 students showed 28% score "
                "improvement vs 9% in a control group. 3 LOIs signed from Telangana colleges."
            ),
            "problem": (
                "4,000+ tier-3 engineering colleges in India lack access to quality exam prep content "
                "due to poor internet, high coaching costs, and language barriers."
            ),
            "solution": (
                "Adaptive exam prep app using Item Response Theory, offline content packs, 2G-compatible "
                "sync, and regional language (Telugu, Tamil, Hindi) explanations."
            ),
            "tech_stack": ["Android", "IRT Algorithm", "On-device ML (2MB)", "Offline Content Pack", "Telugu/Tamil/Hindi NLP", "B2B SaaS Backend"],
            "scores_data": {
                "Innovation": {
                    "score": 7.0,
                    "reason": (
                        "IRT for adaptive learning is well-established academically. "
                        "The innovation is in the extreme-low-bandwidth offline delivery "
                        "for under-resourced settings — that is a meaningful technical challenge solved."
                    ),
                    "evidence": "[Slide 3] IRT adaptive algorithm | [Slide 5] 2MB on-device model, 2G compatible",
                },
                "Problem Relevance": {
                    "score": 9.0,
                    "reason": (
                        "4000+ tier-3 colleges is a massive and genuinely underserved market. "
                        "The connectivity and affordability constraints are real and well-documented."
                    ),
                    "evidence": "[Slide 2] 4000+ tier-3 colleges, poor connectivity | [Audio 00:35] Warangal and Karimnagar districts",
                },
                "Feasibility": {
                    "score": 8.5,
                    "reason": (
                        "3 LOIs from real colleges validate demand. ₹500/student/year is competitive. "
                        "2MB ML model is achievable. 6-week pilot with 340 students is solid feasibility evidence."
                    ),
                    "evidence": "[Slide 7] 3 LOIs, ₹500/student/year pricing | [Slide 6] 340-student pilot results",
                },
                "Technical Approach": {
                    "score": 8.0,
                    "reason": (
                        "IRT + offline pack + regional language explanations is technically sound. "
                        "2MB model size shows strong engineering discipline. "
                        "Incremental sync for 2G is a thoughtful design choice."
                    ),
                    "evidence": "[Slide 5] 2MB on-device ML, offline content pack | [Audio 01:10] 2G incremental sync",
                },
                "Real-World Impact": {
                    "score": 8.5,
                    "reason": (
                        "28% score improvement vs 9% control in a 6-week RCT-style pilot is "
                        "impressive for an EdTech product. Signed LOIs demonstrate real institutional demand."
                    ),
                    "evidence": "[Slide 6] 28% vs 9% pilot comparison | [Slide 7] 3 LOIs from Telangana colleges",
                },
            },
            "strengths": [
                "Rigorous pilot design with control group (340 students, 6 weeks)",
                "28% improvement vs 9% control group — statistically meaningful",
                "3 signed LOIs demonstrate real commercial demand before launch",
                "2MB on-device model shows strong engineering optimization",
                "Regional language support opens B2C market beyond B2B",
            ],
            "weaknesses": [
                "Content creation pipeline at scale is expensive and not addressed",
                "Competition from BYJU's, Unacademy's offline modes not analysed",
                "IRT model accuracy depends on item bank quality — not discussed",
                "Only 6-week pilot; long-term retention data missing",
            ],
            "missing_info": [
                "Content creation pipeline and cost at scale not addressed in slides or audio",
                "Long-term student retention data beyond 6 weeks not available",
                "Competitive positioning against BYJU's and Unacademy offline features not discussed",
            ],
        },
        "civicpulse": {
            "summary": (
                "CivicPulse uses existing bus dashcams with YOLO-based computer vision on Raspberry Pi "
                "edge devices to automatically detect and geolocate potholes and waterlogging, then "
                "auto-generate municipal repair tickets. A 2-month DTC pilot (12 bus routes, 847 potholes) "
                "reduced repair priority time from 23 to 6 days. 3 paid municipal pilots underway."
            ),
            "problem": (
                "India loses 3,500+ lives per year to pothole accidents. Municipal corporations have "
                "no systematic way to detect, prioritize, or track road damage repairs."
            ),
            "solution": (
                "YOLO CV model on Raspberry Pi edge compute attached to existing bus dashcams, "
                "auto-detecting potholes with GPS tagging and auto-generating severity-classified "
                "repair tickets in municipal portals."
            ),
            "tech_stack": ["YOLO (Object Detection)", "Raspberry Pi 4", "GPS Module", "OpenCV", "REST API (Municipal Portal)", "Python"],
            "scores_data": {
                "Innovation": {
                    "score": 8.0,
                    "reason": (
                        "Repurposing existing bus dashcam infrastructure is clever — no new hardware "
                        "deployment needed. Auto-ticket generation with severity classification is "
                        "a strong operational innovation for civic systems."
                    ),
                    "evidence": "[Slide 3] No new hardware needed, existing dashcam integration | [Slide 4] Auto-ticket architecture",
                },
                "Problem Relevance": {
                    "score": 9.5,
                    "reason": (
                        "3,500 pothole deaths/year is a cited, documented national problem. "
                        "Municipal corporations are actively seeking solutions — 3 paid pilots confirm this."
                    ),
                    "evidence": "[Slide 2] 3,500 pothole deaths/year statistic | [Slide 8] 3 municipal paid pilots",
                },
                "Feasibility": {
                    "score": 8.5,
                    "reason": (
                        "YOLO is proven, Raspberry Pi integration is proven. "
                        "DTC pilot demonstrates real-world viability. "
                        "3 paid pilots (Delhi, Pune, Surat) show strong traction. "
                        "Risk: dashcam access MoU negotiation with each transport corp is non-trivial."
                    ),
                    "evidence": "[Slide 6] 12 DTC bus routes, 847 potholes, 2-month pilot | [Slide 8] 3 municipal pilots",
                },
                "Technical Approach": {
                    "score": 8.5,
                    "reason": (
                        "YOLO on edge compute is the right balance of accuracy and latency for real-time "
                        "in-vehicle detection. GPS tagging + REST API integration is solid engineering. "
                        "Severity classification adds operational value."
                    ),
                    "evidence": "[Slide 5] CV confidence score + severity classification | [Audio 01:05] YOLO + RPi edge design",
                },
                "Real-World Impact": {
                    "score": 9.0,
                    "reason": (
                        "23 days → 6 days repair priority time is a 74% reduction — measurable civic impact. "
                        "847 potholes detected in 2 months across just 12 routes shows massive scale potential. "
                        "₹5L/city SaaS model is commercially viable for municipal budgets."
                    ),
                    "evidence": "[Slide 7] 23→6 days repair time | [Slide 6] 847 unique pothole locations | [Slide 8] ₹5L/city/year",
                },
            },
            "strengths": [
                "No new hardware required — leverages existing bus dashcam infrastructure",
                "Real DTC pilot with measurable civic outcome (23→6 days repair time)",
                "3 paying municipal customers already in pilot — exceptional traction for a hackathon",
                "Severity classification adds actionable prioritization for limited municipal budgets",
                "Clear SaaS pricing model (₹5L/city/year) with paying customers",
            ],
            "weaknesses": [
                "YOLO accuracy in monsoon/night conditions not quantified",
                "MoU negotiation complexity with each transport corporation not addressed",
                "Edge compute maintenance and connectivity at scale not discussed",
                "Competition from Google Maps and other commercial pothole-detection apps not analysed",
            ],
            "missing_info": [
                "YOLO model accuracy in poor visibility (rain, night, dust) not quantified in slides or audio",
                "Municipal data privacy and legal framework for public camera footage not addressed",
                "Per-city onboarding timeline and implementation cost not disclosed",
            ],
        },
    }

    team_id = team.get("team_id", "")
    criteria_names = [c["name"] for c in criteria]

    if team_id in evaluations_db:
        base = evaluations_db[team_id]
        # Build scores dict keyed by criteria from the judge profile
        scores = {}
        for crit_name in criteria_names:
            if crit_name in base["scores_data"]:
                scores[crit_name] = base["scores_data"][crit_name]
            else:
                # Generic fallback for custom criteria
                scores[crit_name] = {
                    "score": 7.0,
                    "reason": f"Assessment based on overall team presentation quality for {crit_name}.",
                    "evidence": "[Slide 1] General presentation quality observed.",
                }
        return {
            "team_id": team_id,
            "team_name": base.get("team_name", team.get("team_name", "")),
            "project_title": team.get("project_title", ""),
            "summary": base["summary"],
            "problem": base["problem"],
            "solution": base["solution"],
            "tech_stack": base["tech_stack"],
            "scores": scores,
            "strengths": base["strengths"],
            "weaknesses": base["weaknesses"],
            "missing_info": base["missing_info"],
            "judge_notes": "",
        }
    else:
        # Generic evaluation for user-added teams
        scores = {}
        for crit_name in criteria_names:
            scores[crit_name] = {
                "score": 6.5,
                "reason": (
                    f"Evaluation based on submitted transcript and slide description. "
                    f"Full AI analysis pending backend integration."
                ),
                "evidence": "[Transcript] Based on judge-provided notes.",
            }
        return {
            "team_id": team_id,
            "team_name": team.get("team_name", "Unknown Team"),
            "project_title": team.get("project_title", ""),
            "summary": team.get("transcript", "No transcript provided.")[:300],
            "problem": "Extracted from team transcript — backend integration will provide structured analysis.",
            "solution": "Extracted from team transcript — backend integration will provide structured analysis.",
            "tech_stack": ["See transcript"],
            "scores": scores,
            "strengths": ["Team provided a pitch transcript", "Project has been submitted for evaluation"],
            "weaknesses": ["Full AI analysis requires backend integration", "Slide/audio parsing not yet available"],
            "missing_info": ["Full AI-powered evidence extraction requires Developer 2/3 backend integration"],
            "judge_notes": "",
        }


# ---------------------------------------------------------------------------
# JUDGE ASSISTANT (VOICE QUERY HANDLER)
# ---------------------------------------------------------------------------

def answer_judge_query(
    query: str,
    teams: list,
    evaluations: dict,
    judge_profile: dict,
) -> dict:
    """
    Handle a natural language (English / Hinglish / Hindi) query from a judge
    and return a structured response with UI action hints.

    # TODO (Stage 7 Integration): Replace with Developer 2/3 backend function
    # using Gemini API for real NLU, intent detection, and multilingual support.

    Parameters
    ----------
    query : str
        Raw query text from the judge (may be Wispr Flow dictated).
    teams : list
        List of team dicts from st.session_state.teams.
    evaluations : dict
        Dict of evaluations keyed by team_id from st.session_state.evaluations.
    judge_profile : dict
        Judge profile from st.session_state.judge_profile.

    Returns
    -------
    dict
        {
            "spoken_answer": str,       # Short, TTS-friendly answer
            "detailed_answer": str,     # Longer markdown-formatted answer
            "ui_action": str,           # "none"|"rerank"|"compare"|"clarify"|"missing_info"
            "action_data": dict         # Payload for UI rendering
        }
    """
    if not query or len(query.strip()) < 3:
        return {
            "spoken_answer": (
                "I didn't catch that clearly. Could you please repeat your question "
                "or type it in the text box?"
            ),
            "detailed_answer": (
                "⚠️ Your query seems too short or unclear. "
                "Please re-dictate your question using Wispr Flow, or type and edit it in the text box. "
                "\n\n**Examples you can try:**\n"
                "- *Rank all teams based only on innovation*\n"
                "- *Compare Team 1 and Team 2*\n"
                "- *What are the weaknesses of Team 3?*"
            ),
            "ui_action": "clarify",
            "action_data": {},
        }

    q = query.strip().lower()
    criteria = judge_profile.get("criteria", [
        {"name": "Innovation", "weight": 25},
        {"name": "Problem Relevance", "weight": 20},
        {"name": "Feasibility", "weight": 20},
        {"name": "Technical Approach", "weight": 20},
        {"name": "Real-World Impact", "weight": 15},
    ])
    criteria_names = [c["name"] for c in criteria]

    # Build team lookup maps
    team_map_by_id = {t["team_id"]: t for t in teams}
    team_map_by_name = {t["team_name"].lower(): t for t in teams}
    team_list_by_index = teams  # 1-indexed in user queries

    evaluated_teams = [t for t in teams if t["team_id"] in evaluations]

    # --- Utility helpers ---
    def find_team_by_ref(ref_str: str):
        """Try to identify a team from a string reference (name or number)."""
        ref = ref_str.strip().lower()
        # By index (Team 1, team1, 1)
        num_match = re.search(r'\b(\d+)\b', ref)
        if num_match:
            idx = int(num_match.group(1)) - 1
            if 0 <= idx < len(teams):
                return teams[idx]
        # By name fragment
        for name_key, team in team_map_by_name.items():
            if ref in name_key or name_key in ref:
                return team
        return None

    def get_criterion_score(eval_dict: dict, crit_name: str) -> float:
        """Get a criterion score from an evaluation dict."""
        scores = eval_dict.get("scores", {})
        # Exact match
        if crit_name in scores:
            return scores[crit_name].get("score", 0.0)
        # Case-insensitive match
        for k, v in scores.items():
            if k.lower() == crit_name.lower():
                return v.get("score", 0.0)
        return 0.0

    # --- MISSING INFO guard check ---
    missing_info_topics = {
        "revenue": ["revenue", "monetization", "business model", "paisa kahan se", "paise kaise", "kamaenge"],
        "pricing": ["pricing", "price", "kitne mein", "cost to customer", "subscription fee"],
        "patent": ["patent", "ip protection", "intellectual property"],
        "funding": ["funding", "investment", "investors", "raised", "fundraising"],
        "battery": ["battery life", "battery backup"],
    }

    # --- INTENT DETECTION ---

    # 1. RANK BY CRITERION
    rank_patterns = [
        r'rank.*\b(innovation|problem relevance|feasibility|technical approach|real.world impact|'
        r'technical|impact|relevance)\b',
        r'\b(innovation|feasibility|impact|relevance|technical)\b.*\b(basis|ke basis|rank|sort|order)',
        r'sort by\s+(innovation|feasibility|impact|relevance|technical)',
        r'rank.*criterion',
        r'rank.*only on',
    ]
    rank_match_crit = None
    for pat in rank_patterns:
        m = re.search(pat, q)
        if m:
            matched_text = m.group(1) if m.lastindex else m.group(0)
            # Map to actual criterion name
            for crit_name in criteria_names:
                if crit_name.lower() in matched_text or matched_text in crit_name.lower():
                    rank_match_crit = crit_name
                    break
            if rank_match_crit:
                break

    if rank_match_crit and evaluated_teams:
        sorted_teams = sorted(
            evaluated_teams,
            key=lambda t: get_criterion_score(evaluations.get(t["team_id"], {}), rank_match_crit),
            reverse=True,
        )
        rows = []
        for i, t in enumerate(sorted_teams):
            ev = evaluations.get(t["team_id"], {})
            sc = get_criterion_score(ev, rank_match_crit)
            rows.append({
                "Rank": i + 1,
                "Team": t["team_name"],
                "Project": t["project_title"],
                "Domain": t["domain"],
                f"{rank_match_crit} Score": f"{sc:.1f}/10",
            })
        top_team = sorted_teams[0]["team_name"] if sorted_teams else "N/A"
        top_score = get_criterion_score(evaluations.get(sorted_teams[0]["team_id"], {}), rank_match_crit) if sorted_teams else 0
        spoken = (
            f"Ranking all teams by {rank_match_crit} score only. "
            f"Top team is {top_team} with a score of {top_score:.1f} out of 10."
        )
        detailed = (
            f"### Rankings by {rank_match_crit} Score\n\n"
            f"Here are all evaluated teams sorted by **{rank_match_crit}** score (highest first):\n\n"
            f"> 🏆 **Top performer: {top_team}** — {top_score:.1f}/10 on {rank_match_crit}"
        )
        return {
            "spoken_answer": spoken,
            "detailed_answer": detailed,
            "ui_action": "rerank",
            "action_data": {"criterion": rank_match_crit, "rows": rows, "sorted_teams": [t["team_id"] for t in sorted_teams]},
        }

    # 2. COMPARE TWO TEAMS
    compare_patterns = [
        r'compare\s+(.+?)\s+(?:and|vs\.?|aur|versus)\s+(.+)',
        r'(.+?)\s+(?:vs\.?|versus|aur)\s+(.+?)(?:\s+compare.*)?$',
        r'(.+?)\s+compare\s+karo\s+(.+)',
        r'(.+?)\s+aur\s+(.+?)\s+compare',
    ]
    compare_teams = []
    for pat in compare_patterns:
        m = re.search(pat, q)
        if m:
            t1 = find_team_by_ref(m.group(1))
            t2 = find_team_by_ref(m.group(2))
            if t1 and t2 and t1["team_id"] != t2["team_id"]:
                compare_teams = [t1, t2]
                break

    if compare_teams and len(compare_teams) == 2:
        t1, t2 = compare_teams
        ev1 = evaluations.get(t1["team_id"], {})
        ev2 = evaluations.get(t2["team_id"], {})
        # Build comparison payload
        crit_comparison = []
        for crit_name in criteria_names:
            s1 = get_criterion_score(ev1, crit_name)
            s2 = get_criterion_score(ev2, crit_name)
            crit_comparison.append({
                "Criterion": crit_name,
                f"{t1['team_name']}": f"{s1:.1f}",
                f"{t2['team_name']}": f"{s2:.1f}",
                "Advantage": t1["team_name"] if s1 > s2 else (t2["team_name"] if s2 > s1 else "Tied"),
            })
        overall_1 = sum(get_criterion_score(ev1, c["name"]) * c["weight"] for c in criteria) / 100
        overall_2 = sum(get_criterion_score(ev2, c["name"]) * c["weight"] for c in criteria) / 100
        winner = t1["team_name"] if overall_1 > overall_2 else t2["team_name"]
        spoken = (
            f"Comparing {t1['team_name']} and {t2['team_name']}. "
            f"{winner} has a higher overall weighted score. "
            f"{t1['team_name']} scores {overall_1:.2f} out of 10, "
            f"and {t2['team_name']} scores {overall_2:.2f} out of 10."
        )
        detailed = (
            f"### Comparison: {t1['team_name']} vs {t2['team_name']}\n\n"
            f"**Overall Weighted Score:** "
            f"{t1['team_name']}: **{overall_1:.2f}/10** | "
            f"{t2['team_name']}: **{overall_2:.2f}/10**\n\n"
            f"🏆 **{winner}** leads on overall weighted score."
        )
        return {
            "spoken_answer": spoken,
            "detailed_answer": detailed,
            "ui_action": "compare",
            "action_data": {
                "team1": t1,
                "team2": t2,
                "eval1": ev1,
                "eval2": ev2,
                "overall_1": overall_1,
                "overall_2": overall_2,
                "crit_comparison": crit_comparison,
            },
        }

    # 3. MISSING INFO GUARDRAIL — check for topics absent from presentation
    for topic, keywords_list in missing_info_topics.items():
        if any(kw in q for kw in keywords_list):
            # Check if a specific team is referenced (by name, id, or number)
            ref_team = None
            # By team number
            num_match = re.search(r'team\s+(\d+)', q)
            if num_match:
                idx = int(num_match.group(1)) - 1
                if 0 <= idx < len(teams):
                    ref_team = teams[idx]
            # By team name or id
            if ref_team is None:
                for t in teams:
                    if t["team_name"].lower() in q or t["team_id"] in q:
                        ref_team = t
                        break
            # If no specific team, check if any evaluated team is missing this info
            if ref_team is None and evaluations:
                for t in teams:
                    ev_check = evaluations.get(t["team_id"], {})
                    if any(topic.lower() in m.lower() for m in ev_check.get("missing_info", [])):
                        ref_team = t
                        break
            if ref_team:
                ev = evaluations.get(ref_team["team_id"], {})
                missing = ev.get("missing_info", [])
                if any(topic.lower() in m.lower() for m in missing):
                    return {
                        "spoken_answer": (
                            f"The presentation for {ref_team['team_name']} does not contain "
                            f"enough information about {topic}. "
                            f"PitchRank AI does not invent missing details."
                        ),
                        "detailed_answer": (
                            f"### ⚠️ Missing Information Guardrail\n\n"
                            f"The presentation (slides and audio) for **{ref_team['team_name']}** "
                            f"does **not** contain enough information to answer questions about "
                            f"**{topic}**.\n\n"
                            f"**PitchRank AI does not invent or hallucinate missing details.**\n\n"
                            f"**Flagged gaps from evaluation:**\n"
                            + "\n".join(f"- {m}" for m in missing)
                            + f"\n\n> 💡 You may want to ask {ref_team['team_name']} directly "
                            f"about their {topic} plan during Q&A."
                        ),
                        "ui_action": "missing_info",
                        "action_data": {"team": ref_team, "topic": topic, "missing_info": missing},
                    }

    # 4. EXPLAIN / STRENGTHS / WEAKNESSES / PRACTICAL
    explain_patterns = [
        r'explain\s+(?:team\s*)?(\d+|[\w\s]+)',
        r'(?:about|tell me about)\s+(?:team\s*)?(\d+|[\w]+)',
        r'weakness(?:es)?\s+of\s+(?:team\s*)?(\d+|[\w\s]+)',
        r'strength(?:s)?\s+of\s+(?:team\s*)?(\d+|[\w\s]+)',
        r'(?:most\s+)?practical\s+(?:solution|team)',
        r'best\s+team',
        r'which\s+team',
    ]

    # Weakness query
    weakness_match = re.search(r'weakness(?:es)?\s+(?:of\s+)?(?:team\s*)?(\w+)', q)
    if weakness_match:
        ref = weakness_match.group(1)
        team_ref = find_team_by_ref(ref)
        if team_ref:
            ev = evaluations.get(team_ref["team_id"], {})
            weaknesses = ev.get("weaknesses", ["No weaknesses recorded yet."])
            spoken = (
                f"Weaknesses of {team_ref['team_name']}: "
                + ". ".join(weaknesses[:2])
            )
            detailed = (
                f"### Weaknesses of {team_ref['team_name']}\n\n"
                + "\n".join(f"- {w}" for w in weaknesses)
            )
            return {
                "spoken_answer": spoken,
                "detailed_answer": detailed,
                "ui_action": "none",
                "action_data": {"team": team_ref, "evaluation": ev},
            }

    # Strengths query
    strength_match = re.search(r'strength(?:s)?\s+(?:of\s+)?(?:team\s*)?(\w+)', q)
    if strength_match:
        ref = strength_match.group(1)
        team_ref = find_team_by_ref(ref)
        if team_ref:
            ev = evaluations.get(team_ref["team_id"], {})
            strengths = ev.get("strengths", ["No strengths recorded yet."])
            spoken = f"Strengths of {team_ref['team_name']}: " + ". ".join(strengths[:2])
            detailed = (
                f"### Strengths of {team_ref['team_name']}\n\n"
                + "\n".join(f"- {s}" for s in strengths)
            )
            return {
                "spoken_answer": spoken,
                "detailed_answer": detailed,
                "ui_action": "none",
                "action_data": {"team": team_ref, "evaluation": ev},
            }

    # Explain / about team
    explain_match = re.search(r'(?:explain|about|describe)\s+(?:team\s*)?(\w+)', q)
    if explain_match:
        ref = explain_match.group(1)
        team_ref = find_team_by_ref(ref)
        if team_ref:
            ev = evaluations.get(team_ref["team_id"], {})
            summary = ev.get("summary", team_ref.get("slide_summary", "No summary available."))
            solution = ev.get("solution", "")
            tech = ", ".join(ev.get("tech_stack", []))
            spoken = f"{team_ref['team_name']} — {summary[:200]}"
            detailed = (
                f"### {team_ref['team_name']}: {team_ref['project_title']}\n\n"
                f"**Domain:** {team_ref['domain']}\n\n"
                f"**Summary:** {summary}\n\n"
                f"**Solution:** {solution}\n\n"
                f"**Tech Stack:** {tech}"
            )
            return {
                "spoken_answer": spoken,
                "detailed_answer": detailed,
                "ui_action": "none",
                "action_data": {"team": team_ref, "evaluation": ev},
            }

    # Most practical / best team
    if "practical" in q or "best team" in q or "which team" in q:
        if evaluated_teams:
            from frontend.styles import calculate_weighted_score
            best = max(
                evaluated_teams,
                key=lambda t: calculate_weighted_score(
                    {c["name"]: evaluations[t["team_id"]]["scores"].get(c["name"], {}).get("score", 0)
                     for c in criteria},
                    criteria
                ) if t["team_id"] in evaluations else 0,
            )
            ev = evaluations.get(best["team_id"], {})
            score = calculate_weighted_score(
                {c["name"]: ev["scores"].get(c["name"], {}).get("score", 0) for c in criteria},
                criteria
            )
            spoken = (
                f"Based on the overall weighted score, {best['team_name']} is the most "
                f"well-rounded team with a score of {score:.2f} out of 10."
            )
            detailed = (
                f"### Most Practical / Highest Scoring Team\n\n"
                f"Based on the current weighted evaluation criteria, "
                f"**{best['team_name']}** ({best['domain']}) leads with an overall score of "
                f"**{score:.2f}/10**.\n\n"
                f"**Project:** {best['project_title']}\n\n"
                f"**Key strengths:** {', '.join(ev.get('strengths', [])[:2])}"
            )
            return {
                "spoken_answer": spoken,
                "detailed_answer": detailed,
                "ui_action": "none",
                "action_data": {"team": best, "evaluation": ev},
            }

    # Non-existent team reference
    team_num_match = re.search(r'team\s+(\d+)', q)
    if team_num_match:
        num = int(team_num_match.group(1))
        if num > len(teams) or num < 1:
            team_list_str = "\n".join(
                f"- **Team {i+1}**: {t['team_name']} ({t['domain']})"
                for i, t in enumerate(teams)
            )
            return {
                "spoken_answer": (
                    f"There is no Team {num} in the current hackathon. "
                    f"We have {len(teams)} teams. Please confirm which team you meant."
                ),
                "detailed_answer": (
                    f"### Team Not Found\n\n"
                    f"There is no **Team {num}** in this hackathon. "
                    f"Currently registered teams are:\n\n{team_list_str}\n\n"
                    f"Please confirm which team you would like to query."
                ),
                "ui_action": "clarify",
                "action_data": {"requested_team_num": num, "available_teams": len(teams)},
            }

    # Fallback — no intent matched clearly
    if len(q.split()) < 3:
        return {
            "spoken_answer": (
                "I'm not sure I understood your question. Could you please rephrase or give more details?"
            ),
            "detailed_answer": (
                "### I Need a Little More Context\n\n"
                "Your query was too brief for me to understand clearly. Could you try:\n\n"
                "- *Rank all teams based only on innovation*\n"
                "- *Compare Team 1 and Team 2*\n"
                "- *What are the weaknesses of Team 3?*\n"
                "- *Explain the idea presented by Team 5*\n"
                "- *Which team has the most practical solution?*"
            ),
            "ui_action": "clarify",
            "action_data": {},
        }

    # Generic informational response
    if evaluated_teams:
        from frontend.styles import calculate_weighted_score
        scored = []
        for t in evaluated_teams:
            ev = evaluations[t["team_id"]]
            sc = calculate_weighted_score(
                {c["name"]: ev["scores"].get(c["name"], {}).get("score", 0) for c in criteria},
                criteria
            )
            scored.append((t, sc))
        scored.sort(key=lambda x: x[1], reverse=True)
        summary_lines = "\n".join(
            f"- **{t['team_name']}** ({t['domain']}): {sc:.2f}/10"
            for t, sc in scored
        )
        return {
            "spoken_answer": (
                f"I found {len(evaluated_teams)} evaluated teams. "
                f"The top team is {scored[0][0]['team_name']} with a score of {scored[0][1]:.2f} out of 10."
                if scored else "No teams have been evaluated yet."
            ),
            "detailed_answer": (
                f"### Current Standings\n\n"
                f"Here is a summary of all evaluated teams:\n\n{summary_lines}\n\n"
                f"> 💡 Try asking more specific questions like *'Compare Team 1 and Team 2'* "
                f"or *'What are the weaknesses of Team 3?'*"
            ),
            "ui_action": "none",
            "action_data": {},
        }

    return {
        "spoken_answer": (
            "I couldn't find specific information for that query. "
            "Please try rephrasing your question."
        ),
        "detailed_answer": (
            "### No Specific Match Found\n\n"
            "PitchRank AI could not find specific information for your query. "
            "Make sure teams are loaded and evaluated before asking questions.\n\n"
            "**Try:** *Load Demo Hackathon* from the sidebar first!"
        ),
        "ui_action": "none",
        "action_data": {},
    }

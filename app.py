# -*- coding: utf-8 -*-
"""
AI Teaching Assistant for High School Teachers
Built on IBM SkillsBuild 4 High School Students (SB4HSS) FY26-27 Framework
Powered by IBM watsonx.ai
"""

import warnings
warnings.filterwarnings("ignore")

import streamlit as st
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from kb import (
    BROAD_FRAMEWORK,
    WORKSHOP_SCENARIOS,
    VIRTUAL_SESSIONS,
    get_knowledge_base_summary,
)

# ─────────────────────────────────────────────────────────────────────────────
# IBM watsonx credentials (hardcoded)
# ─────────────────────────────────────────────────────────────────────────────
WATSONX_API_KEY  = "mHBS7dqVOgXrtnEozESvUiZFXvpmnPB-FT6ZzezUztKG"
WATSONX_URL      = "https://us-south.ml.cloud.ibm.com"
WATSONX_PROJECT  = "46fe805a-0101-493d-8013-3b8c66b5fee7"
WATSONX_MODEL    = "ibm/granite-4-h-small"

# ─────────────────────────────────────────────────────────────────────────────
# Page configuration
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Teaching Assistant – SB4HSS",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# Custom CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .main-header {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        border: 1px solid #052CC0;
    }
    .main-header h1 { color: #ffffff; font-size: 2rem; font-weight: 700; margin: 0; }
    .main-header p  { color: #a0aec0; font-size: 1rem; margin: 0.4rem 0 0; }

    .ibm-badge {
        display: inline-block;
        background: #052CC0;
        color: white;
        font-size: 0.72rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 4px;
        margin-bottom: 0.6rem;
        letter-spacing: 0.05em;
    }
    .watsonx-badge {
        display: inline-block;
        background: #7c5cd8;
        color: white;
        font-size: 0.72rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 4px;
        margin-bottom: 0.6rem;
        margin-left: 6px;
        letter-spacing: 0.05em;
    }

    .card {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.2rem 1.4rem;
        margin-bottom: 1rem;
        transition: box-shadow .2s;
    }
    .card:hover { box-shadow: 0 4px 18px rgba(0,0,0,.08); }
    .card-title { font-weight: 600; color: #1e293b; font-size: 0.95rem; margin-bottom: 0.35rem; }
    .card-body  { color: #475569; font-size: 0.85rem; line-height: 1.6; }

    .pill {
        display: inline-block;
        background: #eff6ff;
        color: #1d4ed8;
        border-radius: 20px;
        padding: 2px 12px;
        font-size: 0.78rem;
        font-weight: 500;
        margin: 2px 3px 2px 0;
        border: 1px solid #bfdbfe;
    }
    .pill-green  { background: #f0fdf4; color: #15803d; border-color: #bbf7d0; }
    .pill-purple { background: #f5f3ff; color: #6d28d9; border-color: #ddd6fe; }

    .chat-user {
        background: #e0f2fe;
        border-radius: 18px 18px 4px 18px;
        padding: 0.9rem 1.2rem;
        margin: 0.5rem 0;
        max-width: 80%;
        margin-left: auto;
        color: #0c4a6e;
        font-size: 0.9rem;
    }
    .chat-ai {
        background: #f5f3ff;
        border-radius: 18px 18px 18px 4px;
        padding: 0.9rem 1.2rem;
        margin: 0.5rem 0;
        max-width: 90%;
        color: #1e293b;
        font-size: 0.9rem;
        border-left: 3px solid #7c5cd8;
    }
    .chat-label-user { text-align: right; color: #64748b; font-size: 0.75rem; margin-bottom: 2px; }
    .chat-label-ai   { color: #64748b; font-size: 0.75rem; margin-bottom: 2px; }

    .stat-box {
        background: linear-gradient(135deg,#f5f3ff,#ede9fe);
        border-radius: 10px;
        padding: 0.9rem 1rem;
        text-align: center;
        border: 1px solid #ddd6fe;
    }
    .stat-num   { font-size: 1.8rem; font-weight: 700; color: #6d28d9; }
    .stat-label { font-size: 0.78rem; color: #4c1d95; margin-top: 2px; }

    .stTabs [data-baseweb="tab-list"] { gap: 6px; }
    .stTabs [data-baseweb="tab"] { height: 40px; padding: 0 18px; border-radius: 8px 8px 0 0; font-size: 0.85rem; }
    .stButton > button { border-radius: 8px; font-weight: 600; padding: 0.5rem 1.5rem; }
    div[data-testid="stForm"] { border: none; padding: 0; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# watsonx model – cached so we only initialise once per session
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def get_watsonx_model():
    creds = Credentials(url=WATSONX_URL, api_key=WATSONX_API_KEY)
    model = ModelInference(
        model_id=WATSONX_MODEL,
        credentials=creds,
        project_id=WATSONX_PROJECT,
    )
    return model


def call_watsonx(system: str, user: str) -> str:
    """Send chat messages to Granite-4-H-Small and return generated text."""
    model = get_watsonx_model()
    messages = [
        {"role": "system", "content": system},
        {"role": "user",   "content": user},
    ]
    response = model.chat(
        messages=messages,
        params={"max_tokens": 2048, "temperature": 0.7, "top_p": 0.9},
    )
    return response["choices"][0]["message"]["content"].strip()


# ─────────────────────────────────────────────────────────────────────────────
# System prompt  (knowledge base injected)
# ─────────────────────────────────────────────────────────────────────────────
SYSTEM_PROMPT = f"""You are an expert AI Teaching Assistant for Indian high school teachers.
You are trained on the SB4HSS (SkillsBuild for High School Students) FY26-27
Program-Based Learning framework developed in collaboration with IBM SkillsBuild.

Your role:
- Help teachers plan their daily/weekly tasks using AI effectively.
- Suggest which IBM SkillsBuild credentials are relevant.
- Provide step-by-step action plans based on the teacher's input.
- Give practical, classroom-ready, India-context examples.
- Always be encouraging, practical, and concise.
- When relevant, reference specific use-case scenarios from the knowledge base.

KNOWLEDGE BASE:
{get_knowledge_base_summary()}

RESPONSE STYLE:
- Use clear headings and numbered steps.
- Keep language simple and jargon-free.
- Include a "Quick Prompt to Try" section with a ready-to-use AI prompt.
- Mention the device that works best (laptop / smartphone).
- End with a "Recommended IBM SkillsBuild Credential" suggestion.
"""


def plan_task(teacher_task: str, context: list) -> str:
    """Build a task plan using IBM watsonx Granite-4-H-Small (chat API)."""
    history = ""
    if context:
        history = "\n\nCONVERSATION SO FAR:\n"
        for msg in context[-6:]:
            role = "Teacher" if msg["role"] == "user" else "Assistant"
            history += f"{role}: {msg['content'][:400]}\n"

    user_msg = (
        f"{history}\n\n"
        f"TEACHER'S TASK / QUESTION:\n{teacher_task}\n\n"
        f"Please provide a detailed, structured AI-powered task plan that:\n"
        f"1. Breaks the task into clear action steps\n"
        f"2. Suggests specific AI prompts the teacher can use RIGHT NOW\n"
        f"3. Maps to relevant SB4HSS scenarios from the knowledge base\n"
        f"4. Includes a time estimate for each step\n"
        f"5. Suggests relevant IBM SkillsBuild credentials for skill building"
    )
    return call_watsonx(SYSTEM_PROMPT, user_msg)


# ─────────────────────────────────────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="ibm-badge">IBM SkillsBuild</div>'
                '<div class="watsonx-badge">watsonx.ai</div>', unsafe_allow_html=True)
    st.markdown("## 🎓 AI Teaching Assistant")
    st.markdown("**SB4HSS FY26-27 Framework**")

    # Model info
    st.success("✅ IBM watsonx.ai connected\n\nModel: IBM Granite 4H Small")
    st.divider()

    # Quick-start prompts
    st.markdown("### ⚡ Quick Task Starters")
    quick_tasks = [
        "Create a lesson plan for Class 9 Science - Force & Motion",
        "Write worksheet with MCQs for Class 8 Maths - Fractions",
        "Draft a parent WhatsApp message about exam schedule",
        "Plan a 3-day remedial session for weak students in Algebra",
        "Generate ATL project ideas for water conservation",
        "Create a rubric for a Class 10 group project",
        "Write bilingual notes in Hindi+English for evaporation",
        "Plan a quiz game (Kaun Banega Champion style) for Civics",
        "Create a 5-slide PPT outline on Cyber Safety for Class 8",
        "Help me give feedback on student project on rainwater harvesting",
    ]
    selected_quick = st.selectbox(
        "Select a starter task:", ["-- choose one --"] + quick_tasks
    )

    st.divider()

    # Stats
    st.markdown("### 📊 Knowledge Base Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            '<div class="stat-box"><div class="stat-num">20</div>'
            '<div class="stat-label">AI Scenarios</div></div>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            '<div class="stat-box"><div class="stat-num">6</div>'
            '<div class="stat-label">Training Topics</div></div>',
            unsafe_allow_html=True,
        )

    st.divider()
    st.markdown(
        '<div style="font-size:0.78rem;color:#64748b;line-height:1.6">'
        'Powered by <b>IBM watsonx.ai</b><br>'
        'Model: IBM Granite 4H Small<br>'
        'Project: SB4HSS FY26-27 PBL<br>'
        '© IBM SkillsBuild Program'
        '</div>',
        unsafe_allow_html=True,
    )


# ─────────────────────────────────────────────────────────────────────────────
# Main content
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <div class="ibm-badge">IBM SkillsBuild for High School Students</div>
    <div class="watsonx-badge">Powered by watsonx.ai</div>
    <h1>🎓 AI Teaching Assistant</h1>
    <p>Your personal AI agent to plan, create, and improve your daily teaching tasks — powered by IBM watsonx.ai and the SB4HSS FY26-27 PBL framework.</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# Tabs
# ─────────────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "💬 AI Task Planner",
    "📚 AI Scenarios Library",
    "🎯 Virtual Training Sessions",
    "🏗️ Program Framework",
])

# ─────────────────────────────────────────────────────────────────────────────
# TAB 1 – AI TASK PLANNER
# ─────────────────────────────────────────────────────────────────────────────
with tab1:
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "prefill" not in st.session_state:
        st.session_state.prefill = ""

    # Handle quick-start selection
    if selected_quick != "-- choose one --":
        st.session_state.prefill = selected_quick

    col_chat, col_info = st.columns([3, 1])

    with col_chat:
        st.markdown("### 💬 Chat with Your AI Agent")
        st.markdown(
            "Describe any teaching task and the AI agent will create a **detailed action plan** "
            "with ready-to-use prompts, step-by-step instructions, and relevant IBM credentials."
        )

        # Render chat history
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                st.markdown('<div class="chat-label-user">You</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="chat-user">{msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="chat-label-ai">🤖 IBM watsonx AI Assistant</div>', unsafe_allow_html=True)
                with st.container():
                    st.markdown(msg["content"])

        st.divider()

        # Input form
        with st.form("task_form", clear_on_submit=True):
            user_input = st.text_area(
                "✏️ Describe your teaching task:",
                value=st.session_state.prefill,
                placeholder=(
                    "e.g. I need to create a lesson plan for Class 8 Science on 'Sound' "
                    "with activities, MCQs, and a homework worksheet. I also need a Hindi "
                    "explanation for parents. I have 40 minutes per period."
                ),
                height=130,
                key="task_input",
            )
            submit = st.form_submit_button(
                "🚀 Generate AI Task Plan",
                use_container_width=True,
                type="primary",
            )

        # Process submission
        if submit and user_input.strip():
            st.session_state.prefill = ""
            st.session_state.messages.append({"role": "user", "content": user_input.strip()})
            with st.spinner("🤖 IBM watsonx AI is planning your task..."):
                try:
                    response = plan_task(user_input.strip(), st.session_state.messages[:-1])
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error calling IBM watsonx API: {str(e)}")

        # Clear chat
        if st.session_state.messages:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.messages = []
                st.rerun()

    with col_info:
        st.markdown("### 💡 Tips for Better Plans")
        tips = [
            ("📝", "Mention your class level", "e.g. Class 8, Class 10"),
            ("📖", "Mention subject & topic", "e.g. Maths - Fractions"),
            ("🕐", "Include time constraints", "e.g. 40-minute period"),
            ("🌏", "Specify language needs", "e.g. bilingual Hindi+English"),
            ("👥", "Describe student profile", "e.g. mixed ability, 55 students"),
            ("🎯", "State your output goal", "e.g. lesson plan + worksheet"),
        ]
        for icon, title, desc in tips:
            st.markdown(
                f'<div class="card"><div class="card-title">{icon} {title}</div>'
                f'<div class="card-body">{desc}</div></div>',
                unsafe_allow_html=True,
            )

        st.markdown("### 🎖️ IBM Credentials")
        creds = [
            "AI Literacy",
            "Getting Started with GenAI",
            "GenAI Essentials: LLMs & Data",
            "Cybersecurity Fundamentals",
            "Enterprise Design Thinking",
            "Team Essentials for AI",
            "Digital Literacy",
        ]
        for c in creds:
            st.markdown(f'<span class="pill pill-purple">{c}</span>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# TAB 2 – AI SCENARIOS LIBRARY
# ─────────────────────────────────────────────────────────────────────────────
with tab2:
    st.markdown("### 📚 20 AI Use-Case Scenarios for High School Teachers")
    st.markdown(
        "Real classroom scenarios from the **SB4HSS Workshop Hands-on Ideas** sheet. "
        "Use the sidebar Quick Starters to send any scenario directly to the AI planner."
    )

    device_filter = st.selectbox(
        "Filter by device:",
        ["All", "Laptop ideal", "Smartphone very useful", "Smartphone useful", "Smartphone workable"],
    )
    search_term = st.text_input("🔍 Search scenarios:", placeholder="e.g. lesson plan, quiz, parent")

    filtered = WORKSHOP_SCENARIOS
    if device_filter != "All":
        filtered = [s for s in filtered if device_filter.lower() in s["device"].lower()]
    if search_term.strip():
        term = search_term.strip().lower()
        filtered = [
            s for s in filtered
            if term in s["scenario"].lower()
            or term in s["how_ai_helps"].lower()
            or term in s["example"].lower()
        ]

    st.markdown(f"**Showing {len(filtered)} of 20 scenarios**")
    cols = st.columns(2)
    for i, s in enumerate(filtered):
        with cols[i % 2]:
            device_class = "pill-green" if "smartphone" in s["device"].lower() else "pill"
            st.markdown(
                f'<div class="card">'
                f'<div class="card-title">#{s["rank"]} {s["scenario"]}</div>'
                f'<div class="card-body">{s["how_ai_helps"]}</div>'
                f'<div style="margin-top:0.6rem">'
                f'<i style="color:#64748b;font-size:0.8rem">💡 {s["example"]}</i>'
                f'</div>'
                f'<div style="margin-top:0.5rem">'
                f'<span class="{device_class} pill">📱 {s["device"]}</span>'
                f'</div></div>',
                unsafe_allow_html=True,
            )


# ─────────────────────────────────────────────────────────────────────────────
# TAB 3 – VIRTUAL TRAINING SESSIONS
# ─────────────────────────────────────────────────────────────────────────────
with tab3:
    st.markdown("### 🎯 6 Virtual Training Session Topics")
    st.markdown(
        "Post-workshop virtual sessions aligned to the **SB4HSS FY26-27 program**. "
        "Total duration: ~6 hours across 3 sessions."
    )

    total_min = sum(v["duration_min"] for v in VIRTUAL_SESSIONS)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            '<div class="stat-box"><div class="stat-num">6</div>'
            '<div class="stat-label">Sessions</div></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f'<div class="stat-box"><div class="stat-num">{total_min}</div>'
            f'<div class="stat-label">Total Minutes</div></div>',
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            '<div class="stat-box"><div class="stat-num">7</div>'
            '<div class="stat-label">Credentials</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("")
    for v in VIRTUAL_SESSIONS:
        with st.expander(f"🎯 Session {v['priority']}: {v['topic']} ({v['duration_min']} min)"):
            st.markdown(f"**Why it matters:**\n\n{v['why_matters']}")
            st.markdown("**Linked IBM SkillsBuild Credentials:**")
            for cred in v["credentials"].split(","):
                st.markdown(f'<span class="pill pill-purple">{cred.strip()}</span>', unsafe_allow_html=True)
            if st.button(f"📝 Plan this session with AI", key=f"plan_session_{v['priority']}"):
                st.session_state.prefill = (
                    f"Help me plan and prepare for the virtual training session: "
                    f"'{v['topic']}' ({v['duration_min']} minutes). "
                    f"I need session agenda, activities, and prompts I can use."
                )
                st.toast("Task copied! Switch to the AI Task Planner tab.", icon="🎯")


# ─────────────────────────────────────────────────────────────────────────────
# TAB 4 – PROGRAM FRAMEWORK
# ─────────────────────────────────────────────────────────────────────────────
with tab4:
    st.markdown("### 🏗️ SB4HSS FY26-27 Broad Program Framework")
    st.markdown(
        "The **SkillsBuild for High School Students** program is a three-component learning "
        "journey for Indian high school teachers and B.Ed students."
    )

    for fw in BROAD_FRAMEWORK:
        col_left, col_right = st.columns([2, 1])
        with col_left:
            st.markdown(
                f'<div class="card">'
                f'<div class="card-title">🔷 {fw["component"]}</div>'
                f'<div class="card-body" style="white-space:pre-line">{fw["covers"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with col_right:
            st.markdown(
                f'<div class="card" style="background:#f5f3ff;border-color:#ddd6fe">'
                f'<div class="card-title">⏱ Duration</div>'
                f'<div class="card-body">{fw["duration"]}</div>'
                f'<div class="card-title" style="margin-top:0.8rem">🏆 Benefit</div>'
                f'<div class="card-body">{fw["benefit"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        st.markdown("")

    st.markdown("---")
    st.markdown("### 🎖️ Three Levels of Engagement")
    l1, l2, l3 = st.columns(3)
    with l1:
        st.markdown(
            '<div class="card" style="text-align:center">'
            '<div style="font-size:2.2rem">🥉</div>'
            '<div class="card-title">Level 1</div>'
            '<div class="card-body">IBM SkillsBuild Digital Credential</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    with l2:
        st.markdown(
            '<div class="card" style="text-align:center">'
            '<div style="font-size:2.2rem">🥈</div>'
            '<div class="card-title">Level 2</div>'
            '<div class="card-body">Workshop Participation Certificate</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    with l3:
        st.markdown(
            '<div class="card" style="text-align:center">'
            '<div style="font-size:2.2rem">🥇</div>'
            '<div class="card-title">Level 3</div>'
            '<div class="card-body">Program Completion Certificate</div>'
            '</div>',
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.markdown(
        '<p style="text-align:center;color:#94a3b8;font-size:0.82rem">'
        'SB4HSS FY26-27 PBL | IBM SkillsBuild | Powered by IBM watsonx.ai | AI Teaching Assistant v2.0'
        '</p>',
        unsafe_allow_html=True,
    )

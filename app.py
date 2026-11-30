import streamlit as st
import json
from datetime import datetime

st.set_page_config(
    page_title="TaskFlow AI",
    page_icon="🚀",
    layout="wide"
)

# ---------- STYLING ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0b1020 0%, #151b35 50%, #211846 100%);
    color: #f8fafc;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}
[data-testid="stSidebar"] {
    background: #101629;
}
h1, h2, h3, p, label {
    color: #f8fafc !important;
}
.hero {
    padding: 28px;
    border-radius: 24px;
    background: linear-gradient(120deg, #28215b, #43318c, #5b42a5);
    border: 1px solid rgba(255,255,255,.12);
    margin-bottom: 24px;
}
.card {
    background: rgba(255,255,255,0.06);
    padding: 22px;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 18px;
    margin-bottom: 12px;
}
.agent {
    background: rgba(139,92,246,0.12);
    border: 1px solid rgba(167,139,250,0.25);
    padding: 20px;
    border-radius: 18px;
    min-height: 150px;
}
.tag {
    color: #c4b5fd;
    font-size: 13px;
    letter-spacing: 1px;
}
div.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #6366f1);
    color: white;
    border: 0;
    border-radius: 12px;
    min-height: 45px;
    font-weight: 700;
}
div.stButton > button:hover {
    border: 1px solid #c4b5fd;
    color: white;
}
div[data-testid="stMetric"] {
    background: rgba(255,255,255,.05);
    border: 1px solid rgba(255,255,255,.1);
    padding: 15px;
    border-radius: 15px;
}
hr {
    border-color: rgba(255,255,255,.15);
}
</style>
""", unsafe_allow_html=True)


# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("## 🚀 TaskFlow AI")
    st.caption("Intelligent Goal Planning")
    st.markdown("---")
    st.markdown("### 🧠 Planning Workflow")
    st.markdown("① Planning Agent")
    st.markdown("② Priority Agent")
    st.markdown("③ Recommendation Agent")
    st.markdown("---")
    st.markdown("### ✨ Core Features")
    st.markdown("""
    - Goal analysis
    - Milestone generation
    - Priority mapping
    - Progress tracking
    - Action recommendations
    - Plan export
    """)
    st.markdown("---")
    st.caption("Built for smarter decisions.")


# ---------- HEADER ----------
st.markdown("""
<div class="hero">
    <div class="tag">PERSONAL PRODUCTIVITY • DECISION INTELLIGENCE</div>
    <h1 style="font-size:40px;">🚀 TaskFlow AI</h1>
    <h3>Your goals. A smarter roadmap. Better execution.</h3>
    <p>Transform your ambitions into actionable milestones,
    track your progress and make every step count.</p>
</div>
""", unsafe_allow_html=True)


# ---------- GOAL INPUT ----------
st.markdown("## 🎯 Build Your Action Plan")

col1, col2 = st.columns([2, 1])

with col1:
    goal_input = st.text_area(
        "Describe your goal",
        placeholder="e.g. Prepare for placement interviews, learn Python, launch a startup...",
        height=120
    )

with col2:
    duration = st.number_input(
        "Time available (days)",
        min_value=1,
        max_value=365,
        value=30
    )
    difficulty = st.selectbox(
        "Your experience level",
        ["Beginner", "Intermediate", "Advanced"]
    )

st.markdown("### 💡 Try an example")
examples = [
    "Prepare for placement interviews",
    "Learn Python programming",
    "Build a college project",
    "Improve my daily productivity"
]

excols = st.columns(4)
for i, example in enumerate(examples):
    with excols[i]:
        if st.button(example, key=f"example_{i}"):
            st.session_state.selected_example = example

if "selected_example" in st.session_state:
    st.info(f"Suggested goal: {st.session_state.selected_example}")


if st.button("✨ Generate My Roadmap", use_container_width=True):
    selected = st.session_state.get("selected_example", "")
    final_goal = goal_input.strip() or selected

    if not final_goal:
        st.warning("Please enter a goal to begin.")
    else:
        st.session_state.goal = final_goal
        st.session_state.duration = duration
        st.session_state.difficulty = difficulty
        st.session_state.generated = True
        st.session_state.completed_tasks = []
        st.session_state.plan = None


# ---------- PLAN GENERATION LOGIC ----------
def create_plan(goal, days, level):

    g = goal.lower()

    if any(x in g for x in ["placement", "interview", "job", "career", "resume"]):
        tasks = [
            ("Resume & Profile Optimization",
             "Review your resume, GitHub, LinkedIn and portfolio.",
             "High"),
            ("Core Technical Preparation",
             "Revise programming, SQL, OOP, DSA and technical fundamentals.",
             "High"),
            ("Practice & Problem Solving",
             "Solve practice questions and analyze your mistakes.",
             "High"),
            ("Mock Interviews",
             "Practice HR and technical interviews and improve communication.",
             "Medium"),
            ("Final Review & Strategy",
             "Review progress, prepare projects and plan your interview strategy.",
             "Medium")
        ]
        tips = [
            "Practice at least one technical problem regularly.",
            "Prepare concise explanations of your projects.",
            "Practice introducing yourself confidently.",
            "Review mistakes rather than just counting questions solved."
        ]

    elif any(x in g for x in ["python", "coding", "program", "java", "javascript", "programming"]):
        tasks = [
            ("Fundamentals & Syntax",
             "Learn variables, data types, operators and basic syntax.",
             "High"),
            ("Control Flow & Functions",
             "Practice loops, conditions, functions and reusable code.",
             "High"),
            ("Data Structures & Practice",
             "Explore lists, dictionaries, sets and problem solving.",
             "High"),
            ("Build a Mini Project",
             "Apply concepts to a practical programming project.",
             "Medium"),
            ("Review & Improve",
             "Debug, refactor and revise the concepts you learned.",
             "Medium")
        ]
        tips = [
            "Write code daily, even if it is a small program.",
            "Avoid copying solutions before trying yourself.",
            "Use mini projects to reinforce concepts.",
            "Revisit difficult topics after practice."
        ]

    elif any(x in g for x in ["project", "prototype", "app", "website", "startup", "business"]):
        tasks = [
            ("Problem Discovery",
             "Define the problem, target users and expected outcome.",
             "High"),
            ("Planning & Design",
             "Prepare the project roadmap, design and architecture.",
             "High"),
            ("Core Development",
             "Build the essential features of your prototype.",
             "High"),
            ("Testing & Validation",
             "Test functionality and identify issues or improvements.",
             "Medium"),
            ("Presentation & Launch",
             "Prepare documentation, demo and project presentation.",
             "Medium")
        ]
        tips = [
            "Build the essential features before adding extras.",
            "Test your prototype with real use cases.",
            "Document important design decisions.",
            "Prepare a clear demonstration of the solution."
        ]

    elif any(x in g for x in ["study", "exam", "learn", "course", "revision", "college"]):
        tasks = [
            ("Topic Assessment",
             "Identify topics, syllabus and your current understanding.",
             "High"),
            ("Learning & Notes",
             "Study core concepts and make concise revision notes.",
             "High"),
            ("Practice & Application",
             "Solve exercises, questions and practical examples.",
             "High"),
            ("Revision & Self Testing",
             "Revise important concepts and test your understanding.",
             "Medium"),
            ("Final Review",
             "Review weak topics and prepare a final learning summary.",
             "Medium")
        ]
        tips = [
            "Use active recall rather than passive reading.",
            "Break study sessions into manageable blocks.",
            "Test yourself regularly.",
            "Prioritize topics you find difficult."
        ]

    else:
        tasks = [
            ("Goal Analysis",
             "Clarify your goal, requirements and desired outcome.",
             "High"),
            ("Strategic Planning",
             "Create a roadmap and identify key milestones.",
             "High"),
            ("Focused Execution",
             "Work consistently on the most important activities.",
             "High"),
            ("Progress Evaluation",
             "Evaluate progress and adjust your approach.",
             "Medium"),
            ("Final Review",
             "Review achievements and identify the next steps.",
             "Medium")
        ]
        tips = [
            "Focus on the highest-impact activities first.",
            "Track your progress consistently.",
            "Break large tasks into smaller steps.",
            "Review and adapt your plan regularly."
        ]

    # distribute milestones approximately across the timeline
    schedule = []
    for i, task in enumerate(tasks):
        start = round((i * days / 5) + 1)
        end = round(((i + 1) * days / 5))
        schedule.append({
            "Milestone": task[0],
            "Description": task[1],
            "Priority": task[2],
            "Timeline": f"Day {start}–{max(start, end)}"
        })

    return schedule, tips


# ---------- RESULTS ----------
if st.session_state.get("generated", False):

    goal = st.session_state.goal
    duration = st.session_state.duration
    level = st.session_state.difficulty

    plan, tips = create_plan(goal, duration, level)

    st.session_state.plan = plan
    st.markdown("---")

    st.markdown("## 📊 Your Goal Dashboard")

    c1, c2, c3 = st.columns(3)
    c1.metric("🎯 Milestones", len(plan))
    c2.metric("⏳ Timeline", f"{duration} days")
    c3.metric("📊 Level", level)

    st.markdown("""
    <div class="card">
    <div class="tag">GOAL OVERVIEW</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"### 🎯 {goal}")
    st.write(f"Your structured roadmap is designed for a **{duration}-day** journey.")

    # AGENTS
    st.markdown("## 🤖 Intelligent Planning Workflow")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="agent">
        <h3>🧠 Planning Agent</h3>
        <p>Structures your goal into sequential milestones and an execution roadmap.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="agent">
        <h3>🎯 Priority Agent</h3>
        <p>Highlights high-priority activities to support focused execution.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="agent">
        <h3>💡 Recommendation Agent</h3>
        <p>Provides practical guidance to improve consistency and progress.</p>
        </div>
        """, unsafe_allow_html=True)

    # ROADMAP
    st.markdown("## 🗺️ Your Milestone Roadmap")

    for i, item in enumerate(plan):
        with st.expander(
            f"{'🔴' if item['Priority']=='High' else '🟡'} {item['Milestone']}  |  {item['Timeline']}",
            expanded=True
        ):
            st.write(item["Description"])
            st.markdown(f"**Priority:** {item['Priority']}")
            st.checkbox(
                "Mark milestone as complete",
                key=f"milestone_{i}"
            )

    # PROGRESS
    completed = sum(
        st.session_state.get(f"milestone_{i}", False)
        for i in range(len(plan))
    )

    progress = completed / len(plan)

    st.markdown("## 📈 Progress Tracker")
    st.progress(progress)
    st.write(f"**{completed} / {len(plan)} milestones completed** — {int(progress*100)}%")

    # TODAY'S ACTION
    st.markdown("## 📅 Today's Focus")

    if completed < len(plan):
        next_task = next(
            (
                plan[i]["Milestone"]
                for i in range(len(plan))
                if not st.session_state.get(f"milestone_{i}", False)
            ),
            None
        )

        st.markdown(f"""
        <div class="hero">
        <h3>⚡ Focus on your next milestone</h3>
        <h2>{next_task}</h2>
        <p>Make progress on one meaningful task today.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.success("🎉 All milestones completed! Review your goal and celebrate your progress.")

    # RECOMMENDATIONS
    st.markdown("## 💡 Smart Recommendations")

    for tip in tips:
        st.markdown(f"- {tip}")

    # DOWNLOAD
    st.markdown("## 📥 Export Your Roadmap")

    export_data = {
        "Project": "TaskFlow AI",
        "Goal": goal,
        "Timeline_Days": duration,
        "Difficulty": level,
        "Generated_At": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Milestones": plan,
        "Recommendations": tips,
        "Completed_Milestones": completed
    }

    st.download_button(
        label="📥 Download My Goal Plan (JSON)",
        data=json.dumps(export_data, indent=2),
        file_name="taskflow_goal_plan.json",
        mime="application/json",
        use_container_width=True
    )

    st.markdown("---")
    st.success("Your roadmap is ready. Stay consistent and make progress one milestone at a time!")


# ---------- FOOTER ----------
st.markdown("---")
st.markdown("""
<div style="text-align:center; padding:20px;">
<p>🚀 <b>TaskFlow AI</b></p>
<p>Plan smarter. Prioritize better. Progress consistently.</p>
<p style="color:#a5b4fc;">Prototype | Applied AI & Agentic Intelligence</p>
</div>
""", unsafe_allow_html=True)

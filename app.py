import streamlit as st
from datetime import date

st.set_page_config(page_title="TaskFlow AI", page_icon="🚀", layout="wide")

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg,#101827,#172554,#312e81);}
h1,h2,h3,p,label {color:white !important;}
div.stButton > button {
    background: linear-gradient(90deg,#6366f1,#8b5cf6);
    color:white; border-radius:12px; border:none;
    padding:12px 25px; font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🚀 TaskFlow AI")
st.subheader("Your Intelligent Goal Planner & Decision Assistant")
st.markdown("Turn ambitious goals into clear, actionable plans using intelligent planning.")

with st.sidebar:
    st.title("🧠 TaskFlow AI")
    st.write("Smart planning. Better decisions.")
    st.markdown("---")
    st.write("🤖 Planning Agent")
    st.write("🎯 Priority Agent")
    st.write("💡 Recommendation Agent")
    st.markdown("---")
    st.caption("AI-powered decision intelligence")

goal = st.text_area("🎯 What is your goal?", placeholder="e.g. Prepare for my placements in 30 days...")
days = st.slider("⏳ Time available (days)", 1, 90, 7)
level = st.selectbox("📊 Difficulty level", ["Beginner", "Intermediate", "Advanced"])

if st.button("✨ Generate My Smart Plan"):
    if not goal.strip():
        st.warning("Please enter a goal first.")
    else:
        st.session_state.plan_generated = True
        st.session_state.goal = goal
        st.session_state.days = days
        st.session_state.level = level

if st.session_state.get("plan_generated", False):
    goal = st.session_state.goal
    days = st.session_state.days
    level = st.session_state.level

    st.markdown("---")
    st.success("Your intelligent plan has been generated!")

    st.markdown("### 🔍 Goal Analysis")
    st.write(f"**Goal:** {goal}")
    st.write(f"**Timeline:** {days} days")
    st.write(f"**Level:** {level}")

    tasks = [
        ("Research & Understand", "Analyze your goal and identify the key requirements.", "High"),
        ("Create a Roadmap", "Break the goal into smaller milestones.", "High"),
        ("Learning & Execution", "Work on the core activities required to achieve your goal.", "High"),
        ("Practice & Improve", "Evaluate progress and identify areas for improvement.", "Medium"),
        ("Review & Finalize", "Review outcomes and complete the final milestone.", "Medium"),
    ]

    st.markdown("### 🤖 AI Agent Workflow")
    c1, c2, c3 = st.columns(3)
    c1.info("🧠 Planning Agent\n\nBreaks the goal into structured steps.")
    c2.warning("🎯 Priority Agent\n\nOrganizes tasks by importance.")
    c3.success("💡 Recommendation Agent\n\nSuggests practical next actions.")

    st.markdown("### 📋 Your Action Plan")

    for i, (task, desc, priority) in enumerate(tasks):
        with st.expander(f"{i+1}. {task} — {priority} Priority", expanded=True):
            st.write(desc)
            st.checkbox(f"Mark completed: {task}", key=f"task_{i}")

    st.markdown("### 📈 Progress Tracker")
    completed = sum(st.session_state.get(f"task_{i}", False) for i in range(5))
    progress = completed / 5
    st.progress(progress)
    st.write(f"{completed} of 5 milestones completed ({int(progress*100)}%)")

    st.markdown("### 💡 Smart Recommendations")
    st.write("""
    - Focus on one milestone at a time.
    - Review your progress daily.
    - Adjust your plan if you fall behind.
    - Break complex activities into smaller tasks.
    - Maintain consistency rather than aiming for perfection.
    """)

    st.markdown("### 📊 Decision Summary")
    st.metric("Milestones", 5)
    st.metric("Timeline", f"{days} days")
    st.metric("Difficulty", level)

st.markdown("---")
st.caption("TaskFlow AI | Intelligent Planning for a Smarter Future 🌍")
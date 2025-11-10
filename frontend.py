import streamlit as st
import requests
import random

# --- PAGE CONFIG ---
st.set_page_config(page_title="AI Course Recommender", layout="wide", page_icon="🤖")

# --- DARK & TECHY CSS WITH WHITE INPUT BOXES ---
st.markdown("""
<style>
body, .main {
    background: #0d1117;
    color: #c9d1d9;
    font-family: 'Courier New', monospace;
}
h1 {
    color: #00fff7;
    text-align: center;
    font-weight: 900;
    text-shadow: 0 0 10px #00fff7, 0 0 20px #00fff7;
}
.stButton>button {
    background: linear-gradient(90deg, #00c6ff, #0072ff);
    color: white;
    font-weight: bold;
    border-radius: 12px;
    padding: 10px 25px;
    font-size: 16px;
    box-shadow: 0 0 10px #00c6ff;
}
.stTextInput>div>div>input, 
.stTextArea>div>div>textarea, 
.stNumberInput>div>div>input {
    border-radius: 8px;
    background-color: #ffffff;
    color: #000000;
    padding: 8px;
    border: 1px solid #30363d;
}
.css-1aumxhk {color: #00fff7;}
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.markdown("<h1>🤖 AI-Powered Course Recommendation</h1>", unsafe_allow_html=True)
st.markdown("---")

# --- QUIZ SECTION ---
def course_quiz():
    st.header("🎯 Career Interest Quiz")
    st.write("Answer a few quick questions to get personalized course recommendations!")

    questions = [
        ("Do you enjoy solving logical problems?", "AI & ML"),
        ("Do you like building websites or web apps?", "Full Stack Development"),
        ("Are you interested in securing networks and ethical hacking?", "Cybersecurity"),
        ("Do you enjoy analyzing numbers and patterns?", "Data Science"),
        ("Are you fascinated by cryptocurrency or smart contracts?", "Blockchain"),
        ("Do you love writing efficient, optimized code?", "Software Engineering")
    ]

    answers = {}
    for q, course in questions:
        answers[course] = st.radio(q, ["Yes", "No"], key=course)

    if st.button("🧩 Get Quiz Recommendation"):
        recommended = [course for course, ans in answers.items() if ans == "Yes"]
        if recommended:
            st.success(f"✨ Based on your answers, you might enjoy: {', '.join(recommended)}")
        else:
            st.warning("Please select at least one 'Yes' to get a recommendation!")

course_quiz()
st.markdown("---")

# --- MODEL PREDICTION SECTION ---
st.header("🤖 Model-Based Course Prediction")

with st.container():
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("👤 Name")
        skills = st.text_area("💻 Skills (comma-separated)")
        interests = st.text_area("🌐 Interests (comma-separated)")
    with col2:
        cgpa = st.number_input("🎓 CGPA", min_value=0.0, max_value=10.0, step=0.1)
        aptitude = st.slider("🧠 Aptitude", 0, 100, 50)
        problem_solving = st.slider("🛠 Problem-Solving Skills", 0, 100, 50)

if st.button("🚀 Get AI Recommendation"):
    if skills and interests:
        try:
            response = requests.post(
                "http://127.0.0.1:5000/predict",
                json={
                    "skills": skills,
                    "interests": interests,
                    "aptitude": aptitude,
                    "problem_solving": problem_solving,
                    "cgpa": cgpa
                }
            )
            if response.status_code == 200:
                data = response.json()
                course = data.get("RecommendedCourse", "N/A")
                explanation = data.get("Explanation", "No explanation provided.")
                st.markdown(f"""
                <div style="background-color:#161b22;padding:25px;border-radius:15px;
                            box-shadow: 0 0 20px #00fff7, 0 0 30px #00c6ff;">
                    <h2 style="color:#00fff7;text-align:center;text-shadow:0 0 10px #00fff7;">
                        ✅ Recommended Course: {course}
                    </h2>
                    <p style="color:#c9d1d9;font-size:16px;text-align:center;">
                        💡 Why: {explanation}
                    </p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.error("❌ Something went wrong! Check if backend (Flask) is running.")
        except Exception as e:
            st.error(f"⚠️ Could not connect to backend: {e}")
    else:
        st.warning("⚠️ Please fill all required fields (skills & interests).")

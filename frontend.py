import streamlit as st
import requests

# --- PAGE CONFIG ---
st.set_page_config(page_title="AI Course Recommender", layout="wide", page_icon="🤖")

# --- DARK & TECHY CSS WITH WHITE INPUT BOXES ---
st.markdown("""
<style>
/* Background dark gradient */
body, .main {
    background: #0d1117;
    color: #c9d1d9;
    font-family: 'Courier New', monospace;
}

/* Neon glowing title */
h1 {
    color: #00fff7;
    text-align: center;
    font-weight: 900;
    text-shadow: 0 0 10px #00fff7, 0 0 20px #00fff7;
}

/* Neon button */
.stButton>button {
    background: linear-gradient(90deg, #00c6ff, #0072ff);
    color: white;
    font-weight: bold;
    border-radius: 12px;
    padding: 10px 25px;
    font-size: 16px;
    box-shadow: 0 0 10px #00c6ff;
}

/* White input boxes */
.stTextInput>div>div>input, 
.stTextArea>div>div>textarea, 
.stNumberInput>div>div>input {
    border-radius: 8px;
    background-color: #ffffff;
    color: #000000;
    padding: 8px;
    border: 1px solid #30363d;
}

/* Slider customization for dark theme */
.css-1aumxhk {color: #00fff7;}
</style>
""", unsafe_allow_html=True)

# --- TITLE ---
st.markdown("<h1>🤖 AI-Powered Course Recommendation</h1>", unsafe_allow_html=True)
st.markdown("---")

# --- INPUT FIELDS ---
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

st.markdown("---")

# --- BUTTON & RESULT ---
if st.button("🚀 Get Recommendation"):
    if skills and interests:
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
            course = data.get("RecommendedCourse")
            explanation = data.get("Explanation")
            
            # Neon result card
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
            st.error("❌ Something went wrong! Check backend.")
    else:
        st.warning("⚠️ Please enter skills and interests.")

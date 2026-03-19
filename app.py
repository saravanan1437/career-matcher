import streamlit as st
import random
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(page_title="AI Career Matcher System", page_icon="🎯", layout="wide")

# --- Custom CSS (Cyber-Cyan Theme) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
    
    html, body, [class*="css"]  {
        font-family: 'Outfit', sans-serif;
        background-color: #050b14;
        color: #e0f2fe;
    }
    
    .stApp {
        background: radial-gradient(circle at top, #0d1b2a, #050b14);
    }
    
    h1, h2, h3 {
        color: #00f0ff !important;
        text-shadow: 0 0 10px rgba(0, 240, 255, 0.5);
    }
    
    .stButton>button {
        background: linear-gradient(45deg, #00f0ff, #0066ff);
        color: white;
        border: none;
        box-shadow: 0 0 15px rgba(0, 240, 255, 0.4);
        border-radius: 8px;
        transition: 0.3s;
        font-weight: 600;
        width: 100%;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 0 25px rgba(0, 240, 255, 0.6);
        color: white;
    }
    
    .glass-card {
        background: rgba(16, 25, 40, 0.6);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(0, 240, 255, 0.2);
        border-radius: 16px;
        padding: 25px;
        margin-bottom: 20px;
        box-shadow: 0 8px 32px 0 rgba(0,0,0,0.37);
    }
    
    .metric-box {
        background: rgba(0, 240, 255, 0.1);
        border-left: 4px solid #00f0ff;
        padding: 15px;
        border-radius: 5px;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# --- Enhanced Career Database (With Job Market Trends) ---
CAREER_DATABASE = [
    {
        "name": "Cloud Architect",
        "stream_match": ["Science (PCM)", "Computer Science"],
        "skills": ["Programming", "Cloud Computing", "Research"],
        "interests": ["Technology", "Business"],
        "reasoning": "With your PCM background and tech focus, you are built for complex systems architecture.",
        "roadmap": ["AWS/Azure Fundamentals", "Networking Certification", "Terraform Mastery"],
        "daily_tasks": "Designing infrastructure layouts, monitoring cloud performance, and securing data.",
        "alternative_path": "System Administrator or DevOps Engineer.",
        "growth_prospects": "24% Annually",
        "avg_salary": "$140,000 / ₹15-25 LPA",
        "recommended_courses": ["AWS Cloud Practitioner", "Azure Fundamentals (AZ-900)"],
        "ideal_skills": {"Programming": 80, "Research": 60, "Cloud Computing": 95, "Data Science": 40}
    },
    {
        "name": "Full-Stack AI Developer",
        "stream_match": ["Science (PCM)", "Computer Science"],
        "skills": ["Programming", "Python/AI", "Web Dev"],
        "interests": ["Technology", "Gaming"],
        "reasoning": "Combining deep AI knowledge with web development makes you a 'unicorn' in the job market.",
        "roadmap": ["Advanced React", "Machine Learning in Python", "MLOps Fundamentals"],
        "daily_tasks": "Developing smart web apps, training LLMs, and building APIs.",
        "alternative_path": "ML Engineer or Backend Architect.",
        "growth_prospects": "35% Annually",
        "avg_salary": "$160,000 / ₹18-30 LPA",
        "recommended_courses": ["DeepLearning.AI Specialization", "Full Stack Open (Helsinki)"],
        "ideal_skills": {"Programming": 95, "Research": 75, "Python/AI": 90, "Web Dev": 85}
    },
    {
        "name": "Cybersecurity Expert",
        "stream_match": ["Science (PCM)", "Computer Science"],
        "skills": ["Cybersecurity", "Programming", "Research"],
        "interests": ["Technology", "Law"],
        "reasoning": "With your interest in security and logical strengths, protecting digital frontiers is your calling.",
        "roadmap": ["CompTIA Security+", "Ethical Hacking Cert", "CEH v12"],
        "daily_tasks": "Penetration testing, network monitoring, and threat analysis.",
        "alternative_path": "Network Security Admin or Forensic Analyst.",
        "growth_prospects": "33% Annually",
        "avg_salary": "$120,000 / ₹12-20 LPA",
        "recommended_courses": ["Google Cybersecurity", "IBM Cybersecurity Analyst"],
        "ideal_skills": {"Programming": 70, "Cybersecurity": 95, "Research": 85, "Analytical": 90}
    },
    {
        "name": "Biotech Researcher",
        "stream_match": ["Science (PCB)"],
        "skills": ["Research", "Biotech", "Genetics"],
        "interests": ["Healthcare", "Environment"],
        "reasoning": "Your PCB background and research interest make you ideal for advancing medical science.",
        "roadmap": ["B.Sc Biotech", "Lab Techniques Cert", "Molecular Biology Specialization"],
        "daily_tasks": "Conducting gene experiments, analyzing protein data, and writing papers.",
        "alternative_path": "Genetics Counselor or Quality Control.",
        "growth_prospects": "18% Annually",
        "avg_salary": "$90,000 / ₹8-15 LPA",
        "recommended_courses": ["Biology and Genetics on edX", "Bioinformatics on Coursera"],
        "ideal_skills": {"Research": 95, "Biotech": 90, "Genetics": 85, "Programming": 40}
    },
    {
        "name": "Financial Risk Analyst",
        "stream_match": ["Commerce"],
        "skills": ["Financial Modeling", "Data Science", "Research"],
        "interests": ["Business", "Technology"],
        "reasoning": "Your commerce background and analytical traits are perfect for managing market risks.",
        "roadmap": ["FRM Certification", "Advanced Excel", "Python for Finance"],
        "daily_tasks": "Forecasting market trends, assessing credit risks, reporting.",
        "alternative_path": "Investment Banker or Audit Manager.",
        "growth_prospects": "15% Annually",
        "avg_salary": "$100,000 / ₹10-18 LPA",
        "recommended_courses": ["Financial Markets by Yale", "Risk Management on Udemy"],
        "ideal_skills": {"Financial Modeling": 90, "Data Science": 75, "Research": 85, "Programming": 60}
    }
]

# --- App State Management ---
if 'step' not in st.session_state:
    st.session_state.step = 0
if 'user_data' not in st.session_state:
    st.session_state.user_data = {}

def next_step(): st.session_state.step += 1
def restart_app():
    st.session_state.step = 0
    st.session_state.user_data = {}

# --- Helper Functions ---
def get_subjects_by_stream(stream):
    subjects = {"English": 0}
    if stream == "Science (PCM)": subjects.update({"Physics": 0, "Chemistry": 0, "Mathematics": 0, "Computer Science": 0})
    elif stream == "Science (PCB)": subjects.update({"Physics": 0, "Chemistry": 0, "Biology": 0, "Psychology": 0})
    elif stream == "Computer Science": subjects.update({"Mathematics": 0, "Computer Science": 0, "Physics": 0, "Information Tech": 0})
    elif stream == "Commerce": subjects.update({"Accountancy": 0, "Business Studies": 0, "Economics": 0, "Mathematics": 0})
    else: subjects.update({"History": 0, "Political Science": 0, "Geography": 0, "Sociology": 0})
    return list(subjects.keys())

def get_skills_by_stream(stream):
    if stream == "Computer Science": return ["Web Dev", "Python/AI", "Cybersecurity", "Cloud Computing"]
    elif "Science" in stream: return ["Astrophysics", "Biotech", "Genetics", "Neuroscience"]
    elif stream == "Commerce": return ["Financial Modeling", "Accounting", "Marketing"]
    else: return ["Writing", "Design", "Public Speaking"]

# --- UI Layout ---
st.title("AI Student Career Matcher ✨")
st.markdown("*Advanced Neural Mapping System for Career Prediction*")

st.progress(st.session_state.step / 4)

# ==================== STEP 0 ====================
if st.session_state.step == 0:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.header("Step 1: Academic Background")
    
    stream = st.selectbox("What was your 12th Grade Stream?", 
                          ["Select Stream", "Science (PCM)", "Science (PCB)", "Computer Science", "Commerce"])
    st.session_state.user_data['stream'] = stream
    
    if st.button("Initialize Engine →"):
        if stream != "Select Stream":
            next_step()
            st.rerun()
        else:
            st.error("⚠️ Stream selection is required for neural mapping.")
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== STEP 1 ====================
elif st.session_state.step == 1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.header("Step 2: Academic Performance")
    
    subjects = get_subjects_by_stream(st.session_state.user_data['stream'])
    marks_data = {}
    
    cols = st.columns(2)
    for i, sub in enumerate(subjects):
        with cols[i % 2]:
            marks_data[sub] = st.slider(f"{sub} Marks (%)", 0, 100, 50)
            
    st.session_state.user_data['academic_marks'] = marks_data
    
    if st.button("Next: Competency Matrix →"):
        next_step()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== STEP 2 ====================
elif st.session_state.step == 2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.header("Step 3: Competency & Interests Matrix")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("General Proficiency")
        prog = st.slider("Programming/Logic", 0, 100, 50)
        research = st.slider("Research/Analysis", 0, 100, 50)
        st.session_state.user_data['skills'] = {"Programming": prog, "Research": research, "Data Science": research}
        
    with col2:
        st.subheader("Domain Expertise")
        spec_skills_options = get_skills_by_stream(st.session_state.user_data['stream'])
        selected_spec_skills = st.multiselect("Select your specialized fields", spec_skills_options)
        for skill in selected_spec_skills:
             st.session_state.user_data['skills'][skill] = 85
             
        interests = st.multiselect("Core Interests", ["Technology", "Business", "Healthcare", "Gaming", "Law"])
        st.session_state.user_data['interests'] = interests
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🚀 Execute Neural Career Matching Analysis"):
        next_step()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== STEP 3 (FINAL YEAR PROJECT DASHBOARD) ====================
elif st.session_state.step == 3:
    st.header("AI Diagnostic Complete: Your Future Path")
    
    data = st.session_state.user_data
    results = []
    
    for career in CAREER_DATABASE:
        score = 0
        if data['stream'] not in career['stream_match']: continue
            
        # Match Calculations
        user_skills = data.get('skills', {})
        skill_intersect = set(user_skills.keys()) & set(career['skills'])
        if skill_intersect:
            score += (sum(user_skills[s] for s in skill_intersect) / len(skill_intersect)) / 100
            
        if set(data.get('interests', [])) & set(career['interests']): score += 1
            
        marks = data.get('academic_marks', {})
        if marks: score += sum(marks.values()) / (len(marks) * 100)
            
        match_percent = round((score / 3) * 100)
        if match_percent > 30: results.append({**career, "match_percent": match_percent})
            
    results.sort(key=lambda x: x['match_percent'], reverse=True)
    
    if not results:
        st.warning("Insufficient match data. Please restart and ensure all fields are thoughtfully configured.")
        if st.button("Restart Engine"): restart_app(); st.rerun()
        st.stop()
        
    top_match = results[0]
    
    # --- Advanced UI Layout ---
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader(f"🏆 Top Match: {top_match['name']} ({top_match['match_percent']}%)")
    st.write(f"*{top_match['reasoning']}*")
    
    # Visual Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Average Starting Salary", top_match['avg_salary'])
    col2.metric("YoY Market Growth", top_match['growth_prospects'])
    col3.metric("AI Confidence Score", f"{top_match['match_percent']}%", "+ High Alignment")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Tabbed Interface
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Skill Mapping Analysis", "🗺️ Action Roadmap", "💼 Job Market Trends", "🤖 AI Interview Prep"])
    
    with tab1:
        st.markdown('### Competency Radar Comparison')
        st.write("This chart compares your current declared skills against the industry baseline for this role.")
        
        ideal_skills = top_match.get('ideal_skills', {})
        labels = list(ideal_skills.keys())
        ideal_vals = list(ideal_skills.values())
        user_vals = [data.get('skills', {}).get(lbl, 40) for lbl in labels]
        
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(r=ideal_vals, theta=labels, fill='toself', name='Industry Requirement', marker_color='#0066ff'))
        fig.add_trace(go.Scatterpolar(r=user_vals, theta=labels, fill='toself', name='Your Current Level', marker_color='#00f0ff'))
        fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100])), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color="white")
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.markdown("### Certified Learning Trajectory")
        for i, step in enumerate(top_match['roadmap']):
            st.markdown(f'<div class="metric-box"><b>Phase {i+1}:</b> {step}</div>', unsafe_allow_html=True)
            
        st.markdown("#### Top Tier Courses")
        for c in top_match['recommended_courses']:
             st.write(f"- 🎓 {c}")

    with tab3:
        st.markdown("### Global Market Trajectory")
        st.write(f"The demand for **{top_match['name']}** roles is currently surging at {top_match['growth_prospects']}. The daily operational mechanics involve:")
        st.info(top_match['daily_tasks'])
        st.write("**Pivot / Safety Plan:**")
        st.success(f"With these skills, you can easily pivot to: {top_match['alternative_path']}")

    with tab4:
        st.markdown("### Behavioral Interview Emulation")
        st.write("Based on this profile, expect questions like:")
        st.markdown("> *💬 Tell me about a time you had to deal with ambiguous data while building a system.*")
        st.markdown("> *💬 How do you keep up with the rapid pace of change in this industry?*")
        st.button("Start Mock Interview (Coming Soon)")
        
    st.markdown("<hr>", unsafe_allow_html=True)
    cols = st.columns(2)
    with cols[0]:
        # Generating a simulated PDF report content
        report_content = f"CAREER DIAGNOSTIC REPORT\nName: Student\nMatch: {top_match['name']}\nGrowth: {top_match['growth_prospects']}"
        st.download_button(label="📄 Download Official PDF Report", data=report_content, file_name="Career_Analysis_Report.txt", mime="text/plain")
    with cols[1]:
        if st.button("Start Over"):
            restart_app()
            st.rerun()

    # Smaller secondary matches
    if len(results) > 1:
        st.markdown("### 🥈 Alternate Highly-Ranked Outcomes")
        for r in results[1:3]:
            st.markdown(f'<div class="metric-box"><b>{r["name"]}</b> - {r["match_percent"]}% Match ({r["growth_prospects"]} Growth)</div>', unsafe_allow_html=True)

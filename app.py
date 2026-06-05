import streamlit as st
import json
from matcher import analyze_resume

st.set_page_config(page_title="AI Resume Matcher", layout="wide")

st.title("📄 AI Resume Matcher")
st.write("Compare your resume with a job description and get AI-powered insights.")

# Inputs
resume_text = st.text_area("Paste Your Resume", height=220)
job_description = st.text_area("Paste Job Description", height=220)

if st.button("Analyze Match"):

    if not resume_text.strip() or not job_description.strip():
        st.warning("Please fill both fields.")
    else:
        with st.spinner("Analyzing your profile..."):
            result = analyze_resume(resume_text, job_description)

        try:
            data = json.loads(result)

            # ---------------- SCORE SECTION ----------------
            st.markdown("## 📊 Match Score")
            col1, col2 = st.columns([1, 3])

            with col1:
                st.metric(label="Match %", value=f"{data['match_score']}%")

            with col2:
                st.progress(int(data["match_score"]))

            # ---------------- SKILLS SECTION ----------------
            st.markdown("## 🧠 Skills Analysis")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### 🟢 Matching Skills")
                for skill in data["matching_skills"]:
                    st.success(skill)

            with col2:
                st.markdown("### 🔴 Missing Skills")
                for skill in data["missing_skills"]:
                    st.error(skill)

            # ---------------- STRENGTHS ----------------
            st.markdown("## 💪 Strengths")
            for s in data["strengths"]:
                st.info(s)

            # ---------------- SUGGESTIONS ----------------
            st.markdown("## 🚀 Improvement Suggestions")
            for s in data["improvement_suggestions"]:
                st.warning(s)

        except Exception:
            st.error("Failed to parse AI response")
            st.write(result)
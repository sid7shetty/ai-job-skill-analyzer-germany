import streamlit as st
import pandas as pd
import plotly.express as px

from src.extract_skills import (
    extract_skills,
    get_missing_skills,
    categorize_skills,
    count_skills_across_jobs,
)


st.set_page_config(
    page_title="AI Job Skill Analyzer Germany",
    page_icon="🤖",
    layout="wide",
)


DEFAULT_CV_SKILLS = """Python
SQL
Pandas
NumPy
Scikit-learn
Machine Learning
Computer Vision
OpenCV
PyTorch
Jupyter
Git
Streamlit
FastAPI
Docker"""


st.title("AI Job Skill Analyzer for Germany")
st.write(
    "Paste a job description and compare required AI/ML skills with your current CV skills."
)

tab1, tab2 = st.tabs(["Single Job Analyzer", "Multiple Job Skill Trends"])


with tab1:
    st.subheader("Analyze one job description")

    col1, col2 = st.columns(2)

    with col1:
        job_description = st.text_area(
            "Paste job description here",
            height=350,
            placeholder="Paste AI/ML/Data Science internship or working student job description...",
        )

    with col2:
        cv_skills_text = st.text_area(
            "Your CV skills",
            value=DEFAULT_CV_SKILLS,
            height=350,
        )

    if st.button("Analyze Job", type="primary"):
        if not job_description.strip():
            st.error("Paste a job description first. The app is not psychic. Sadly.")
        else:
            job_skills = extract_skills(job_description)
            cv_skills = [
                skill.strip()
                for skill in cv_skills_text.splitlines()
                if skill.strip()
            ]
            missing_skills = get_missing_skills(job_skills, cv_skills)
            categorized = categorize_skills(job_skills)

            st.divider()

            metric_col1, metric_col2, metric_col3 = st.columns(3)

            with metric_col1:
                st.metric("Skills Found in Job", len(job_skills))

            with metric_col2:
                matched_count = len(job_skills) - len(missing_skills)
                st.metric("Skills Already in CV", matched_count)

            with metric_col3:
                match_score = 0
                if job_skills:
                    match_score = round((matched_count / len(job_skills)) * 100, 1)
                st.metric("CV Match Score", f"{match_score}%")

            st.subheader("Skills found in job description")
            if job_skills:
                st.success(", ".join(job_skills))
            else:
                st.warning("No known skills found. Add more skills to the database.")

            st.subheader("Missing skills to consider adding truthfully")
            if missing_skills:
                st.error(", ".join(missing_skills))
            else:
                st.success("No missing skills found. Suspiciously competent. Nice.")

            st.subheader("Skills by category")
            if categorized:
                for category, skills in categorized.items():
                    st.write(f"**{category}:** {', '.join(skills)}")
            else:
                st.info("No categories detected.")

            if job_skills:
                chart_data = pd.DataFrame(
                    {
                        "Skill": job_skills,
                        "Status": [
                            "Missing" if skill in missing_skills else "In CV"
                            for skill in job_skills
                        ],
                    }
                )

                fig = px.histogram(
                    chart_data,
                    x="Skill",
                    color="Status",
                    title="Job Skills vs CV Coverage",
                )
                st.plotly_chart(fig, use_container_width=True)


with tab2:
    st.subheader("Analyze skill trends from multiple job descriptions")

    st.write(
        "Paste multiple job descriptions separated by this line: ==="
    )

    multiple_jobs_text = st.text_area(
        "Paste multiple job descriptions",
        height=400,
        placeholder="Job description 1...\n===\nJob description 2...\n===\nJob description 3...",
    )

    if st.button("Analyze Skill Trends"):
        if not multiple_jobs_text.strip():
            st.error("Paste at least one job description. Empty data produces empty sadness.")
        else:
            job_descriptions = [
                jd.strip()
                for jd in multiple_jobs_text.split("===")
                if jd.strip()
            ]

            skill_counter = count_skills_across_jobs(job_descriptions)

            if not skill_counter:
                st.warning("No skills found across these job descriptions.")
            else:
                trend_df = pd.DataFrame(
                    skill_counter.items(),
                    columns=["Skill", "Frequency"],
                ).sort_values(by="Frequency", ascending=False)

                st.subheader("Most requested skills")
                st.dataframe(trend_df, use_container_width=True)

                fig = px.bar(
                    trend_df,
                    x="Skill",
                    y="Frequency",
                    title="Skill Frequency Across Job Descriptions",
                )
                st.plotly_chart(fig, use_container_width=True)
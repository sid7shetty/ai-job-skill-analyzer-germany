# AI Job Skill Analyzer for Germany

## Overview

This project is a Streamlit-based NLP tool that analyzes AI, Machine Learning, Data Science, and Computer Vision job descriptions in Germany.

It extracts required technical skills, compares them with a candidate's CV skills, identifies missing ATS keywords, and visualizes skill demand trends across multiple job descriptions.

## Features

- Extracts AI/ML/Data Science skills from job descriptions
- Compares job requirements with CV skills
- Calculates CV-job match score
- Highlights missing ATS keywords
- Groups skills by category
- Analyzes skill frequency across multiple job descriptions
- Interactive Streamlit dashboard

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- Scikit-learn
- Regex-based NLP

## Project Structure

```text
ai-job-skill-analyzer-germany/
│
├── app.py
├── requirements.txt
├── README.md
├── src/
│   ├── __init__.py
│   └── extract_skills.py
├── data/
└── screenshots/
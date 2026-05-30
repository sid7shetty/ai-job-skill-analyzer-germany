import re
from collections import Counter


SKILL_ALIASES = {
    "Python": ["python", "py"],
    "SQL": ["sql", "mysql", "postgresql", "postgres", "sqlite"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
    "PyTorch": ["pytorch", "torch"],
    "TensorFlow": ["tensorflow", "keras"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning", "neural network", "neural networks"],
    "NLP": ["nlp", "natural language processing"],
    "Computer Vision": ["computer vision", "cv", "image processing"],
    "OpenCV": ["opencv", "cv2"],
    "LLM": ["llm", "large language model", "large language models"],
    "RAG": ["rag", "retrieval augmented generation"],
    "Generative AI": ["generative ai", "genai", "generative artificial intelligence"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Data Science": ["data science"],
    "Data Visualization": ["data visualization", "visualization", "dashboards", "dashboard"],
    "Matplotlib": ["matplotlib"],
    "Plotly": ["plotly"],
    "Power BI": ["power bi", "powerbi"],
    "Tableau": ["tableau"],
    "FastAPI": ["fastapi"],
    "Flask": ["flask"],
    "Streamlit": ["streamlit"],
    "Docker": ["docker", "containerization"],
    "Git": ["git", "github", "version control"],
    "Linux": ["linux", "ubuntu"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure", "microsoft azure"],
    "GCP": ["gcp", "google cloud"],
    "Jupyter": ["jupyter", "jupyter notebook", "notebooks"],
    "Excel": ["excel", "microsoft excel"],
    "Statistics": ["statistics", "statistical analysis"],
    "A/B Testing": ["a/b testing", "ab testing"],
    "APIs": ["api", "apis", "rest api", "restful"],
    "MLOps": ["mlops", "model deployment", "model monitoring"],
    "ETL": ["etl", "data pipeline", "data pipelines"],
}


CATEGORY_MAP = {
    "Programming": ["Python", "SQL"],
    "Data Science": [
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "Machine Learning",
        "Statistics",
        "Data Analysis",
        "Data Science",
    ],
    "Deep Learning and AI": [
        "PyTorch",
        "TensorFlow",
        "Deep Learning",
        "NLP",
        "Computer Vision",
        "OpenCV",
        "LLM",
        "RAG",
        "Generative AI",
    ],
    "Visualization": [
        "Data Visualization",
        "Matplotlib",
        "Plotly",
        "Power BI",
        "Tableau",
        "Excel",
    ],
    "Backend and Apps": [
        "FastAPI",
        "Flask",
        "Streamlit",
        "APIs",
    ],
    "Tools and Cloud": [
        "Docker",
        "Git",
        "Linux",
        "AWS",
        "Azure",
        "GCP",
        "Jupyter",
        "MLOps",
        "ETL",
    ],
}


def normalize_text(text: str) -> str:
    text = text.lower()
    text = text.replace("/", " ")
    text = text.replace("-", " ")
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_skills(text: str) -> list[str]:
    normalized_text = normalize_text(text)
    found_skills = []

    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            pattern = r"\b" + re.escape(alias.lower()) + r"\b"
            if re.search(pattern, normalized_text):
                found_skills.append(skill)
                break

    return sorted(set(found_skills))


def get_missing_skills(job_skills: list[str], cv_skills: list[str]) -> list[str]:
    cv_set = {skill.lower().strip() for skill in cv_skills}
    missing = []

    for skill in job_skills:
        if skill.lower() not in cv_set:
            missing.append(skill)

    return sorted(missing)


def categorize_skills(skills: list[str]) -> dict[str, list[str]]:
    categorized = {}

    for category, category_skills in CATEGORY_MAP.items():
        matched = [skill for skill in skills if skill in category_skills]
        if matched:
            categorized[category] = matched

    return categorized


def count_skills_across_jobs(job_descriptions: list[str]) -> Counter:
    counter = Counter()

    for jd in job_descriptions:
        skills = extract_skills(jd)
        counter.update(skills)

    return counter
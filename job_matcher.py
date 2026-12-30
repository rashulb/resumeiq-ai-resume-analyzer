import pandas as pd
import re
import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics.pairwise import cosine_similarity
from text_cleaner import clean_text as clean_skill

JOBS_FILE = os.path.join(os.path.dirname(__file__), "data", "job_roles.csv")
TRAINING_FILE = os.path.join(os.path.dirname(__file__), "training_data", "training_data.csv")
MODEL_FILE = os.path.join(os.path.dirname(__file__), "resume_classifier_model.pkl")


def get_trained_classifier():
    if os.path.exists(MODEL_FILE):
        return joblib.load(MODEL_FILE)
    if os.path.exists(TRAINING_FILE):
        df_train = pd.read_csv(TRAINING_FILE).dropna(subset=["Resume Text", "Job Role"])
        model = Pipeline([
            ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1, 2))),
            ("clf", LogisticRegression(max_iter=1000))
        ])
        model.fit(df_train["Resume Text"], df_train["Job Role"])
        joblib.dump(model, MODEL_FILE)
        return model
    return None


def load_jobs():
    df = pd.read_csv(JOBS_FILE).fillna("")
    required_columns = ["Job Title", "Category", "Required Skills", "Education Requirement", "Experience Years", "Salary Range"]
    for column in required_columns:
        if column not in df.columns:
            df[column] = ""
    return df


def clean_text(text):
    if text is None:
        return ""
    text = str(text).lower().replace("|", " ").replace(",", " ").replace("/", " ")
    text = re.sub(r"[^a-z0-9+#.\\s]", " ", text)
    return re.sub(r"\\s+", " ", text).strip()


def create_job_text(row):
    title = clean_text(row["Job Title"])
    category = clean_text(row["Category"])
    return " ".join([title, title, category, category, clean_text(row["Required Skills"]), clean_text(row["Education Requirement"]), clean_text(row["Experience Years"])])


def normalize_skill(skill):
    return clean_skill(str(skill))


def extract_required_skills(skill_string):
    if not skill_string:
        return []
    values = str(skill_string).replace("HTML/CSS", "HTML|CSS").split("|")
    return [normalize_skill(value) for value in values if normalize_skill(value)]


def calculate_skill_match(resume_skills, required_skills):
    resume_set = {normalize_skill(skill) for skill in resume_skills if normalize_skill(skill)}
    required_set = {normalize_skill(skill) for skill in required_skills if normalize_skill(skill)}
    if not required_set:
        return 0.0, [], []
    matched = sorted(resume_set & required_set)
    missing = sorted(required_set - resume_set)
    return len(matched) / len(required_set) * 100, matched, missing


def match_jobs(resume_text, resume_skills=None, preferred_jobs=None):
    df = load_jobs()
    resume_skills = resume_skills or []
    preferred_jobs = preferred_jobs or []
    model = get_trained_classifier()
    predicted_role = model.predict([resume_text])[0] if model and resume_text else None
    df["job_text"] = df.apply(create_job_text, axis=1)
    combined = clean_text(resume_text) + " " + " ".join(clean_text(skill) for skill in resume_skills)
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
    matrix = vectorizer.fit_transform([combined] + df["job_text"].tolist())
    df["cosine_score"] = cosine_similarity(matrix[0], matrix[1:]).flatten() * 100
    scores, matched_list, missing_list = [], [], []
    for _, row in df.iterrows():
        score, matched, missing = calculate_skill_match(resume_skills, extract_required_skills(row["Required Skills"]))
        scores.append(score)
        matched_list.append(matched)
        missing_list.append(missing)
    df["skill_score"] = scores
    df["Matched Skills"] = matched_list
    df["Missing Skills"] = missing_list
    df["final_score"] = df["cosine_score"] * 0.70 + df["skill_score"] * 0.30
    if predicted_role:
        df.loc[df["Job Title"].str.lower() == predicted_role.lower(), "final_score"] += 5.0
    df["Match Score"] = df["final_score"]
    if preferred_jobs:
        selected = [clean_text(job) for job in preferred_jobs]
        df = df[df["Job Title"].apply(clean_text).isin(selected)].copy()
    return df.sort_values(by="final_score", ascending=False).reset_index(drop=True)

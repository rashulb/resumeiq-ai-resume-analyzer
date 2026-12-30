import pandas as pd
import re
import os
from text_cleaner import clean_text

SKILLS_FILE = os.path.join(os.path.dirname(__file__), "data", "skills_list.csv")


def load_skills():
    df = pd.read_csv(SKILLS_FILE)
    df["Skill Name"] = df["Skill Name"].astype(str).str.lower().str.strip()
    df["Category"] = df["Category"].astype(str).str.strip()
    df["Skill Name"] = df["Skill Name"].apply(clean_text)
    return df


def extract_skills(text):
    skills_df = load_skills()
    text = text.lower()
    detected_skills = {}
    for _, row in skills_df.iterrows():
        skill = row["Skill Name"]
        category = row["Category"]
        pattern = r"(?<!\\w)" + re.escape(skill) + r"(?!\\w)"
        if re.search(pattern, text):
            if category not in detected_skills:
                detected_skills[category] = []
            if skill not in detected_skills[category]:
                detected_skills[category].append(skill)
    return detected_skills

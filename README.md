# AI Resume Analyzer

An AI-powered resume analysis and job-role matching platform built with Python and Streamlit.

## Features
- Upload PDF and DOCX resumes
- Extract and clean resume text
- Detect technical skills from a categorized skill dictionary
- Select preferred job roles
- Compare resume content and skills with job requirements
- Identify matched and missing skills
- Display a learning roadmap based on skill gaps

## Technology Stack
Python, Streamlit, pypdf, python-docx, Pandas, regular expressions, and scikit-learn.

## Project Structure
```text
.
├── app.py
├── resume_reader.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── requirements.txt
├── data/
│   ├── job_roles.csv
│   └── skills_list.csv
├── training_data/
│   └── training_data.csv
└── reports/
    └── Project_Report.md
```

## Run Locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Author
Rashul Bijalwan — B.Tech, Manipal Institute of Technology

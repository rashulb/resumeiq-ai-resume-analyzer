# AI Resume Analyzer — Project Report

## 1. Introduction
The AI Resume Analyzer is a Python and Streamlit application designed to analyze resumes and provide job-role-oriented insights. It accepts PDF or DOCX resumes, extracts text, normalizes it, detects skills, and compares those skills with job-role requirements.

## 2. Problem Statement
Manual comparison between a resume and multiple job descriptions can be time-consuming. Candidates may also find it difficult to identify missing skills for a target role.

## 3. Objectives
1. Accept PDF and DOCX resumes.
2. Extract readable text.
3. Clean and normalize text.
4. Detect and categorize technical skills.
5. Allow selection of target job roles.
6. Compare candidate skills with role requirements.
7. Identify missing skills and support a learning roadmap.

## 4. Architecture
```text
Resume Upload -> Text Extraction -> Text Cleaning -> Skill Extraction -> Job Matching -> Match Score / Skill Gaps -> Learning Roadmap
```

## 5. Technologies
Python, Streamlit, pypdf, python-docx, Pandas, and regular expressions.

## 6. Modules
- app.py: Streamlit interface and analysis workflow.
- resume_reader.py: PDF and DOCX text extraction.
- text_cleaner.py: normalization and whitespace cleanup.
- skill_extractor.py: dictionary-based skill detection.
- job_matcher.py: text similarity and required-skill overlap scoring.

## 7. Data Design
The skill dataset contains skill names and categories. The job-role dataset contains job title, category, required skills, education requirement, experience years, and salary range. Required skills are pipe-separated.

## 8. Implementation Status
The Streamlit UI, PDF/DOCX extraction, text cleaning, skill normalization, and skill extraction are implemented. Job matching and scoring are being developed; learning-roadmap generation and automated tests remain future work.

## 9. Matching Design
The skill overlap score is calculated as (matched required skills / total required skills) x 100. Text similarity and skill overlap are combined to rank roles. Missing skills are the required skills not found in the resume.

## 10. Limitations
The skill extractor depends on its dictionary; synonyms may be missed; scanned PDFs may require OCR; and a skill mention does not prove proficiency.

## 11. Future Scope
OCR, semantic skill matching, synonym detection, resume section classification, experience and education matching, explainable scores, personalized learning resources, automated reports, deployment, authentication, and tests.

## 12. Conclusion
The project establishes a resume-processing pipeline and a foundation for comparing detected skills with structured job-role data to provide job-match and skill-gap insights.

import streamlit as st

from resume_reader import extract_resume_text
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import match_jobs


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    font-size: 18px;
    color: #6b7280;
    margin-bottom: 30px;
}

.section-title {
    font-size: 24px;
    font-weight: 600;
    margin-top: 20px;
    margin-bottom: 15px;
}

.skill {
    display: inline-block;
    padding: 6px 12px;
    margin: 4px;
    border-radius: 20px;
    background-color: #eef2ff;
    color: #111827;
    font-size: 14px;
    font-weight: 500;
}

</style>
""", unsafe_allow_html=True)


if "analyzed" not in st.session_state:
    st.session_state.analyzed = False

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "cleaned_text" not in st.session_state:
    st.session_state.cleaned_text = ""

if "detected_skills" not in st.session_state:
    st.session_state.detected_skills = {}

if "job_matches" not in st.session_state:
    st.session_state.job_matches = None

if "selected_roles" not in st.session_state:
    st.session_state.selected_roles = []


with st.sidebar:

    st.title("📄 Resume AI")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📊 Analysis",
            "🎯 Job Matches",
            "🧠 Skill Gaps",
            "📚 Learning Roadmap"
        ]
    )

    st.divider()

    st.caption("AI Resume Analyzer")
    st.caption("Major Internship Project")


st.markdown(
    '<div class="main-title">📄 AI Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Upload your resume and discover how well your skills '
    'match your preferred job roles.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


if page == "🏠 Dashboard":

    st.markdown(
        '<div class="section-title">'
        '1. Upload Your Resume'
        '</div>',
        unsafe_allow_html=True
    )

    resume = st.file_uploader(
        "Upload your Resume",
        type=["pdf", "docx"],
        help="Supported formats: PDF and DOCX"
    )

    if resume:

        st.success(
            f"✅ Resume uploaded successfully: {resume.name}"
        )

        file_size = resume.size / 1024

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "File Type",
                resume.name.split(".")[-1].upper()
            )

        with col2:

            st.metric(
                "File Size",
                f"{file_size:.1f} KB"
            )

    st.markdown(
        '<div class="section-title">'
        '2. Select Your Preferred Job Roles'
        '</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Select the jobs you are interested in. "
        "Your resume will be compared against these roles."
    )

    roles = [
        "Data Analyst",
        "Machine Learning Engineer",
        "AI Engineer",
        "NLP Engineer",
        "Computer Vision Engineer",
        "Python Developer"
    ]

    selected_roles = []

    col1, col2, col3 = st.columns(3)

    for index, role in enumerate(roles):

        if index % 3 == 0:
            container = col1

        elif index % 3 == 1:
            container = col2

        else:
            container = col3

        with container:

            if st.checkbox(
                role,
                key=f"role_{index}"
            ):

                selected_roles.append(role)

    st.divider()

    analyze = st.button(
        "🔍 Analyze My Resume",
        type="primary",
        use_container_width=True
    )

    if analyze:

        if resume is None:

            st.warning(
                "⚠️ Please upload your resume first."
            )

        elif len(selected_roles) == 0:

            st.warning(
                "⚠️ Please select at least one preferred "
                "job role."
            )

        else:

            try:

                with st.spinner(
                    "Reading and analyzing your resume..."
                ):

                    resume_text = extract_resume_text(
                        resume
                    )

                    cleaned_text = clean_text(
                        resume_text
                    )

                    detected_skills = extract_skills(
                        cleaned_text
                    )

                    flat_skills = []

                    if isinstance(
                        detected_skills,
                        dict
                    ):

                        for category, skills in (
                            detected_skills.items()
                        ):

                            if isinstance(
                                skills,
                                list
                            ):

                                flat_skills.extend(
                                    skills
                                )

                            elif isinstance(
                                skills,
                                str
                            ):

                                flat_skills.append(
                                    skills
                                )

                    elif isinstance(
                        detected_skills,
                        list
                    ):

                        flat_skills = (
                            detected_skills
                        )

                    elif isinstance(
                        detected_skills,
                        str
                    ):

                        flat_skills = [
                            detected_skills
                        ]

                    flat_skills = list(
                        dict.fromkeys(
                            str(skill).strip()
                            for skill in flat_skills
                            if str(skill).strip()
                        )
                    )

                    job_matches = match_jobs(
                        cleaned_text,
                        flat_skills,
                        selected_roles
                    )

                    st.session_state.analyzed = True
                    st.session_state.resume_text = resume_text
                    st.session_state.cleaned_text = cleaned_text
                    st.session_state.detected_skills = detected_skills
                    st.session_state.job_matches = job_matches
                    st.session_state.selected_roles = selected_roles

                st.success(
                    "✅ Resume analyzed successfully!"
                )

                with st.expander(
                    "📄 View Extracted Resume Text"
                ):

                    st.text(
                        st.session_state.resume_text
                    )

                with st.expander(
                    "🧹 View Cleaned Resume Text"
                ):

                    st.text(
                        st.session_state.cleaned_text
                    )

                st.subheader(
                    "🧠 Skills Detected"
                )

                if st.session_state.detected_skills:

                    for category, skills in (
                        st.session_state.detected_skills.items()
                    ):

                        st.write(
                            f"### {category}"
                        )

                        if isinstance(
                            skills,
                            list
                        ):

                            for skill in skills:

                                st.markdown(
                                    f'<span class="skill">'
                                    f'{skill}'
                                    f'</span>',
                                    unsafe_allow_html=True
                                )

                        else:

                            st.markdown(
                                f'<span class="skill">'
                                f'{skills}'
                                f'</span>',
                                unsafe_allow_html=True
                            )

                        st.write("")

                else:

                    st.warning(
                        "No known skills were detected "
                        "from your resume."
                    )

            except Exception as error:

                st.error(
                    f"❌ Error while analyzing resume: "
                    f"{error}"
                )


elif page == "📊 Analysis":

    st.markdown(
        '<div class="section-title">'
        '📊 Resume Analysis'
        '</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.analyzed:

        st.info(
            "Upload and analyze your resume from "
            "the Dashboard first."
        )

    else:

        detected_skills = (
            st.session_state.detected_skills
        )

        total_skills = 0

        for skills in detected_skills.values():

            if isinstance(skills, list):

                total_skills += len(skills)

            elif isinstance(skills, str):

                total_skills += 1

        total_categories = len(
            detected_skills
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Skills Found",
                total_skills
            )

        with col2:

            st.metric(
                "Skill Categories",
                total_categories
            )

        with col3:

            if st.session_state.job_matches is not None:

                st.metric(
                    "Jobs Compared",
                    len(
                        st.session_state.job_matches
                    )
                )

            else:

                st.metric(
                    "Jobs Compared",
                    0
                )

        st.divider()

        st.subheader(
            "🧠 Detected Skills by Category"
        )

        if detected_skills:

            for category, skills in (
                detected_skills.items()
            ):

                if isinstance(
                    skills,
                    list
                ):

                    with st.expander(
                        f"{category} "
                        f"({len(skills)} skills)"
                    ):

                        for skill in skills:

                            st.write(
                                f"• {skill}"
                            )

                else:

                    with st.expander(
                        f"{category}"
                    ):

                        st.write(
                            f"• {skills}"
                        )

        else:

            st.warning(
                "No skills detected."
            )


elif page == "🎯 Job Matches":

    st.markdown(
        '<div class="section-title">'
        '🎯 Job Matches'
        '</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.analyzed:

        st.info(
            "Analyze your resume first from "
            "the Dashboard."
        )

    elif st.session_state.job_matches is None:

        st.warning(
            "No job matching results are available."
        )

    elif st.session_state.job_matches.empty:

        st.warning(
            "No matching job roles were found."
        )

    else:

        results = st.session_state.job_matches

        st.write(
            "**Your Preferred Job Roles:**"
        )

        st.write(
            ", ".join(
                st.session_state.selected_roles
            )
        )

        st.divider()

        best_match = results.iloc[0]

        st.subheader(
            "🏆 Best Fit"
        )

        st.markdown(
            f"## {best_match['Job Title']}"
        )

        match_score = float(
            best_match["Match Score"]
        )

        st.metric(
            "Overall Match",
            f"{match_score:.2f}%"
        )

        st.progress(
            min(
                max(
                    match_score / 100,
                    0.0
                ),
                1.0
            )
        )

        col1, col2 = st.columns(2)

        with col1:

            cosine_score = float(
                best_match["cosine_score"]
            )

            st.metric(
                "Cosine Similarity",
                f"{cosine_score:.2f}%"
            )

        with col2:

            skill_score = float(
                best_match["skill_score"]
            )

            st.metric(
                "Skill Match",
                f"{skill_score:.2f}%"
            )

        st.divider()

        st.write(
            f"**Category:** "
            f"{best_match['Category']}"
        )

        st.write(
            f"**Education Requirement:** "
            f"{best_match['Education Requirement']}"
        )

        st.write(
            f"**Experience:** "
            f"{best_match['Experience Years']} years"
        )

        st.write(
            f"**Salary Range:** "
            f"{best_match['Salary Range']}"
        )

        if best_match["Matched Skills"]:

            st.write(
                "✅ **Skills You Have:**"
            )

            st.write(
                ", ".join(
                    best_match["Matched Skills"]
                )
            )

        if best_match["Missing Skills"]:

            st.write(
                "⚠️ **Skills You Are Missing:**"
            )

            st.write(
                ", ".join(
                    best_match["Missing Skills"]
                )
            )

        st.divider()

        st.subheader(
            "📊 Comparison of Your Preferred Jobs"
        )

        for index, row in results.iterrows():

            st.markdown(
                f"### {index + 1}. "
                f"{row['Job Title']}"
            )

            st.write(
                f"**Category:** "
                f"{row['Category']}"
            )

            score = float(
                row["Match Score"]
            )

            st.write(
                f"**Overall Match:** "
                f"{score:.2f}%"
            )

            st.progress(
                min(
                    max(
                        score / 100,
                        0.0
                    ),
                    1.0
                )
            )

            col1, col2 = st.columns(2)

            with col1:

                st.write(
                    f"📊 **Cosine Similarity:** "
                    f"{float(row['cosine_score']):.2f}%"
                )

            with col2:

                st.write(
                    f"🛠️ **Skill Match:** "
                    f"{float(row['skill_score']):.2f}%"
                )

            if row["Matched Skills"]:

                st.write(
                    "✅ **Skills You Have:**"
                )

                matched_text = ", ".join(
                    row["Matched Skills"]
                )

                st.write(
                    matched_text
                )

            if row["Missing Skills"]:

                st.write(
                    "⚠️ **Skills You Are Missing:**"
                )

                missing_text = ", ".join(
                    row["Missing Skills"]
                )

                st.write(
                    missing_text
                )

            st.divider()

        st.subheader(
            "📋 Job Ranking"
        )

        ranking_df = results[
            [
                "Job Title",
                "Category",
                "cosine_score",
                "skill_score",
                "Match Score"
            ]
        ].copy()

        ranking_df = ranking_df.rename(
            columns={
                "cosine_score":
                    "Cosine Similarity (%)",

                "skill_score":
                    "Skill Match (%)"
            }
        )

        ranking_df[
            "Cosine Similarity (%)"
        ] = ranking_df[
            "Cosine Similarity (%)"
        ].round(2)

        ranking_df[
            "Skill Match (%)"
        ] = ranking_df[
            "Skill Match (%)"
        ].round(2)

        ranking_df[
            "Match Score"
        ] = ranking_df[
            "Match Score"
        ].round(2)

        st.dataframe(
            ranking_df,
            use_container_width=True,
            hide_index=True
        )


elif page == "🧠 Skill Gaps":

    st.markdown(
        '<div class="section-title">'
        '🧠 Skill Gap Analysis'
        '</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.analyzed:

        st.info(
            "Analyze your resume first."
        )

    elif st.session_state.job_matches is None:

        st.info(
            "No job matching information available."
        )

    else:

        results = st.session_state.job_matches

        if results.empty:

            st.warning(
                "No selected job roles available."
            )

        else:

            st.subheader(
                "Skills You Should Consider Learning"
            )

            best_match = results.iloc[0]

            st.write(
                f"### Target Role: "
                f"{best_match['Job Title']}"
            )

            missing_skills = (
                best_match["Missing Skills"]
            )

            if missing_skills:

                st.write(
                    "Based on your best matching "
                    "preferred role, you are missing:"
                )

                for skill in missing_skills:

                    st.warning(
                        f"⚠️ {skill}"
                    )

            else:

                st.success(
                    "🎉 You already have all the "
                    "listed skills for this role!"
                )


elif page == "📚 Learning Roadmap":

    st.markdown(
        '<div class="section-title">'
        '📚 Learning Roadmap'
        '</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.analyzed:

        st.info(
            "Analyze your resume first."
        )

    elif st.session_state.job_matches is None:

        st.info(
            "Job matching results are not available."
        )

    else:

        results = st.session_state.job_matches

        if results.empty:

            st.warning(
                "No selected job roles available."
            )

        else:

            best_match = results.iloc[0]

            st.subheader(
                f"Roadmap for "
                f"{best_match['Job Title']}"
            )

            missing_skills = (
                best_match["Missing Skills"]
            )

            if missing_skills:

                st.write(
                    "Focus on these skills:"
                )

                for index, skill in enumerate(
                    missing_skills,
                    start=1
                ):

                    st.write(
                        f"{index}. **{skill}**"
                    )

            else:

                st.success(
                    "🎉 You currently meet all the "
                    "listed skills for this role."
                )
# IMPORTS
import streamlit as st
import os
import re
from src.services.career_copilot import CareerCopilot
from ui.styles import load_css
from ui.components import (render_sidebar)
from ui.sections import (hero_section, footer)
from ui.cards import (kpi_card, feature_card, upload_card)
from ui.charts import (score_card)

# PAGE CONFIG
st.set_page_config(
    page_title="CareerCopilot AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# LOAD CSS
load_css()

# SESSION STATE
if "results" not in st.session_state:
    st.session_state.results = None

if "analysis_complete" not in st.session_state:
    st.session_state.analysis_complete = False

# TEMP DIRECTORY
os.makedirs(
    "temp",
    exist_ok=True
)

# SIDEBAR
page = render_sidebar()

# FILE STATES
resume_uploaded = False
jd_uploaded = False

# PLACEHOLDER VARIABLES
resume_file = None
jd_file = None


# DASHBOARD PAGE
if page == "🏠 Dashboard":

    # HERO SECTION
    hero_section()
    st.write("")

    # UPLOAD SECTION
    st.markdown(
        "## 📂 Upload Documents"
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        upload_card(
            "📄",
            "Resume Upload",
            "Upload candidate resume PDF"
        )

        resume_file = st.file_uploader(
            "Choose Resume",
            type=["pdf"],
            key="resume_upload"
        )

        if resume_file:

            resume_uploaded = True

    with col2:

        upload_card(
            "📋",
            "Job Description Upload",
            "Upload target job description PDF"
        )

        jd_file = st.file_uploader(
            "Choose Job Description",
            type=["pdf"],
            key="jd_upload"
        )

        if jd_file:

            jd_uploaded = True

    st.write("")

    # ANALYZE BUTTON
    analyze = st.button(
        "⚡ Analyze Candidate",
        use_container_width=True
    )

    # ANALYSIS ENGINE
    if analyze:

        if not resume_file or not jd_file:

            st.error(
                "Please upload both Resume and Job Description."
            )

        else:

            resume_path = (
                f"temp/{resume_file.name}"
            )

            jd_path = (
                f"temp/{jd_file.name}"
            )

            with open(
                resume_path,
                "wb"
            ) as f:

                f.write(
                    resume_file.getbuffer()
                )

            with open(
                jd_path,
                "wb"
            ) as f:

                f.write(
                    jd_file.getbuffer()
                )

            try:

                with st.spinner(
                    "🤖 CareerCopilot AI is analyzing candidate..."
                ):

                    copilot = CareerCopilot(
                        resume_path,
                        jd_path
                    )

                    results = (
                        copilot.run_analysis()
                    )

                    st.session_state.results = (
                        results
                    )

                    st.session_state.analysis_complete = (
                        True
                    )

                st.success(
                    """
                    ✅ Analysis Completed Successfully!

                    Navigate through the sidebar to explore:

                    • Resume Analyzer

                    • Skill Gap Analysis

                    • Interview Preparation

                    • Learning Roadmap
                    """
                )

            except Exception as e:

                st.error(
                    f"Analysis Failed: {str(e)}"
                )

    st.write("")

    # PLATFORM HIGHLIGHTS
    st.markdown(
        "## 🚀 Platform Highlights"
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        kpi_card(
            "🤖",
            "AI Analysis"
        )

    with c2:

        kpi_card(
            "🎯",
            "Skill Matching"
        )

    with c3:

        kpi_card(
            "💼",
            "Interview Prep"
        )

    with c4:

        kpi_card(
            "🛣️",
            "Roadmaps"
        )

    st.write("")

    # CORE FEATURES
    st.markdown(
        "## ⭐ Core Features"
    )

    f1, f2 = st.columns(2)

    with f1:

        feature_card(
            "📄",
            "Resume Intelligence",
            "Advanced AI powered resume evaluation and skill extraction."
        )

        st.write("")

        feature_card(
            "🎯",
            "Skill Gap Analysis",
            "Identify missing skills required for the target role."
        )

    with f2:

        feature_card(
            "💼",
            "Interview Preparation",
            "Generate technical, HR and scenario-based interview questions."
        )

        st.write("")

        feature_card(
            "🛣️",
            "Learning Roadmap",
            "Create personalised learning plans to bridge skill gaps."
        )


# RESUME ANALYZER PAGE
elif page == "📄 Resume Analyzer":

    st.title("📄 Resume Analyzer")

    st.write("")

    if not st.session_state.analysis_complete:

        st.warning(
            """
            Please upload a Resume and Job Description
            from the Dashboard page and run analysis first.
            """
        )

    else:

        results = st.session_state.results

        # ANALYSIS STATUS
        s1, s2, s3 = st.columns(3)

        with s1:

            st.success(
                "✅ Resume Processed"
            )

        with s2:

            st.success(
                "✅ JD Processed"
            )

        with s3:

            st.success(
                "✅ AI Analysis Generated"
            )

        st.write("")

        # MATCH SCORE
        st.markdown(
            "## 🎯 Candidate Match Evaluation"
        )

        with st.container(
            border=True
        ):

            match = re.search(
                r'(\d+)',
                results["match_score"]
            )

            if match:

                score = int(
                    match.group(1)
                )

                score_card(score)

            st.markdown(
                results["match_score"]
            )

        st.write("")

        # SKILLS COMPARISON
        st.markdown(
            "## 🛠 Skills Comparison"
        )

        left_col, right_col = st.columns(2)

        with left_col:

            with st.container(
                border=True
            ):

                st.markdown(
                    "### 📄 Candidate Skills"
                )

                st.markdown(
                    results["resume_skills"]
                )

        with right_col:

            with st.container(
                border=True
            ):

                st.markdown(
                    "### 📋 Required Skills"
                )

                st.markdown(
                    results["jd_skills"]
                )

        st.write("")

        # AI EVALUATION
        st.markdown(
            "## 🤖 AI Evaluation"
        )

        with st.container(
            border=True
        ):

            st.info(
                """
                Candidate profile has been successfully compared against the uploaded Job Description.

                Review the match score, strengths, weaknesses and required skills before moving to the Skill Gap Analysis page.
                """
            )

# SKILL GAP PAGE

elif page == "🎯 Skill Gap":

    st.title("🎯 Skill Gap Analysis")

    st.write("")

    if not st.session_state.analysis_complete:

        st.warning(
            """
            Please upload a Resume and Job Description
            from the Dashboard page and run analysis first.
            """
        )

    else:

        results = st.session_state.results

        st.markdown(
            "## 📊 Skill Gap Report"
        )

        with st.container(
            border=True
        ):

            st.markdown(
                results["skill_gap"]
            )

        st.write("")

        st.info(
            """
            This report highlights missing skills, strengths and areas that need improvement for better alignment with the target role.
            """
        )


# INTERVIEW PREPARATION PAGE

elif page == "💼 Interview Prep":

    st.title("💼 Interview Preparation")

    st.write("")

    if not st.session_state.analysis_complete:

        st.warning(
            """
            Please upload a Resume and Job Description
            from the Dashboard page and run analysis first.
            """
        )

    else:

        results = st.session_state.results

        questions = results["interview_questions"]

        technical = ""
        scenario = ""
        hr = ""

        if "SCENARIO QUESTIONS" in questions:

            parts = questions.split(
                "SCENARIO QUESTIONS"
            )

            technical = parts[0]

            remaining = parts[1]

            if "HR QUESTIONS" in remaining:

                scenario, hr = remaining.split(
                    "HR QUESTIONS",
                    1
                )

        st.markdown(
            "## 💻 Technical Questions"
        )

        with st.container(
            border=True
        ):

            st.markdown(
                technical
            )

        st.write("")

        st.markdown(
            "## 🧠 Scenario Questions"
        )

        with st.container(
            border=True
        ):

            st.markdown(
                scenario
            )

        st.write("")

        st.markdown(
            "## 🙋 HR Questions"
        )

        with st.container(
            border=True
        ):

            st.markdown(
                hr
            )

        st.write("")

        st.info(
            """
            Practice these questions before attending interviews.

            Focus on technical concepts, real-world scenarios and communication skills.
            """
        )


# LEARNING ROADMAP PAGE
elif page == "🛣 Learning Roadmap":

    st.title("🛣 Learning Roadmap")

    st.write("")

    if not st.session_state.analysis_complete:

        st.warning(
            """
            Please upload a Resume and Job Description
            from the Dashboard page and run analysis first.
            """
        )

    else:

        results = st.session_state.results

        st.markdown(
            "## 📚 Personalized Learning Roadmap"
        )

        st.write("")

        roadmap_text = results["roadmap"]

        # The generator returns four normalized WEEK sections.
        # Render each week separately so long/raw LLM output does not become
        # one large unstructured block.
        week_sections = re.split(
            r"(?im)(?=^WEEK [1-4]\s*$)",
            roadmap_text.strip()
        )

        rendered_weeks = 0

        for section in week_sections:
            section = section.strip()

            if not section:
                continue

            heading_match = re.match(
                r"(?is)^WEEK ([1-4])\s*\n(.*)$",
                section
            )

            if not heading_match:
                continue

            week_number = heading_match.group(1)
            content = heading_match.group(2).strip()

            # Parse the predictable roadmap format into clean UI sections.
            lines = [line.strip() for line in content.splitlines() if line.strip()]
            focus = ""
            objectives = []
            resources = []
            deliverable = []
            current_section = None

            for line in lines:
                normalized = line.rstrip(":").strip().lower()

                if normalized == "focus":
                    current_section = "focus"
                    continue
                if normalized == "objectives":
                    current_section = "objectives"
                    continue
                if normalized == "resources":
                    current_section = "resources"
                    continue
                if normalized == "deliverable":
                    current_section = "deliverable"
                    continue

                if line.lower().startswith("focus:"):
                    focus = line.split(":", 1)[1].strip()
                    current_section = "focus"
                    continue

                item = re.sub(r"^[-*•]\s*", "", line).strip()

                if current_section == "focus":
                    focus = item
                elif current_section == "objectives":
                    objectives.append(item)
                elif current_section == "resources":
                    resources.append(item)
                elif current_section == "deliverable":
                    deliverable.append(item)

            st.markdown(f"### 📅 Week {week_number}")

            with st.container(border=True):
                if focus:
                    st.markdown(f"**🎯 Focus:** {focus}")
                    st.write("")

                col_obj, col_res = st.columns(2)

                with col_obj:
                    st.markdown("**Objectives**")
                    if objectives:
                        for item in objectives:
                            st.markdown(f"- {item}")
                    else:
                        st.caption("No objectives provided.")

                with col_res:
                    st.markdown("**Resources**")
                    if resources:
                        for item in resources:
                            st.markdown(f"- {item}")
                    else:
                        st.caption("No resources provided.")

                if deliverable:
                    st.divider()
                    st.markdown("**🚀 Deliverable**")
                    for item in deliverable:
                        st.markdown(f"- {item}")

            rendered_weeks += 1
            st.write("")

        if rendered_weeks == 0:
            st.warning(
                "The roadmap could not be formatted correctly. Please run the analysis again."
            )
        st.write("")

        st.success(
            """
            🚀 Roadmap Generated Successfully

            Complete each milestone sequentially.

            Focus on consistency rather than speed.
            """
        )

        st.write("")

        st.info(
            """
            Consistently completing the recommended learning path can significantly improve your profile match score over time.
            """
        )

# FOOTER
footer()
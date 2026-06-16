import streamlit as st
import os
from src.services.career_copilot import CareerCopilot

# Page config
st.set_page_config(
    page_title = "CareerCopilot AI",
    page_icon = "🚀",
    layout = "wide"
)

# Session State
if "results" not in st.session_state:
    st.session_state.results = None

# Temp directory 
os.makedirs(
    "temp",
    exist_ok = True
)

# Sidebar
st.sidebar.title(
    "🚀 CareerCopilot AI"
)
st.sidebar.caption("AI-powered career Intelligence")

page = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Home",
        "📄 Resume Analysis",
        "🎯 Skill Gap Analysis",
        "💼 Interview Preparation",
        "🛣️ Learning Roadmap"
    ]
)
st.sidebar.markdown("---")

resume_file = st.sidebar.file_uploader(
    "📄 Upload Resume",
    type = ['pdf']
)
jd_file = st.sidebar.file_uploader(
    "📋 Upload Job Description",
    type = ['pdf']
)
analyze = st.sidebar.button(
    "⚡ Analyze Candidate",
    use_container_width = True
)
st.sidebar.markdown("---")

st.sidebar.info(
    """
    CareerCopilot AI uses
    Retrieval-Augmented Generation (RAG),
    Vector Search, and LLMs to analyze
    resumes against job descriptions.
    """
)
st.sidebar.markdown("---")
st.sidebar.subheader("📊 Status")
st.sidebar.write(
    f"Resume: {'✅' if resume_file else '❌'}"
)
st.sidebar.write(
    f"JD: {'✅' if jd_file else '❌'}"
)

# Analysis Engine
if analyze and (not resume_file or not jd_file):
    st.sidebar.error("Please upload both Resume and JD.")

elif analyze and resume_file and jd_file:
    resume_path = (f"temp/{resume_file.name}")
    jd_path = (f"temp/{jd_file.name}")

    with open(resume_path, "wb") as f:
        f.write(resume_file.getbuffer())

    with open(jd_path, "wb") as f:
        f.write(jd_file.getbuffer())

    try:
        with st.spinner("🤖 AI is analyzing candidate..."):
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
        st.toast(
            "Analysis Completed Successfully!"
        )
    except Exception as e:
        st.error(
            f"Analysis Failed: {str(e)}"
        )

# Main Header
st.markdown(
    """
    <h1 style='text-align:center;'>
        🚀 CareerCopilot AI
    </h1>
    """,
    unsafe_allow_html=True
)
st.markdown(
    """
    <p style='text-align:center;'>
        AI-Powered Resume Intelligence Platform
    </p>
    """,
    unsafe_allow_html=True
)
st.markdown("---")

# Home Page
if page == "🏠 Home":
    st.subheader("🏠 Welcome to CareerCopilot AI")
    with st.container(border=True):
        st.success(
            """
            ## Welcome

            CareerCopilot AI helps candidates analyze resumes,
            compare job descriptions, identify skill gaps,
            generate interview questions and build learning roadmaps.

            Upload your documents from the sidebar to begin.
            """
        )

    st.markdown(
        """
        ### 📌 About This Project

        CareerCopilot AI is an intelligent
        Resume and Job Description Analysis System
        built using:

        - Retrieval-Augmented Generation (RAG)
        - Vector Databases (FAISS)
        - Embedding Models
        - Large Language Models
        - Streamlit
        """
    )
    st.markdown(
        """
        ### 🚀 Features

        - 🎯 Candidate Match Score
        - 📊 Skill Gap Analysis
        - 💼 Interview Question Generation
        - 🛣️ Personalized Learning Roadmap
        """
    )
    st.markdown(
        """
        ### ⚙️ How It Works

        1. Upload Resume
        2. Upload Job Description
        3. Click Analyze Candidate
        4. Explore AI Insights
        """
    )
    st.info(
    """
    🚀 Ready to Analyze

    Upload a Resume and Job Description from the sidebar
    and let AI evaluate candidate-job fit.
    """
    )
    st.markdown("---")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(
            "Resume Analysis",
            "AI Powered"
        )
    with col2:
        st.metric(
            "Skill Gap",
            "Detected"
        )
    with col3:
        st.metric(
            "Interview Prep",
            "Generated"
        )
    with col4:
        st.metric(
            "Roadmap",
            "Personalized"
        )

    st.markdown("---")
    st.subheader("🛠 Technology Stack")
    tech1, tech2, tech3, tech4 = st.columns(4)
    with tech1:
        st.metric("Vector DB", "FAISS")
    with tech2:
        st.metric("LLM", "Groq")
    with tech3:
        st.metric("Embeddings", "BGE")
    with tech4:
        st.metric("Framework", "Streamlit")

# Resume analysis page
elif page == "📄 Resume Analysis":
    st.subheader("📄 Resume Analysis")
    if st.session_state.results:
        results = (
            st.session_state.results
        )
        kpi1, kpi2, kpi3 = st.columns(3)
        with kpi1:
            st.metric(
                "Resume Analysis",
                "Completed"
            )
        with kpi2:
            st.metric(
                "JD Analysis",
                "Completed"
            )
        with kpi3:
            st.metric(
                "AI Evaluation",
                "Generated"
            )
        st.markdown("---")
        with st.container(border = True):
            st.markdown("### 📋 Analysis Status")
            st.success(
                """
                Resume processed successfully.
                Job Description analyzed successfully.
                AI evaluation generated successfully.
                """
            )
        st.markdown("---")
        with st.container(border = True):
            st.subheader("📊 Analysis Overview")
            st.markdown("### 🎯 Candidate Match Evaluation")
            st.markdown(results["match_score"])
        st.markdown("---")

        col1, col2 = st.columns(2)
        with col1:
            with st.container(border = True):
                st.markdown("### 📄 Candidate Skills")
                st.markdown(results["resume_skills"])
        with col2:
            with st.container(border = True):
                st.markdown("### 📋 Required Skills")
                st.markdown(results["jd_skills"])
    else:
        st.warning(
            """
            Please upload a Resume and Job Description
            and click Analyze Candidate
            """
        )

# Skill gap analysis page
elif page == "🎯 Skill Gap Analysis":
    st.subheader("🎯 Skill Gap Analysis")
    st.caption(
        """
        Compare candidate skills against
        job requirements and identify
        improvement opportunities.
        """
    )
    if st.session_state.results:
        results = (st.session_state.results)
        st.markdown(
            """
            Analyze the differences between the
            candidate profile and job requirements.
            """
        )
        st.markdown("---")
        st.subheader(
            "📊  Skill Gap Report"
        )
        with st.container(border = True):
            st.markdown(results["skill_gap"])
    else:
        st.warning(
            """
            Please upload a Resume and Job Description
            and click Analyze Candidate.
            """
        )

# Interview Preparation Page
elif page == "💼 Interview Preparation":
    st.subheader("💼 Interview Preparation")
    st.caption(
        """
        Prepare for technical, scenario-based,
        and HR interviews using AI-generated
        questions.
        """
    )
    if st.session_state.results:
        results = (
            st.session_state.results
        )
        st.markdown(
            """
            AI-generated interview questions
            based on the candidate profile
            and job requirements.
            """
        )
        st.markdown("---")
        questions = (results["interview_questions"])
        technical = ""
        scenario = ""
        hr = ""
        if "SCENARIO QUESTIONS" in questions:
            parts = questions.split("SCENARIO QUESTIONS")
            technical = parts[0]
            remaining = parts[1]
        if "HR QUESTIONS" in remaining:
            scenario, hr = remaining.split("HR QUESTIONS", 1)
        with st.expander("💻 Technical Questions", expanded = True):
            st.markdown(technical)
        with st.expander("🧠 Scenario Questions", expanded = False):
            st.markdown(scenario)
        with st.expander("🙋 HR Questions", expanded = False):
            st.markdown(hr)
    else:
        st.warning(
            """
            Please upload a Resume and Job Description
            and click Analyze Candidate.
            """
        )

# Learning Roadmap page
elif page == "🛣️ Learning Roadmap":
    st.subheader("🛣️ Personalised Learning Roadmap")
    st.caption(
        """
        AI-generated roadmap to improve
        candidate-job alignment.
        """
    )
    if st.session_state.results:
        results = (st.session_state.results)
        st.markdown(
            """
            AI-generated learning roadmap
            designed to help the candidate
            bridge skill gaps and improve
            suitability for the target role.
            """
        )
        st.markdown("---")
        with st.container(border = True):
            st.markdown("### 📚 Learning Roadmap")
            st.markdown(results["roadmap"])
    else:
        st.warning(
            """
            Please upload a Resume and Jo Description
            and click Analyze Candidate.
            """
        )

# Footer
st.markdown("---")
st.caption(
    """
    CareerCopilot AI • Resume Intelligence Platform

    Powered by RAG • FAISS • BGE Embeddings • Groq • Streamlit
    """
)
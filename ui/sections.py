import streamlit as st


# HERO SECTION

def hero_section():

    with st.container(
        border=True
    ):

        st.markdown(
            """
            # 🚀 CareerCopilot AI

            ### Your Personal AI Career Mentor

            Analyze resumes • Discover skill gaps 
            • Generate interview questions • Build personalized learning roadmaps
            """
        )


# FOOTER SECTION

def footer():

    st.divider()

    st.caption(
        "CareerCopilot AI | Powered by RAG • FAISS • BGE • Groq • Streamlit"
    )
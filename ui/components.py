import streamlit as st


# SIDEBAR

def render_sidebar():

    with st.sidebar:

        st.image(
            "assests/logo2.png",
            use_container_width=True
        )

        st.markdown(
            """
            <h2 style="
            text-align:center;
            color:white;
            margin-bottom:0;
            ">
            CareerCopilot AI
            </h2>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <p style="
            text-align:center;
            color:#cbd5e1;
            margin-top:0;
            ">
            Your AI Career Mentor
            </p>
            """,
            unsafe_allow_html=True
        )

        st.divider()

        page = st.radio(
            "",
            [
                "🏠 Dashboard",
                "📄 Resume Analyzer",
                "🎯 Skill Gap",
                "💼 Interview Prep",
                "🛣 Learning Roadmap"
            ],
            label_visibility="collapsed"
        )

        st.divider()

        return page


# SECTION TITLE

def section_title(title):

    st.markdown(
        f"""
        <h2 style="
        color:white;
        margin-bottom:20px;
        ">
        {title}
        </h2>
        """,
        unsafe_allow_html=True
    )
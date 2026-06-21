import streamlit as st


# KPI CARD

def kpi_card(
    value,
    label
):

    with st.container(
        border=True
    ):

        st.markdown(
            f"""
            <div style="
            text-align:center;
            padding:20px;
            ">
                <h1>{value}</h1>
                <p>{label}</p>
            </div>
            """,
            unsafe_allow_html=True
        )


# FEATURE CARD

def feature_card(
    icon,
    title,
    description
):

    with st.container(
        border=True
    ):

        st.markdown(
            f"### {icon} {title}"
        )

        st.write(
            description
        )


# UPLOAD CARD

def upload_card(
    icon,
    title,
    subtitle
):

    with st.container(
        border=True
    ):

        st.markdown(
            f"## {icon} {title}"
        )

        st.caption(
            subtitle
        )
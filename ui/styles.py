import streamlit as st


def load_css():

    st.markdown("""
    <style>

    /* GLOBAL */

    .stApp{
        background:
        linear-gradient(
        135deg,
        #0b1120,
        #0f172a,
        #172554
        );
    }

    .block-container{
        max-width:1400px;
        padding-top:1rem;
        padding-bottom:2rem;
    }

    h1,h2,h3,h4,h5,h6{
        color:white !important;
    }

    p,li,label{
        color:#cbd5e1 !important;
    }

    /* SIDEBAR */

    section[data-testid="stSidebar"]{

        background:
        #111827;

        border-right:
        1px solid rgba(255,255,255,0.08);

        width:
        300px !important;
    }

    section[data-testid="stSidebar"] *{

        color:
        white !important;
    }

    /* SIDEBAR BUTTONS */

    div[role="radiogroup"] > label{

        background:
        linear-gradient(
        135deg,
        #6d28d9,
        #06b6d4
        );

        padding:
        14px;

        border-radius:
        14px;

        margin-bottom:
        12px;

        border:
        none !important;
    }

    /* HERO */

    .hero-card{

        background:
        linear-gradient(
        135deg,
        rgba(59,130,246,0.15),
        rgba(139,92,246,0.15)
        );

        border:
        1px solid rgba(255,255,255,0.08);

        border-radius:
        24px;

        padding:
        60px;

        text-align:
        center;

        margin-bottom:
        30px;

        backdrop-filter:
        blur(20px);
    }

    .hero-title{

        font-size:
        56px;

        font-weight:
        800;

        color:
        white;
    }

    .hero-subtitle{

        font-size:
        20px;

        color:
        #cbd5e1;

        margin-top:
        15px;

        line-height:
        1.8;
    }

    /* KPI */

    .kpi-card{

        background:
        rgba(255,255,255,0.05);

        border:
        1px solid rgba(255,255,255,0.08);

        border-radius:
        20px;

        padding:
        30px;

        text-align:
        center;

        height:
        160px;
    }

    .kpi-value{

        font-size:
        42px;

        font-weight:
        800;

        color:
        #38bdf8;
    }

    .kpi-label{

        margin-top:
        10px;

        color:
        #cbd5e1;

        font-size:
        16px;
    }

    /* FEATURE CARD */

    .feature-card{

        background:
        rgba(255,255,255,0.05);

        border:
        1px solid rgba(255,255,255,0.08);

        border-radius:
        20px;

        padding:
        30px;

        text-align:
        center;

        min-height:
        220px;
    }

    .feature-icon{

        font-size:
        48px;
    }

    .feature-title{

        font-size:
        24px;

        font-weight:
        700;

        margin-top:
        10px;

        color:
        white;
    }

    .feature-desc{

        color:
        #cbd5e1;

        margin-top:
        15px;
    }

    /* UPLOAD CARD */

    .upload-card{

        background:
        rgba(255,255,255,0.05);

        border:
        2px dashed rgba(255,255,255,0.12);

        border-radius:
        20px;

        padding:
        30px;

        text-align:
        center;

        margin-bottom:
        15px;
    }

    .upload-icon{

        font-size:
        48px;
    }

    .upload-title{

        font-size:
        28px;

        font-weight:
        700;

        color:
        white;
    }

    .upload-sub{

        color:
        #cbd5e1;
    }

    /* ANALYSIS CARD */

    .analysis-card{

        background:
        rgba(255,255,255,0.05);

        border:
        1px solid rgba(255,255,255,0.08);

        border-radius:
        20px;

        padding:
        25px;
    }

    /* BUTTON */

    .stButton button{

        background:
        linear-gradient(
        135deg,
        #2563eb,
        #7c3aed
        );

        color:
        white;

        border:
        none;

        border-radius:
        12px;

        height:
        52px;

        font-weight:
        700;

        width:
        100%;
    }

    /* FILE UPLOADER */

    div[data-testid="stFileUploader"]{

        background:
        rgba(255,255,255,0.03);

        border-radius:
        16px;

        padding:
        10px;
    }

    /* SCROLLBAR */

    ::-webkit-scrollbar{
        width:8px;
    }

    ::-webkit-scrollbar-thumb{
        background:#3b82f6;
        border-radius:10px;
    }

    /* CLEANUP */

    footer{
        visibility:hidden;
    }

    #MainMenu{
        visibility:hidden;
    }

    </style>
    """,
    unsafe_allow_html=True
    )
import streamlit as st

# MATCH SCORE GAUGE
def score_card(score):

    if score >= 80:
        st.success(f"🎯 Match Score: {score}%")

    elif score >= 60:
        st.warning(f"🎯 Match Score: {score}%")

    else:
        st.error(f"🎯 Match Score: {score}%")

    st.progress(score / 100)
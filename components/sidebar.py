import streamlit as st


def render_sidebar():
    st.sidebar.title("🤖 AI SQL Assistant")

    mode = st.sidebar.radio(
        "Choose Mode",
        [
            "Learn SQL",
            "Interview Mode"
        ]
    )

    return mode
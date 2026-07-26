import streamlit as st
from components.sidebar import render_sidebar
from components.chat import render_chat
import components.interview as interview

st.set_page_config(
    page_title="AI SQL Interview Assistant",
    page_icon="🤖",
    layout="wide"
)

if "messages" not in st.session_state:
    st.session_state.messages = []


st.title("🤖 AI SQL Interview Assistant")

st.write("Welcome! Ask me anything about SQL.")

mode = render_sidebar()

# Display previous messages
if mode == "Learn SQL":
    render_chat()

elif mode == "Interview Mode":
    interview.render_interview()
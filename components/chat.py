import streamlit as st

from llm import ask_llm
from utils.keywords import SQL_KEYWORDS


def render_chat():

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])


    user_question = st.chat_input("Ask your SQL question...")


    if user_question:

        question = user_question.lower()

        if any(keyword in question for keyword in SQL_KEYWORDS):

            # Save user's message
            st.session_state.messages.append(
                {
                    "role": "user",
                    "content": user_question
                }
            )
            st.write("Calling ask_gemini...")
            
            answer = ask_llm(user_question)
            st.write("Answer received:")
            st.write(answer)

            # Save assistant's reply
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            st.rerun()

        else:

            st.warning(
                "❌ This assistant only answers SQL and database-related questions."
            )
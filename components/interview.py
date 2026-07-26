import re
import streamlit as st
import re

from llm import (
    create_interview,
    evaluate_answer,
    generate_next_question
)


def render_interview():

    # ==========================================
    # SESSION STATE
    # ==========================================
    if "current_question" not in st.session_state:
        st.session_state.current_question = 1

    if "scores" not in st.session_state:
         st.session_state.scores = []

    if "interview_started" not in st.session_state:
        st.session_state.interview_started = False

    if "interview_history" not in st.session_state:
        st.session_state.interview_history = []

    if "chat" not in st.session_state:
        st.session_state.chat = None

    if "company" not in st.session_state:
        st.session_state.company = ""

    if "difficulty" not in st.session_state:
        st.session_state.difficulty = ""

    if "total_questions" not in st.session_state:
        st.session_state.total_questions = 0

    if "waiting_for_next" not in st.session_state:
        st.session_state.waiting_for_next = False

    st.title("🤖 AI SQL Interview Simulator")
    st.caption("Practice SQL interviews with AI-powered evaluation")

    if st.session_state.interview_started:

        st.markdown("---")

        progress = (
            st.session_state.current_question - 1
        ) / st.session_state.total_questions

        st.progress(progress)

        if len(st.session_state.scores) == 0:
            avg = 0
        else:
            avg = sum(st.session_state.scores) / len(st.session_state.scores)

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "🏢 Company",
                st.session_state.company
            )

            st.metric(
                "❓ Question",
                f"{st.session_state.current_question}/{st.session_state.total_questions}"
            )

        with col2:
            st.metric(
                "📊 Difficulty",
                st.session_state.difficulty
            )

            st.metric(
                "⭐ Average Score",
                f"{avg:.1f}/10"
            )
        st.write("Current Question:", st.session_state.current_question)
        st.write("Scores:", st.session_state.scores)

        st.markdown("---")

    

    # ==========================================
    # INTERVIEW SETTINGS
    # ==========================================
    if not st.session_state.interview_started:
        difficulty = st.selectbox(
            "Select Difficulty",
            ["Easy", "Medium", "Hard"]
        )

        company = st.selectbox(
            "Select Company",
            ["Amazon", "Google", "Microsoft", "Meta", "Netflix"]
        )

        questions = st.selectbox(
            "Number of Questions",
            [5, 10, 15]
        )

    # ==========================================
    # START INTERVIEW
    # ==========================================

    if st.button("🚀 Start Interview", use_container_width=True):

        chat, first_question = create_interview(
            company,
            difficulty,
            questions
        )

        st.session_state.chat = chat
        st.session_state.interview_started = True
        st.session_state.waiting_for_next = False
        st.session_state.current_question = 1
        st.session_state.scores = []

        st.session_state.company = company
        st.session_state.difficulty = difficulty
        st.session_state.total_questions = questions

        st.session_state.interview_history = [
            {
                "role": "assistant",
                "content": first_question
            }
        ]

        st.rerun()

    # ==========================================
    # DISPLAY CHAT
    # ==========================================

    if st.session_state.interview_started:

        for message in st.session_state.interview_history:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # ======================================
        # USER ANSWER
        # ======================================

        if not st.session_state.waiting_for_next:

            user_answer = st.chat_input(
                "Type your SQL answer..."
            )

            if user_answer:

                # Save user's answer

                st.session_state.interview_history.append(
                    {
                        "role": "user",
                        "content": user_answer
                    }
                )

                # Gemini evaluates ONLY

                with st.spinner("🤖 Evaluating your answer..."):

                    reply = evaluate_answer(
                        st.session_state.chat,
                        user_answer
                    )
                print("=" * 50)
                print("Reply from LLM:")
                print(reply)
                print("Type:", type(reply))
                print("=" * 50)
                print(reply)
                   
                if reply is None:
                    st.error("LLM returned None")
                    st.stop()

                match = re.search(r"(\d+(\.\d+)?)\s*/\s*10", reply)

                if match:
                    score = float(match.group(1))
                    st.session_state.scores.append(score)

                # Save evaluation

                st.session_state.interview_history.append(
                    {
                        "role": "assistant",
                        "content": reply
                    }
                )

                # Wait for next question

                st.session_state.waiting_for_next = True

                st.rerun()

        # ======================================
        # NEXT QUESTION
        # ======================================

        else:

            st.divider()

            if st.button(
                "➡ Next Question",
                use_container_width=True
            ):

                question = generate_next_question(
                    st.session_state.chat
                )
                st.session_state.current_question += 1
                

                st.session_state.interview_history.append(
                    {
                        "role": "assistant",
                        "content": question
                    }
                )

                st.session_state.waiting_for_next = False

                st.rerun()
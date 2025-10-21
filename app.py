import streamlit as st
from problem_generator import generate_problem  # assuming modular setup

st.set_page_config(page_title="Math Buddy", layout="centered")
st.title("🧠 Math Buddy")

# Initialize session state
if "question" not in st.session_state:
    st.session_state.level = "easy"
    st.session_state.operation = "addition"
    q, a = generate_problem(st.session_state.level, st.session_state.operation)
    st.session_state.question = q
    st.session_state.answer = a

# Difficulty and operation selectors
st.session_state.level = st.selectbox("Choose difficulty:", ["easy", "medium", "hard"], index=["easy", "medium", "hard"].index(st.session_state.level))
st.session_state.operation = st.selectbox("Choose operation:", ["addition", "subtraction", "multiplication", "division"], index=["addition", "subtraction", "multiplication", "division"].index(st.session_state.operation))

# Form with side-by-side buttons
with st.form("math_form"):
    user_input = st.number_input(st.session_state.question, step=1)
    col1, col2 = st.columns([1, 1])
    with col1:
        submitted = st.form_submit_button("Submit")
    with col2:
        new_question = st.form_submit_button("New Question")

# Handle button actions
if new_question:
    q, a = generate_problem(st.session_state.level, st.session_state.operation)
    st.session_state.question = q
    st.session_state.answer = a
    st.rerun()  # force refresh to show new question

elif submitted:
    if user_input == st.session_state.answer:
        st.success("✅ Correct!")
    else:
        st.error(f"❌ Incorrect. The correct answer was {st.session_state.answer}.")
cd import streamlit as st

# ----------- Quiz Data -------------
questions = [
    "The ability of one class to acquire methods and attributes of another class is called ___.",
    "Which of the following is a type of inheritance?",
    "What type of inheritance has multiple subclasses to a single superclass?",
    "What is the depth of multilevel inheritance in python?",
    "What does MRO stand for?"
]

options = [
    ["A. Inheritance", "B. Abstraction", "C. Polymorphism", "D. Objects"],
    ["A. Single", "B. Double", "C. Multiple", "D. both A and C"],
    ["A. Multiple Inheritance", "B. MultiLevel Inheritance", "C. Hierarchical inheritance", "D. None of these"],
    ["A. Two level", "B. Three level", "C. Any level", "D. None of these"],
    ["A. Method Recursive Object", "B. Method Resolution Order", "C. Main Resolution Order", "D. Method Resolution Order"]
]

answers = ["A", "D", "C", "C", "B"]

# ----------- Streamlit App -------------
st.title("🎯 Python OOP Quiz")
st.write("Test your knowledge of Python Inheritance concepts!")

score = 0

user_answers = []
for i in range(len(questions)):
    st.subheader(f"Q{i+1}. {questions[i]}")
    user_answer = st.radio(
        "Select your answer:",
        options[i],
        key=f"q{i}"
    )
    user_answers.append(user_answer)

# Submit button
if st.button("Submit Quiz"):
    for i in range(len(questions)):
        # Extract just the first letter of the option (A, B, C, D)
        if user_answers[i].startswith(answers[i]):
            score += 1
    percentage = (score / len(questions)) * 100

    st.success(f"✅ You scored {score}/{len(questions)} ({percentage:.2f}%)")

    if score == len(questions):
        st.balloons()
    elif score >= 3:
        st.info("Great job! You have good knowledge of Python inheritance 💡")
    else:
        st.warning("Keep practicing to improve 🚀")
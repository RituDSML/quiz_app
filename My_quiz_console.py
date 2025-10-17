import streamlit as st
#-----------quiz_data-------------

print("""
*************************************
      Welcome to my Quiz game
      
**************************************
""")
questions=[
    "The ability of one class to acquire methods and attributes of another class is called ___.",
    "Which of the following is a type of inheritance?",
    "What type of inheritance has multiple subclasses to a single superclass?",
    "What is the depth of multilevel inheritance in python?",
    "What does MRO stands for?"
]
options=[
["A. Inheritance", "B. Abstraction", "C. Polymorphism", "D. Objects"],
["A. Single", "B. Double", "C. Multiple", "D. both A and C"],
["A. Multiple Inheritance", "B. MultiLevel Inheritance", "C. Hierarchical inheritance", "D. None of these"],
["A. Two level", "B. Three level", "C. Any level", "D. None of these"],
["A. Method Recursive Object", "B. Method Resolution Order", "C. Main Resolution Order","D. Method Resolution Order"]
]
Answers=["A", "D", "C", "C", "B"]

score=[]

for i in range(len(questions)):
    print(questions[i])
    for j in options[i]:
        print(j)
    user=input("Enter your Answer").upper()
    if user == Answers[i]:
        print("\n correct")

        score.append(1)
    else:
        print("\n Incorrect")
        print(f"The correct answer is {Answers[i]} \n")
        score.append(0)

Total_score=sum(score)
Percentage=Total_score/len(questions)*100
print(f"Your total score is {Percentage:.2f} %")

input("\n Press enter to exit")

print("welcome to the Quiz Application")

name=input("Enter your Name: ")
score=0

question = [
    {
        "question": "1. What is the capital of India?",
        "options" : ["A. Mumbai","B. Delhi" , "c. Kolkta", "D. Chennai"],
        "answer" : "B"
    },
    {
        "question":"2. Which language is used for web development?",
        "options":["A. Python" ,"B. HTML","C. Java","D. C"],
        "answer": "B"
    },
    {
        "question":"3. Which symbol is used for comments in Python?",
        "options":["A. //","B. /* */", "c. #", "D. <!-- -->"],
        "answer" :"C"
    }
]

for q in question:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")

print("\nQuiz Completed")
print("Name:",name)
print("Your Score:",score,"out of", len(question))

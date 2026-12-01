questions = ["How many months in 1 year?",
            "How many days in may?",
            "Whats the opposite of happy?",
            "Whats the price of an iPhone?"]

options = [("A. 12", "B. 34" ,"C. 89", "D. 1009"),
           ("A. 28", "B. 31" ,"C. 15", "D. 2"),
           ("A. rich", "B. poor" ,"C. sad", "D. horny"),
           ("A. 123", "B. 45.65" ,"C. 90.1", "D. 999.99")]

answers = ["A",
           "B",
           "C",
           "D"]

count = 0
score = 0

for i in range(len(questions)):
    print("---------------------------------")
    print(questions[i])

    for option in options[count]:
        print(option)

    count += 1

    guess = input("Answer (A , B , C, D): ").upper()

    while not guess in ["A", "B", "C", "D"]:
        guess = input("Answer (A , B , C, D): ").upper()

    if guess == answers[i]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")

print(f"You answered {score} questions correctly")

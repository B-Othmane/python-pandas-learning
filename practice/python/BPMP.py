gamemode = input("Enter 1 to play alone, enter 2 to play with a friend: ")

if gamemode == "1":
    # Play alone
    import random

    test = random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 4)
    a = str(test[0])
    b = str(test[1])
    c = str(test[2])
    d = str(test[3])
    num = a + b + c + d
else:
    # Play with a friend
    num = input("Enter 4 numbers: ")

    while num.isdigit() == False or len(num) != 4 or len(set(num)) < 4:
            print(f"{num} is not valid.")
            num = input("Enter 4 numbers: ")

guess = input("Enter your guess: ")

while guess.isdigit() == False or len(guess) != 4 or len(set(guess)) < 4:
            print(f"{guess} is not valid.")
            guess = input("Enter another guess: ")

while guess != num:
    b = 0
    m = 0
    for i in range(4):
            if guess[i] in num:
                if guess[i] == num[i]:
                    b += 1
                else:
                    m += 1
    print(f"{b} digits well placed and {m} digits misplaced")
    guess = input("Enter your guess: ")
    while guess.isdigit() == False or len(guess) != 4 or len(set(guess)) < 4:
            print(f"{guess} is not valid.")
            guess = input("Enter another guess: ")

print(f"You won! {guess} = {num}")

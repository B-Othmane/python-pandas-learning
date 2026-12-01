import random

game = ["rock", "paper", "scisor"]

computer_score = 0
human_score = 0

while human_score != 3 and computer_score != 3:
    computer_play = random.choice(game)

    human_play = input("rock paper scissors shoot: ").lower()

    match human_play:
        case x if x == computer_play:
            print("Tie!")
            print(f"I played {computer_play}, you played {human_play}.")


        case "rock":
            if computer_play == "paper":
                computer_score += 1
                print(f"I player {computer_play}, you played {human_play}. I win!")
            else:
                human_score += 1
                print(f"I player {computer_play}, you played {human_play}. You win!")


        case "paper":
                if computer_play == "rock":
                    human_score += 1
                    print(f"I player {computer_play}, you played {human_play}. You win!")
                else:
                    computer_score += 1
                    print(f"I player {computer_play}, you played {human_play}. I win!")


        case "scisor":
                    if computer_play == "rock":
                        computer_score += 1
                        print(f"I player {computer_play}, you played {human_play}. I win!")
                    else:
                        human_score += 1
                        print(f"I player {computer_play}, you played {human_play}. You win!")

        case _:
            print(f"Not valid")

print(f"H: {human_score}, C: {computer_score}")

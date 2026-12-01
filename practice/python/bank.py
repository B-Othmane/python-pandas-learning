balance = 20000

def deposite():
    amount = float(input("Enter the amount you want to deposite: "))

    if amount < 0:
        print(f"You can't add negative amount to your balance.")
        return 0
    else:
        return amount


def withdraw():
    amount = float(input("Enter the amount you want to withdraw: "))

    if amount > balance:
        print(f"You don't have ${amount} in your balance.")
        return 0
    elif amount < 0:
        print(f"You can't withdraw a negative amount from your balance.")
        return 0
    else:
        return amount


def show_balance(balance):
    return print(f"Your current balance is: {balance}")

option = -1

while option != 0:
    option = int(input("1:To see balance. 2:Make a deposite. 3:Withdraw cash. 0:To quit"))

    match option:
        case 1:
            show_balance(balance)

        case 2:
            balance += deposite()
            print(f"Your new balance is ${balance}")


        case 3:
            balance -= withdraw()
            print(f"Your new balance is ${balance}")

        case 0:
            print("Goodbye!")

        case _:
            print("Invalid option!")

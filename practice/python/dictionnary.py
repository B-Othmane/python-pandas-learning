menu = {"Pizza" : 150,
        "Burger" : 70,
        "Hotdog" : 120,
        "Popcorn" : 30}

cart = []
total = 0

print("-------- MENU --------")
for key, value in menu.items():
    print (f"{key:10}: ${value:.2f}")
print("----------------------")


while True:
    food = input("Select food from the menu (Q to quit): ").capitalize()
    if food == "Q":
        break
    elif food in menu:
        cart.append(food)
        total += menu[food]
    else:
        print(f"{food} is not in the menu")

print("-------- CART --------")
for i in range(len(cart)):
    print(f"{cart[i]:10} : ${menu[cart[i]]:.2f}")
print("----------------------")

print(f"Your total is ${total}")

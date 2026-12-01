name = input("What is your name?")
age = int(input("How old are you?"))
bank = input("How much money in your bank?")
is_rich = False

age += 1
print(f"My name is {name}, I am {age} years old. I have {bank}dhs in my bank account")

if is_rich:
    print("I am rich")
else:
    print("I am NOT rich")

# Type of varibale: type(var), convert vars: int(), str(), float(), bool()
print(type(name))

name = bool(name)

print(name)

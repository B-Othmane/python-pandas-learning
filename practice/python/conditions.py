age = int(input("Enter your age: "))

if age >= 18:
    print(f"Your age is {age}, therefore you are accepted")
elif age <= 0:
    print(f"Haha funny, you are {age} years old in fantasy years!")
else:
    print(f"{age} is under 18, you must be +18 to be accepted, sorry!")

# Exercice 1: Create a function called square that receives one number and returns its square.
def square(num):
    num *= num
    return num

n = int(input("Give a number: "))

print(square(n))

# Execrice 2:
def introduce(n, a, c):
    print(f"Hello my name is {n}.")
    print(f"I am {a} years old.")
    print(f"I live in {c}.")

name = input("Enter your name: ").capitalize()
age = int(input("Enter your age: "))
city = input("Enter the name of your city: ").capitalize()

introduce(a=age, c=city, n=name)

# Exercice 3:
def greet(name, greeting="Hello"):
    print(f"{greeting} {name}!")

name = input("Enter your name: ").capitalize()

greet(name)
greet(name, greeting="Good morning")

# Exercice 4:
def calculate_sum(*args):
    total = 0
    for arg in args:
        total += arg
    return total

print(calculate_sum(1, 2, 3))

# Exercice 5:
def display_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")

display_info(name="Ali", age=23, city="Casa")

# Exercice 6:
def profile(name, *args, **kwargs):
    print(f"Name : {name}")

    print("Hobbies:")
    for hobby in args:
        print(hobby)

    print("Other informations:")
    for key, value in kwargs.items():
            print(f"{key} : {value}")

profile("ali", "python", "football", "gaming", age=18, city="casa")

name = "Othmane"
hobbies = ["java", "basketball", "painting"]
infos = {"age" : 26,
        "city" : "rabat"}

profile(name, *hobbies, **infos)

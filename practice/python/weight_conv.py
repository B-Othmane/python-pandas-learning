#Convert weight
import math

x = float(input("Enter your weight: "))
unit = input("Select your unit (kg/lb): ")

if unit not in ("kg", "lb"):
    print(f"This unit {unit} is NOT valid")

elif unit == "kg":
    result = x * 2.20462
    print(f"The weight in pounds is {round(result, 2)}lb")

else:
    result = x / 2.20462
    print(f"The weight in kilograms is {round(result, 2)}kg")

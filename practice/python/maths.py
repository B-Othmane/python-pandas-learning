import math

r = float(input("Enter the radius :"))

circumference = 2 * math.pi * r
area = math.pi * pow(r, 2)

print(f"The circumference of your circle is {round(circumference, 2)}")
print(f"The area is {round(area, 2)}")

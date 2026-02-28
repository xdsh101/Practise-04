import math
# Area = ((base1 + base2) / 2) * height

height = float(input("Height: "))
base1  = float(input("Base, first value: "))
base2  = float(input("Base, second value: "))
area_trapezoid = ((base1 + base2) / 2) * height
print(f"Area of trapezoid: {area_trapezoid}")
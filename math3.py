import math
# Area = (n * s^2) / (4 * tan(π / n))
n = int(input("Input number of sides: "))
s = float(input("Input the length of a side: "))
area_polygon = (n * s ** 2) / (4 * math.tan(math.pi / n))
print(f"The area of the polygon is: {area_polygon:.2f}")
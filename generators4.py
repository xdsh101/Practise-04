a = int(input("\nEnter a: "))
b = int(input("Enter b: "))

def squares(a, b):
    for i in range(a, b + 1):
        yield i * i

for val in squares(a, b):
    print(val, end="  ")
print()
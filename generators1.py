# Generator that yields squares up to N

n = int(input("Enter n: "))

def square_generator(n):
    for i in range(n + 1):
        yield i * i
for sq in square_generator(n):
    print(sq, end="  ")
print()
n = int(input("Enter n: "))

def countdown(n):
    for i in range(n, -1, -1):
        yield i

for val in countdown(n):
    print(val, end="  ")
print()
n = int(input("Enter n: "))

def even_generator(n):
    for i in range(0, n + 1, 2):
        yield i

print(", ".join(map(str, even_generator(n))))
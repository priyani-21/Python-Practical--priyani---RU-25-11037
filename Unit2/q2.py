def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def add(a, b=10):
    return a + b


numbers = list(map(int, input("Enter numbers: ").split()))

print("Factorial:", factorial(5))
print("Fibonacci:", [fibonacci(i) for i in range(6)])
print("Addition:", add(5))

clean = list(filter(lambda x: x >= 0, numbers))
even = list(filter(lambda x: x % 2 == 0, clean))
square = list(map(lambda x: x * x, even))

print("Clean Numbers:", clean)
print("Even Numbers:", even)
print("Squares:", square)
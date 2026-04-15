import math

x = float(input("Enter value of x: "))
n = int(input("Enter value of n: "))

# Series 1: 1 + x + x^2 + x^3 + ... + x^n
s1 = sum(x**i for i in range(n + 1))
print(f"\nSeries 1 (1 + x + x^2 + ... + x^n) = {s1}")

# Series 2: 1 - x + x^2 - x^3 + ... + (-x)^n
s2 = sum(((-x)**i) for i in range(n + 1))
print(f"Series 2 (1 - x + x^2 - x^3 + ...) = {s2}")

# Series 3: x + x^2/2 + x^3/3 + ... + x^n/n
s3 = sum(x**i / i for i in range(1, n + 1))
print(f"Series 3 (x + x^2/2 + x^3/3 + ...) = {s3}")

# Series 4: x + x^2/2! + x^3/3! + ... + x^n/n!
s4 = sum(x**i / math.factorial(i) for i in range(1, n + 1))
print(f"Series 4 (x + x^2/2! + x^3/3! + ...) = {s4}")

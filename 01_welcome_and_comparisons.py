# Program 1: Welcome Message
name = input("Enter your name: ")
print(f"Welcome, {name}! Welcome to Python Programming.")

print("\n--- Program 2: Larger / Smaller of Two Numbers ---")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
if a > b:
    print(f"Larger number: {a}, Smaller number: {b}")
elif b > a:
    print(f"Larger number: {b}, Smaller number: {a}")
else:
    print("Both numbers are equal.")

print("\n--- Program 3: Largest / Smallest of Three Numbers ---")
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))
largest = max(x, y, z)
smallest = min(x, y, z)
print(f"Largest number: {largest}")
print(f"Smallest number: {smallest}")

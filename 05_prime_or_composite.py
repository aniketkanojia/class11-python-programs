# Program: Prime or Composite Number

num = int(input("Enter a number: "))

if num < 2:
    print(f"{num} is neither prime nor composite.")
else:
    is_prime = all(num % i != 0 for i in range(2, int(num**0.5) + 1))
    if is_prime:
        print(f"{num} is a Prime Number.")
    else:
        print(f"{num} is a Composite Number.")

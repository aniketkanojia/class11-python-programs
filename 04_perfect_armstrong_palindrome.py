# Program: Perfect Number, Armstrong Number, Palindrome Number

num = int(input("Enter a number: "))

# Perfect Number
divisors_sum = sum(i for i in range(1, num) if num % i == 0)
if divisors_sum == num:
    print(f"{num} is a Perfect Number.")
else:
    print(f"{num} is NOT a Perfect Number.")

# Armstrong Number
digits = str(num)
power = len(digits)
armstrong_sum = sum(int(d)**power for d in digits)
if armstrong_sum == num:
    print(f"{num} is an Armstrong Number.")
else:
    print(f"{num} is NOT an Armstrong Number.")

# Palindrome Number
if str(num) == str(num)[::-1]:
    print(f"{num} is a Palindrome Number.")
else:
    print(f"{num} is NOT a Palindrome Number.")

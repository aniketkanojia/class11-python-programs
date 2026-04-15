# Program: String Palindrome Check and Case Conversion

s = input("Enter a string: ")

# Palindrome check (ignoring spaces and case)
cleaned = s.replace(" ", "").lower()
if cleaned == cleaned[::-1]:
    print(f'"{s}" is a Palindrome.')
else:
    print(f'"{s}" is NOT a Palindrome.')

# Case conversion
print(f"Uppercase: {s.upper()}")
print(f"Lowercase: {s.lower()}")
print(f"Swapped Case: {s.swapcase()}")

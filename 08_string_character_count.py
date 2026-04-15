# Program: Count Vowels, Consonants, Uppercase, Lowercase in a String

s = input("Enter a string: ")

vowels     = sum(1 for c in s if c.lower() in 'aeiou')
consonants = sum(1 for c in s if c.isalpha() and c.lower() not in 'aeiou')
uppercase  = sum(1 for c in s if c.isupper())
lowercase  = sum(1 for c in s if c.islower())

print(f"Vowels:     {vowels}")
print(f"Consonants: {consonants}")
print(f"Uppercase:  {uppercase}")
print(f"Lowercase:  {lowercase}")

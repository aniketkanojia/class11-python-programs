# Program: Generate Patterns Using Nested Loops

print("--- Pattern 1: Stars ---")
for i in range(1, 6):
    print('*' * i)

print("\n--- Pattern 2: Descending Numbers ---")
for i in range(5, 0, -1):
    print(''.join(str(j) for j in range(1, i + 1)))

print("\n--- Pattern 3: Alphabets ---")
for i in range(1, 6):
    for j in range(i):
        print(chr(65 + j), end='')
    print()

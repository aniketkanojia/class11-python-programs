# Program: List/Tuple Operations

# Largest and Smallest in a List/Tuple
lst = list(map(int, input("Enter numbers separated by spaces: ").split()))
print(f"Largest:  {max(lst)}")
print(f"Smallest: {min(lst)}")

# Swap elements at even index with elements at odd index
print("\nOriginal list:", lst)
for i in range(0, len(lst) - 1, 2):
    lst[i], lst[i + 1] = lst[i + 1], lst[i]
print("After swapping even-index with odd-index elements:", lst)

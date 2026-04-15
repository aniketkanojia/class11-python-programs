# Program: Linear Search in a List/Tuple

lst = list(map(int, input("Enter numbers separated by spaces: ").split()))
target = int(input("Enter the element to search: "))

found = False
for i, val in enumerate(lst):
    if val == target:
        print(f"Element {target} found at index {i}.")
        found = True
        break

if not found:
    print(f"Element {target} not found in the list.")

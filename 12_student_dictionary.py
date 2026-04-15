# Program: Student Dictionary – Display Names with Marks Above 75

n = int(input("Enter number of students: "))
students = {}

for _ in range(n):
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))
    students[roll] = {"name": name, "marks": marks}

print("\nStudents with marks above 75:")
print(f"{'Roll No':<10} {'Name':<20} {'Marks'}")
print("-" * 40)
for roll, info in students.items():
    if info["marks"] > 75:
        print(f"{roll:<10} {info['name']:<20} {info['marks']}")

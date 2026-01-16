

student_marks = {
    "Amit": 85,
    "Neha": 90,
    "Rahul": 78,
    "Pooja": 88
}

name = input("Enter student name: ")

if name in student_marks:
    print(f"Marks of {name}: {student_marks[name]}")
else:
    print("Student not found in the record.")
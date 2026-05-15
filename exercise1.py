students = []

# Input number of students
n = int(input("Enter number of students: "))

# Input student information
for i in range(n):
    print(f"\nEnter information for student {i + 1}")

    student_id = input("Student ID: ")
    full_name = input("Full name: ")
    python_score = float(input("Python score: "))

    # Create dictionary
    student = {
        "id": student_id,
        "name": full_name,
        "score": python_score
    }

    # Add to list
    students.append(student)

# Display all students
print("\n=== ALL STUDENTS ===")
for s in students:
    print(f"ID: {s['id']}, Name: {s['name']}, Score: {s['score']}")

# Student with highest score
top_student = max(students, key=lambda x: x["score"])

print("\n=== HIGHEST SCORE STUDENT ===")
print(f"ID: {top_student['id']}")
print(f"Name: {top_student['name']}")
print(f"Score: {top_student['score']}")

# Average score
average_score = sum(s["score"] for s in students) / len(students)

print("\n=== AVERAGE SCORE ===")
print(f"Average score: {average_score:.2f}")

# Passed students
print("\n=== PASSED STUDENTS ===")

for s in students:
    if s["score"] >= 5:
        print(f"{s['name']} - {s['score']}")
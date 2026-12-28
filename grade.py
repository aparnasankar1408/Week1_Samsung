name = input("Enter student name: ")
mark = int(input("Enter your mark: "))

if mark >= 90:
    grade = "A"
elif mark >= 75:
    grade = "B"
elif mark >= 60:
    grade = "C"
elif mark >= 50:
    grade = "D"
else:
    grade = "Fail"

print("Student Name:", name)
print("Grade:", grade)
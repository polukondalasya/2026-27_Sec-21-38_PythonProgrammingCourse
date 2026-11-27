# Nested Dictionary

students = {
    "Student1": {
        "Name": "Asha",
        "Age": 18,
        "Marks": 90
    },
    "Student2": {
        "Name": "Rahul",
        "Age": 19,
        "Marks": 85
    }
}

print("Student Details:")

for student, details in students.items():
    print(student)
    print("Name:", details["Name"])
    print("Age:", details["Age"])
    print("Marks:", details["Marks"])
# List of dictionaries

students = [
    {"name": "Rahul", "age": 20},
    {"name": "Priya", "age": 18},
    {"name": "Amit", "age": 22}
]

# Sort by age
students.sort(key=lambda x: x["age"])

# Display sorted list
for student in students:
    print(student)
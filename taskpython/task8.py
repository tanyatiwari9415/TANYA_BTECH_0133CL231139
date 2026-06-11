import json

students = [
    {"name": "Rahul", "age": 20, "city": "Bhopal", "marks": 85},
    {"name": "Priya", "age": 21, "city": "Indore", "marks": 72},
    {"name": "Aman", "age": 19, "city": "Jabalpur", "marks": 90}
]


with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

try:
    with open("students.json", "r") as file:
        data = json.load(file)

        print("Students with marks greater than 75:")
        for student in data:
            if student["marks"] > 75:
                print(student)

except FileNotFoundError:
    print("Error: students.json file not found.")
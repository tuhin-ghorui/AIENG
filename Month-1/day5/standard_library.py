import random, datetime, statistics, numpy

number = [10, 20, 30, 40, 50]

result = random.choice(number)

today = datetime.date(2026, 12, 2)

numbers = [10, 20, 30, 40, 50]

'''print(statistics.mean(numbers))
print(statistics.median(numbers))

print(numpy)'''

import json

student = {
    "name": "Priya",
    "age": 22,
    "marks": 90
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r") as file2:
    student = json.load(file2)

print(student)


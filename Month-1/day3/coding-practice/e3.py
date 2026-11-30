#Exercise 3 — Nested data challenge
'''
Write a program that:
1. Prints each student's name.
2. Calculates each student's average marks.
3. Finds the student with the highest average.
4. Prints the highest-performing student's name and average.
Don't use max().
'''

students = [
    {"name": "Rahul", "marks": [80, 85, 90]},
    {"name": "Priya", "marks": [90, 95, 85]},
    {"name": "Amit", "marks": [70, 75, 80]}
]

highest_average = float("-inf")
highest_average_mark_name = None

for student in students:

    total_mark = 0
    count = 0

    for mark in student["marks"]:
        total_mark+=mark
        count+=1

    average_marks = total_mark/count

    print(f"{student["name"]} - Average: {average_marks}")

    if average_marks > highest_average:
        highest_average = average_marks
        highest_average_mark_name = student["name"]


print(
    f"{highest_average_mark_name} got the highest average: "
    f"{highest_average}"
)
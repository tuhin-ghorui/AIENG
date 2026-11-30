'''
Exercise 1 — Student marks
Write a Python program that:
1. Creates a dictionary containing three students and their marks.
2. Prints each student's name and marks using a loop.
3. Calculates and prints the average marks.
4. Finds and prints the student with the highest marks.
'''
'''
Use a for loop.
Use dictionary methods where appropriate.
Don't manually calculate the average.
Don't use max() for finding the highest-scoring student. Write the comparison logic yourself.
'''
students = {
    "Rahul": 95,
    "Priya": 92,
    "Amit": 78
}

total_marks = 0
count = 0
highest_marks = students["Rahul"]
highest_marks_name = None
for student, marks in students.items():
    print(f"{student} = {marks}")
    total_marks += marks
    count+=1
    if marks >= highest_marks:
        highest_marks = marks
        highest_marks_name = student

print(f"Average marks: {total_marks/count}")
print(f"{highest_marks_name} got the highest marks: {highest_marks}")
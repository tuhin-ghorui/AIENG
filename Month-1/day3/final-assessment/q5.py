students = {
    "Rahul": [80, 90, 85],
    "Priya": [95, 90, 95],
    "Amit": [70, 75, 80]
}

overoll_average_total = 0
highest_average = float("-inf")
highest_average_mark_name = None

for student, marks in students.items():
    total_marks = 0
    count = 0 
    for mark in marks:
        total_marks+=mark
        count+=1
    average_mark = total_marks/count
    overoll_average_total += average_mark
    print(f"{student} - Average: {average_mark}")

    if average_mark > highest_average:
        highest_average = average_mark
        highest_average_mark_name = student


print(f"Overall Average marks: {overoll_average_total/3}")
print(
    f"{highest_average_mark_name} got the highest average: "
    f"{highest_average}"
)
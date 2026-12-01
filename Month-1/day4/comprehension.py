#dictionary comprehension
'''marks = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 45,
    "John": 30
}

passed = {
    name: score
    for name, score in marks.items()
    if score > 50
}

print(passed)'''

#set comprehension
'''numbers = [1, 2, 2, 3, 3, 4, 5, 5]

unique_squares = {x ** 2 for x in numbers}

print(unique_squares)'''

#Q1 — Dictionary comprehension

'''numbers = [1, 2, 3, 4, 5]
result = {x:x**2 for x in numbers}
print(result) #{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}'''


#Q2 — Dictionary filtering
'''marks = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 45
}

result = {
    name: score
    for name, score in marks.items()
    if score >= 80
}

print(result) # {"Rahul: 85", "Priya": 92}'''


#Q3 — Set comprehension
numbers = [2, 2, 3, 3, 4, 4, 5]

result = {x * 10 for x in numbers if x % 2 == 0}

print(result) #{20, 40} -> it dosn't contain dublicate values because we are storing in result which is set and in set the dublicate values are automatically removed
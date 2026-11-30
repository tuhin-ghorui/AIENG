#Exercise 2: Remove duplicates
'''
Write a program that:
1. Removes duplicate numbers using a set.
2. Converts the result back into a list.
3. Prints the number of unique elements.
4. Calculates the sum of unique numbers.
Important: Don't use set(numbers) as your entire solution in one line. Show the conversion clearly using separate steps.
'''
numbers = [10, 20, 10, 30, 40, 20, 50, 30]

print("Original list: ", numbers)

numbers_set = set(numbers)
unique_numbers = list(numbers_set)

print("Dublicats removed: ", unique_numbers)
print("Number of unique elements: ", len(unique_numbers))

total = 0

for number in unique_numbers:
    total += number


print(f"Sum of all unique elements: {total}")



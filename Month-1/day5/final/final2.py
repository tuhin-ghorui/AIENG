def calculate_average(numbers = None):
    if not numbers:
        return 0
    number_list = [number for number in numbers]

    sum_of_number = 0
    for i in number_list:
        sum_of_number += i

    average_of_numbers = sum_of_number / len(number_list)

    return average_of_numbers

print(calculate_average([2, 3, 4]))




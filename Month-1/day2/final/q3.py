#accepts list of numbers
def average(numbers):
    if numbers == []:
        return "List is empty"
    else:
        total = 0
        for num in numbers:
            total+=num

        count = len(numbers)
        return total/count
    

my_numbers = [10, 20, 30, 40, 50]
print("Average:", average(my_numbers))
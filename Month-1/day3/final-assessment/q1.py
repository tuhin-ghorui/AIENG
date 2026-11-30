number = [10, 20, 30, 40, 50]

number.append(60)
number.pop(1)
number[2] = 100

coordinates = (10, 20, 30)

print(number) #[10, 30, 100, 50, 60]
print(number[1:2]) #[30]
print(coordinates[-1]) #30


#find a smallest number
items = [8, 3, 12, 13, 10, 5, 9, 9, 11, 120, 2, 10]
index = len(items)
smallest = items[0]
for i in range(0, index):
    if items[i] <= smallest:
        smallest = items[i]

print(smallest)
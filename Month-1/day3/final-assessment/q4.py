products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Mouse", "price": 500},
    {"name": "Keyboard", "price": 1500}
]

total = 0

for product in products:
    total += product["price"]

print(products[0]["name"]) #Laptop
print(total) #52000
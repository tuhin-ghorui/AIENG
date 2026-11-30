'''student = {
    "name":"Tuhin",
    "age":20,
    "course":"BCA",
    "cgpa":8.6
}

student["State"] = "Goa"
student.pop("age")
del student["course"]
print(student)
print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))'''

products = {
    "laptop":50000,
    "mouse":599,
    "keyboard":1499
}

for product, price in products.items():
    print(f"{product} = {price}")
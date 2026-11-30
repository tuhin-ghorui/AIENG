employee = {
    "name": "Rahul",
    "salary": 25000,
    "department": "IT"
}

employee["salary"] = 30000
employee["city"] = "Goa"
employee.pop("department")

print(employee["salary"]) #30000
print(employee.get("department", "Unknown")) #Unknown
print(len(employee)) #3
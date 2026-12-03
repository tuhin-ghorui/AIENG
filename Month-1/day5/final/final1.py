import json

student = {
    "name": "Rahul",
    "age": 21,
    "active": True
}

data = json.dumps(student)

print(type(data))

result = json.loads(data)

print(type(result))

print(result["name"])
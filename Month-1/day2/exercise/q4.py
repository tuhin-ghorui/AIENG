#calculator
def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "number cannot be devide by 0"
        else:
            return a / b
    else:
        print("Invalid operator")

print(calculator(3, 4, "+"))
print(calculator(10, 4, "-"))
print(calculator(3, 3, "*"))
print(calculator(13, 3, "/"))
print(calculator(3, 0, "/"))
    
        
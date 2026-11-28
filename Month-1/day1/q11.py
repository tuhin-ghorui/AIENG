#largest of three numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if (a >= b) and (a >= c):
    print("A is greator")
elif b >= c:
    print("b is greator")
else:
    print("C is greator")
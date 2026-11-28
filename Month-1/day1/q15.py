#check prime
num = int(input("Enter a number: "))

if num / num == 0:
    print("Prime number")
elif num % num == 0:
    print(f"{num} is Not a prime number")
else:
    print(f"{num} is a prime number")
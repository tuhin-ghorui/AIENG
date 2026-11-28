#largest of 3 function
def find_largest(a, b, c):
    if (a>=b) and (a>=c):
        print(f"{a} is the largest")
    elif (b>=c):
        print(f"{b} is largest")
    else:
        print(f"{c} is largest")


find_largest(2, 4, 1)
find_largest(9, 4, 1)
find_largest(1, 2, 3)
import math

num = float(input("Enter a number: "))

if num < 0:
    print("Square root not possible for negative numbers")
else:
    sqrt = math.sqrt(num)
    print("Square root of", num, "is", sqrt)

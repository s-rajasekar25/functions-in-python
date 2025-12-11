# Program to calculate factorial using a function

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

number = 5
print("Factorial of", number, "is:", factorial(number))


# Program that uses the math module for various calculations

import math
num = float(input("Enter a number: "))

square_root = math.sqrt(num)
natural_log = math.log(num)
sine_value = math.sin(num)



print("Square Root:", square_root)
print("Natural Logarithm:", natural_log)
print("Sine (radians):", sine_value)

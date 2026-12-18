'''
Task 11.
Write a program to input a number and determine whether it is positive,
negative, or zero.
'''

number = float(input("Please enter a number: "))

if number > 0:
    print(f"{number} is positive")
elif number < 0:
    print(f"{number} is negative")
else:
    print(f"{number} is zero")
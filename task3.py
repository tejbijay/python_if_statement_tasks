'''
Task 3.
Write a program to check whether a given age is a valid age or not.
Note: A valid age is typically between 0 and 150 (inclusive).

'''

age = int(input("Enter your age: "))

if age >= 0 and age <= 150:
    print("Your age is valid")
else:
    print("Your age is invalid")
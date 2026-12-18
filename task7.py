'''
Task 7.
Write a program to check whether a number lies between 10 and 50 (inclusive).
'''




number = int(input("Please enter a number : "))

if number >= 10 and number <= 50:
    print(f"{number} is valid")
else:
    print(f"{number} is not valid")
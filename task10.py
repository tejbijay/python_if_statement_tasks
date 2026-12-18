'''
Task 10.
Write a program to input two numbers and print which one isgreater.
If both are equal, print that they are equal.
'''


first_number = float(input("Please enter first number: "))
second_number = float(input("Please enter second number: "))

if first_number > second_number:
    print(f"{first_number} is greater than {second_number}")
elif second_number > first_number:
    print(f"{second_number} is greater than {first_number}")
else:
    print(f"{first_number} is equal to {second_number}")



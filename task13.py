'''
Task 13.
Write a Python program to create a simple calculator that takes two numbers
(num1 and num2) and an operator (+, −, ×, ÷)
as input from the user. Perform the corresponding operation based on the given
operator using elif statements.
Note: Handle division by zero appropriately.

'''

first_number = input("Enter first number: ")
second_number = input("Enter second number: ")

if first_number.replace("-", "", 1).replace(".", "", 1).isdigit() and second_number.replace("-", "", 1).replace(".", "", 1).isdigit():
    first_number = float(first_number)
    second_number = float(second_number)

    print("******************************************")

    print("Please enter + for Addition")
    print("Please enter - for Subtraction")
    print("Please enter * for Multiply")
    print("Please enter / for Divide")

    operator = input("Enter operator: ")
    print("******************************************")

    if operator == "+":
        addition = first_number + second_number
        print(f"Addition of {first_number} and {second_number} is {addition}")

    elif operator == "-":
        subtraction = first_number - second_number
        print(f"Subtraction of {first_number} and {second_number} is {subtraction}")

    elif operator == "*":
        multiplication = first_number * second_number
        print(f"Multiplication of {first_number} and {second_number} is {multiplication}")

    elif operator == "/":
        if second_number != 0:
            division = first_number / second_number
            print(f"Division of {first_number} and {second_number} is {division}")
        else:
            print("cannot be divided by zero")
    else:
        print("Invalid operator")

else:
    print("Please select numbers only")

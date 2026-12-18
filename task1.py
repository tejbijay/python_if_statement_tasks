'''

Task 1.
Write a program to input a number from the user and check whether it is even or odd.

'''

number = int(input("Please enter a number : "))

if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
'''
Task 5.
Write a program to check if a number entered by the user is divisible by 5 or not.

'''

number = int(input("Please enter a number : "))

if number % 5 == 0:
    print(f"{number} is divisible by 5")
else:
    print(f"{number} is NOT divisible by 5")
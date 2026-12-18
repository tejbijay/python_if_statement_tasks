'''
Task 2.
Write a program that asks the user for their age and prints whether they
are eligible to vote (18 years or older).
'''


age = int(input("Please enter your age : "))

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")

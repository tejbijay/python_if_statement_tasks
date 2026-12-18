'''
Task 23.
Write a program to determine employee bonus:
• Bonus is awarded only if experience > 2 years AND performance rating > 7
'''


experience = int(input("Please enter the number of experience: "))
performance = int(input("Please enter the performance rating: "))

if experience > 2 and performance > 7:
    print("You will be awarded with a bobus")

else:
    print("You are not eligible for a bonus")
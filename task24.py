'''
Task 24.
Write a program to check whether a given year is a leap year.
• Divisible by 4 → Leap year, UNLESS:
• Divisible by 100 → NOT a leap year, UNLESS:
• Also divisible by 400 → IS a leap year
Note: Example: 2000 and 2400 are leap years; 1900 and 2100 are NOT
'''

year = input("Enter a year: ")

if year.isdigit():
    year = int(year)
    if year % 400 == 0:
        print(f"{year} is a leap year")

    elif year % 100 == 0:
        print(f"{year} is not a leap year")

    elif year % 4 == 0:
        print(f"{year} is a leap year")

    else:
        print(f"{year} is not a leap year")
else:
    print("Enter a valid number")
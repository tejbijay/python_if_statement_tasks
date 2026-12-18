'''
Task 14.
Write a program to input marks and assign grades based on the
following conditions:
• 90 and above → Grade A
• 80 and above → Grade B
• 70 and above → Grade C
• 60 and above → Grade D
• Below 60 → Fail

'''


marks = int(input("Please enter students mark : "))


if marks >= 90:
    print("Grade A")
elif marks >= 80 and marks <=89:
    print("Grade B")
elif marks >= 70 and marks <=79:
    print("Grade C")
elif marks >= 60 and marks <=69:
    print("Grade D")
else:
    print("Fail")
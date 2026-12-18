'''
Task 6.
Write a program that inputs a student's marks and prints
'Pass' if marks are 40 or more, otherwise prints 'Fail'.
'''


marks = int(input("Please enter the mark obtained by a student : "))

if marks >= 40:
    print(f"A student has obtained {marks} marks and has passed")
else:
    print(f"A student has obtained {marks} marks and has failed the exam")
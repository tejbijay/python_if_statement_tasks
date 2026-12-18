'''
Task 19.
Write a program to check if a student gets a scholarship.
• Scholarship is granted if marks > 85 AND attendance > 75%
'''

student_marks = float(input("Please enter the marks of the student : "))
student_attendance = int(input("Please enter the percentage number of the student"))


if student_marks > 85 and student_attendance > 75:
    print("This student is eligible for scholarship")

else:
    print("This student is not eligible for scholarship")
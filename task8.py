'''
Task 8.
Write a program to check whether a
string entered by the user is a palindrome (same forward and backward).
'''




user = input("Please enter a words to check whether it is palindrome : ")


if user == user[::-1]:
    print(f"{user} is a palindrome")
else:
    print(f"{user} is not a palindrome")
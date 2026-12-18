'''
Task 4.
Write a program to input a character
and check whether it is a vowel (a, e, i, o, u) or a consonant.
'''

character = input("Enter a character : ")

if character in "aeiouAEIOU":
    print(f"{character} is vowel")
else:
    print(f"{character} is NOT vowel")
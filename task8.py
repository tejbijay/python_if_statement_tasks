




user = input("Please enter a words to check whether it is palindrome : ")


if user == user[::-1]:
    print(f"{user} is a palindrome")
else:
    print(f"{user} is not a palindrome")
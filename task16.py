'''
Task 16.
Write a program to validate a login system. If username is 'admin'
and password is '1234', print 'Login Successful', else print
'Invalid Credentials'.

'''

username = input("Please enter your username : ")
password = input("Please enter your password : ")

if username == "admin" and password == "1234":
    print("Login Successful")

else:
    print("Invalid Credentials")
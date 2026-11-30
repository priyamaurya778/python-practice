#Custom Exceptiond
# class InsufficientBalanceError(Exception):
#     pass
# balance = 5000
# withdraw = 7000
# try:
#     if withdraw > balance:
#         raise InsufficientBalanceError("Insufficient balance!")
#     balance = balance - withdraw
#     print("Remaining balance : ", balance)
# except InsufficientBalanceError as e:
#     print(e)




#Create a program that adds an integer and a string. Handle the TypeError.
# a = input("Enter a string ")
# b = int(input("Enter a number "))
# try:
#     res = a + b
#     print(res)
# except TypeError as e:
#     print(e)




#Create a login system that accepts a username and password. Raise a custom exception if the username or password is incorrect.
username = input("Enter username ")
password = input("Enter password ")
class InvalidDetails(Exception):
    pass
try:
    if username != "Priya":
        raise InvalidDetails("Enter correct username ")
    if password != "1234":
        raise InvalidDetails("Enter correct password ")
    print(f"Details are : {username}, {password} " )
except InvalidDetails as e:
    print(e)
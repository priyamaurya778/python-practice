#Basic example
# num = -5
# if num < 0:
#     raise ValueError("Negative numbers are not allowed!")
# print(num)



#Nested try-except blocks
# try:
#     a = int(input("Enter a number "))
#     try:
#         b = 10 / a
#         print("Result : ", b)
#     except ZeroDivisionError:
#         print("Cant divide by zero")
# except ValueError:
#     print("Please enter a valid number")



#Write a program that divides two numbers and uses the finally block to print "Program execution completed".
# try:
#     a = int(input("Enter a number "))
#     res = 18 / a
#     print("Result : ", res)
# except ZeroDivisionError as e:
#     print(e)
# except ValueError as e:
#     print(e)
# finally:
#     print("Execution completed!")



#Take two numbers and divide them. Use the else block to print the result only if no exception occurs.
# a = int(input("Enter a number "))
# b = int(input("Enter a number "))
# try:
#     res = a / b
# except ZeroDivisionError as e:
#     print(e)
# else:
#     print("Result : ", res)
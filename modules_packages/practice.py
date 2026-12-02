#Import the math module using an alias and calculate the square root of a number.
# import math as m
# num = int(input("Enter a number : "))
# print(m.sqrt(num))




#Use the random module to generate:
#- A random integer between 1 and 100.
#- A random number between 0 and 1.
#- A random choice from a list of names.

# import random
# print(random.randint(1, 100))
# print(random.random())
# names = ["Priya", "Shikha", "Arshiya", "Shreya", "Priyal"]
# print(random.choice(names))





#Create an employee.py module containing functions to add, display, and search employee detail
from employee import add_employee, display_employees, search_employee
add_employee(101, "Priya", 30000)
add_employee(102, "Rahul", 40000)
add_employee(103, "Shikha", 35000)

print("\nAll Employee Details:")
display_employees()

print("\nSearching Employee:")
search_employee(102)

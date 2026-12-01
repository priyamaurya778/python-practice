#Student Management System
# def add_student():
#     name = input("Enter name ")
#     age = input("Enter age ")
#     course = input("Enter course ")
#     with open("students.txt", "a") as file:
#         file.write(f"{name}, {age}, {course} \n")
#     print("Student added successfully")
# def view_students():
#     try:
#         with open("students.txt", "r") as file:
#             data = file.readlines()
#             if not data:
#                 print("No students record found")
#             else :
#                 for student in data:
#                     print(student.strip())
#     except FileNotFoundError:
#         print("No student records found")
# while True:
#     print("1. Add student ")
#     print("2. View students")
#     print("3. Exit")
#     choice = input("Enter your choice ")
#     if choice == '1':
#         add_student()
#     elif choice == '2':
#         view_students()
#     elif choice == '3':
#         print("Thank you!")
#         break
#     else:
#         print("Invalid choice")




#Read the contents of one file and copy them into another file.
# with open("students.txt", "r") as file:
#     data = file.read()
# with open("details.txt", "w") as file:
#     file.write(data)
# print("File copied successfully")




#Read a file and find the longest word present in it.
# with open("students.txt", "r") as file:
#     data = file.read()
# words = data.split()
# longest = ""
# for word in words:
#     if len(word) > len(longest):
#         longest = word
# print("Longest word : ", longest)



#Read a file and convert all its content into uppercase. Save the result in another file.
# with open("students.txt", "r") as file:
#     data = file.read()
# data = data.upper()
# with open("copy.txt", "w") as file:
#     file.write(data)




#Create a file that stores student names and marks. Read the file and display students who scored more than 75 marks.
name = input("Enter student's name: ")
marks = int(input("Enter marks: "))
with open("students_details.txt", "a") as file:
    file.write(f"{name} : {marks}\n")
with open("students_details.txt", "r") as file:
    data = file.readlines()

    if not data:
        print("No records found!!")
    else:
        print("Students who scored more than 75 marks:")
        for student in data:
            name, marks = student.strip().split(" : ")
            if int(marks) > 75:
                print(name, ":", marks)

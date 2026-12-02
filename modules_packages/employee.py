employees = []
def add_employee(emp_id, name, salary):
    employee = {
        "id": emp_id,
        "name": name,
        "salary": salary
    }
    employees.append(employee)
    print("Employee added succesfully")
def display_employees():
    if not employees:
        print("No employees present")
    else:
        for emp in employees:
            print("Emp id is : ", emp["id"])
            print("Name is : ", emp["name"])
            print("Salary is : ", emp["salary"])
            print("------------------------")
def search_employee(emp_id):
    for emp in employees:
        if emp["id"] == emp_id:
            print("Employee Found!")
            print("ID:", emp["id"])
            print("Name:", emp["name"])
            print("Salary:", emp["salary"])
            return
    print("Searched employee not found!")


def EMS():
    employees = {}
    while True:
        print("""
              1. Add Employee
              2. Search Employee
              3. Remove Employee
              4. Display All Employees
              5. Exit""")
        choice = int(input("Enter your choice: "))
        match choice:
            case 1:
                while True:
                    emp_id = input("Enter Employee ID: ")
                    if emp_id in employees:
                        print("Employee ID already exists.")
                    else:
                        emp_name = input("Enter Employee Name: ")
                        employees[emp_id] = emp_name
                        print("Employee Added Successfully")
                        ch = input("Want to add more employees? (y/n): ")
                        if ch == 'n':
                            break
            case 2:
                emp_id = input("Enter Employee ID: ")
                if emp_id in employees:
                    print(f"Employee Name: {employees[emp_id]}")
                else:
                    print("Employee Not Found")
            case 3:
                emp_id = input("Enter Employee ID: ")
                if emp_id in employees:
                    del employees[emp_id]
                    print("Employee Removed Successfully")
                else:
                    print("Employee Not Found")
            case 4:
                print("------Employees-------")
                for emp_id, emp_name in employees.items():
                    print(f"ID: {emp_id} | Name: {emp_name}")
            case 5:
                print("Exiting Employee Management System")
                break
            case _:
                print("Invalid Choice")

EMS()
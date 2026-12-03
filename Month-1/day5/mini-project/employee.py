import json

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


    def display(self):
        print(f"Name: {self.name}\nSalary: {self.salary}\n")

state = 1

while state:
    print("1. Add Employee\n2. View Employee\n3. Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid Choice")

    if choice == 1:
        name = input("Enter Employee Name: ")
        while True:
            try:
                salary = int(input("Enter Employee Salary: "))

                if salary < 0:
                    print("Salary cannot be negative")
                else:
                    break
            except ValueError:
                print("Please enter a valid number.")


        employee1 = Employee(name, salary)

        emp_dict = {
            "Name":employee1.name,
            "Salary":employee1.salary
        }

        employees = []
        try:
            with open("employee.json", "r") as file:
                employees = json.load(file)
        except FileNotFoundError:
            employees = []
        except json.JSONDecodeError:
            employees = []


        employees.append(emp_dict)


        with open("employee.json", "w") as file:
            json.dump(employees, file, indent=4)
            

    elif choice == 2:
        try:
            with open("employee.json", "r") as file:
                employees = json.load(file)

            print("Employee Recodes")
            print("----------------")
            for emp in employees:
                employee = Employee(emp["Name"], emp["Salary"])
                employee.display()
        except FileNotFoundError:
            print("File not found")
        
    elif choice == 3:
        print("Program Stopped.")
        state = 0
    else:
        print("Please enter a valid choice")
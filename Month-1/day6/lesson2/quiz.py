#pridict the output

class Employee:
    def work(self):
        print("Employee is working")

class Developer(Employee):
    def work(self):
        print("Developer is writing code")

class Manager(Employee):
    def work(self):
        print("Managere is managing the team")

employees = [Employee(), Developer(), Manager()]

for employee in employees:
    employee.work()
    
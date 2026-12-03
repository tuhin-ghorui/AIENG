'''
4. Creating methods
A method is a function defined inside a class.
'''
'''class student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and i am {self.age} years old!")

student1 = student("Rahul", 22)
student2 = student("Amit", 19)

print(student2.name)
print(student1.age)   

student1.introduce()'''

#5. Multiple objects

class student:
    college = "GVM's"
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)


student1 = student("Priya", 67)
student2 = student("Rahul", 80)

#student1.display()

#6. Instance attributes vs class attributes

#print(student1.college)
#print(student2.college)

'''
Q5. Write a Python class called Employee with:
- Attributes: name, salary
- Method: display() that prints both attributes.
'''

class employee:
    active = True
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Name: {self.name}, Salary: {self.salary}")


employee1 = employee("Suraj", 55000)
employee2 = employee("Riya", 40000)

employee1.display()
employee2.display()
print(employee1.active)
employee.active = False
print(employee1.active)
print(employee2.active)
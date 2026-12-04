class Employee:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


class Developer(Employee):
    def __init__(self, name, age, language):
        super().__init__(name, age)
        self.language = language

    def show_language(self):
        print(f"Programming Language: {self.language}")


dev1 = Developer("Tuhin", 20, "Python")

dev1.display()
dev1.show_language()




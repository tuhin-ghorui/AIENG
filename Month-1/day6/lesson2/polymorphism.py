class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

class Cow(Animal):
    def walk(self):
        print("Cow is walking")

dog = Dog()
cat = Cat()
cow = Cow()

animals = [Dog(), Cat(), Cow(), Animal()]

for animal in animals:
    animal.speak()

    

# Inheritance 

class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hi, I'm {self.name}")


class Student(Person):
    def study(self):
        print(f"{self.name} is studying")


if __name__ == "__main__":
    student1 = Student("Lina")
    student1.greet()
    student1.study()

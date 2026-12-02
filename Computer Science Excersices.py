#exercise 1

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age:{self.age}")


if __name__ == "__main__":
    person1 = Person("Lina", 20)
    person1.display_info()

#exercise 2
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # private attribute

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.get_age()}")


if __name__ == "__main__":
    person1 = Person("Lina", 20)
    person1.display_info()

#exercise 3 


class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # private attribute

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.get_age()}")


class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def study(self):
        print(f"{self.name} is studying")


if __name__ == "__main__":
    student1 = Student("Lina", 20)
    student1.display_info()   # inherited name + get_age()
    student1.study()

#exercise` 4
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # private attribute

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.get_age()}")


class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def teach(self):
        print(f"{self.name} is teaching")


if __name__ == "__main__":
    teacher1 = Teacher("Mona", 30)
    teacher1.display_info()   # inherited name + get_age()
    teacher1.teach()

# Exercise 5: Apply Polymorphism

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # private attribute

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.get_age()}")


class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def study(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def teach(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


if __name__ == "__main__":
    student1 = Student("Lina", 20)
    student1.display_info()
    student1.study()
    student1.role()

    print()

    teacher1 = Teacher("Mona", 30)
    teacher1.display_info()
    teacher1.teach()
    teacher1.role()

# Exercise 6: Apply Abstraction

from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # private attribute

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.get_age()}")

    @abstractmethod
    def role(self):
        pass  # must be implemented by every subclass


class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def study(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def teach(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


if __name__ == "__main__":
    student1 = Student("Lina", 20)
    student1.display_info()
    student1.study()
    student1.role()

    print()

    teacher1 = Teacher("Mona", 30)
    teacher1.display_info()
    teacher1.teach()
    teacher1.role()

    print()

    # Person cannot be instantiated directly
    try:
        person1 = Person("Someone", 40)
    except TypeError as e:
        print(f"Cannot create a Person directly: {e}")

# Exercise 7: Add the Principal Class

from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # private attribute

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.get_age()}")

    @abstractmethod
    def role(self):
        pass


class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def study(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def teach(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


class Principal(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def manage_school(self):
        print(f"{self.name} is managing the school")

    def role(self):
        print(f"{self.name} is the principal")


if __name__ == "__main__":
    student1 = Student("Lina", 20)
    student1.display_info()
    student1.study()
    student1.role()

    print()

    teacher1 = Teacher("Mona", 30)
    teacher1.display_info()
    teacher1.teach()
    teacher1.role()

    print()

    principal1 = Principal("Mr. X", 55)
    principal1.display_info()
    principal1.manage_school()
    principal1.role()

# Exercise 8: Add a Guidance Counselor

from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # private attribute

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.get_age()}")

    @abstractmethod
    def role(self):
        pass


class GuidanceCounselor(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def assist_students(self):
        print(f"{self.name} is assisting students")

    def role(self):
        print(f"{self.name} is the guidance counselor")


if __name__ == "__main__":
    # Sample data (the slide didn't give one, so a name/age was picked
    # to match the style of the other exercises)
    counselor1 = GuidanceCounselor("Ms. Reyes", 35)
    counselor1.display_info()
    counselor1.assist_students()
    counselor1.role()

# Exercise 9: Demonstrate All Four Pillars
#
# - Encapsulation : __age is private, only reachable through get_age()
# - Inheritance   : Student, Teacher, Principal all inherit from Person
# - Abstraction   : Person is an abstract class; role() has no body there
# - Polymorphism  : the same role() call produces different behavior
#                   depending on which class the object actually is

from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # private attribute

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.get_age()}")

    @abstractmethod
    def role(self):
        pass


class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def study(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def teach(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


class Principal(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def manage_school(self):
        print(f"{self.name} is managing the school")

    def role(self):
        print(f"{self.name} is the principal")


if __name__ == "__main__":
    student1 = Student("Lina", 20)
    teacher1 = Teacher("Mona", 30)
    principal1 = Principal("Mr. X", 55)

    people = [student1, teacher1, principal1]

    for person in people:
        person.display_info()
        person.role()        # same call, different behavior per class
        print()



# Realization 

from abc import ABC, abstractmethod


class Role(ABC):
    @abstractmethod
    def perform_duty(self):
        pass


class Teacher(Role):
    def __init__(self, name):
        self.name = name

    def perform_duty(self):
        print(f"{self.name} is teaching a class")


if __name__ == "__main__":
    teacher1 = Teacher("Mona")
    teacher1.perform_duty()
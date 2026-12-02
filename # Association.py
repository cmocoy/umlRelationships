# Association: Teacher is associated with a Classroom.
# Both objects can exist independently of each other.

class Classroom:
    def __init__(self, room_number):
        self.room_number = room_number


class Teacher:
    def __init__(self, name, classroom):
        self.name = name
        self.classroom = classroom  # association: just a reference

    def info(self):
        print(f"{self.name} teaches in Room {self.classroom.room_number}")


if __name__ == "__main__":
    room101 = Classroom(101)
    teacher1 = Teacher("Mona", room101)
    teacher1.info()
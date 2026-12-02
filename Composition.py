# Composition: School owns its Classrooms. The Classrooms are
# created by the School and cannot exist without it.

class Classroom:
    def __init__(self, room_number):
        self.room_number = room_number


class School:
    def __init__(self, name, num_classrooms):
        self.name = name
        # composition: School creates its own parts internally
        self.classrooms = [Classroom(i + 1) for i in range(num_classrooms)]

    def list_classrooms(self):
        for c in self.classrooms:
            print(f"{self.name} - Room {c.room_number}")


if __name__ == "__main__":
    school = School("Greenfield High", 3)
    school.list_classrooms()

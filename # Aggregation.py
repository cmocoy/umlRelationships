# Aggregation: Department "has" Teachers, but Teachers can exist
# on their own -- the Department doesn't create or own them.

class Teacher:
    def __init__(self, name):
        self.name = name


class Department:
    def __init__(self, name, teachers):
        self.name = name
        self.teachers = teachers  # aggregation: existing objects passed in

    def list_teachers(self):
        for t in self.teachers:
            print(f"{t.name} works in {self.name}")


if __name__ == "__main__":
    mona = Teacher("Mona")
    john = Teacher("John")
    science_dept = Department("Science", [mona, john])
    science_dept.list_teachers()
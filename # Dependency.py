# Dependency: Teacher depends on Exam only while grading it 
# Exam is used, not stored as a field of Teacher.

class Exam:
    def __init__(self, subject, score):
        self.subject = subject
        self.score = score


class Teacher:
    def __init__(self, name):
        self.name = name

    def grade(self, exam):  # dependency: Exam used here only
        print(f"{self.name} graded the {exam.subject} exam: {exam.score}/100")


if __name__ == "__main__":
    teacher1 = Teacher("Mona")
    math_exam = Exam("Math", 95)
    teacher1.grade(math_exam)
class Student:
    def __init__(self, student_id, name, course, level):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.level = level

    def __str__(self):
        return f"ID: {self.student_id}, Name: {self.name}, Course: {self.course}, Level: {self.level}"

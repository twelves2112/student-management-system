from student import Student
class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student_id, name, course, level):
        student = Student(student_id, name, course, level)
        self.students.append(student)
        print("Student added successfully.")

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        for student in self.students:
            print(student)

    def update_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                student.name = input("Enter new name: ")
                student.course = input("Enter new course: ")
                student.level = input("Enter new level: ")
                print("Student record updated successfully.")
                return
        print("Student not found.")

    def delete_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("Student record deleted successfully.")
                return
        print("Student not found.")

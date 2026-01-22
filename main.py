from student_manager import StudentManager

def main():
    manager = StudentManager()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            student_id = input("Enter student ID: ")
            name = input("Enter student name: ")
            course = input("Enter course: ")
            level = input("Enter level: ")
            manager.add_student(student_id, name, course, level)

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            student_id = input("Enter student ID to update: ")
            manager.update_student(student_id)

        elif choice == "4":
            student_id = input("Enter student ID to delete: ")
            manager.delete_student(student_id)

        elif choice == "5":
            print("Exiting the system...")
            break

        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()

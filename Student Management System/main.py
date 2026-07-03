from student_manager import Student, StudentManager


def display_menu():
    print("\n")
    print("=" * 45)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    print("=" * 45)


def main():
    manager = StudentManager()

    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            try:
                print("\nAdd New Student")
                print("-" * 30)

                roll_no = input("Enter Roll Number: ").strip()
                name = input("Enter Name: ").strip()
                age = int(input("Enter Age: "))
                course = input("Enter Course: ").strip()
                marks = float(input("Enter Marks: "))

                if not roll_no or not name or not course:
                    print("Fields cannot be empty.")
                    continue

                if age <= 0:
                    print("Age must be greater than zero.")
                    continue

                if marks < 0 or marks > 100:
                    print("Marks must be between 0 and 100.")
                    continue

                student = Student(
                    roll_no,
                    name,
                    age,
                    course,
                    marks
                )

                manager.add_student(student)

            except ValueError:
                print("\nInvalid input. Enter valid numbers.")

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            roll_no = input(
                "\nEnter Roll Number to search: "
            ).strip()

            manager.search_student(roll_no)

        elif choice == "4":
            roll_no = input(
                "\nEnter Roll Number to update: "
            ).strip()

            try:
                manager.update_student(roll_no)

            except ValueError:
                print("\nInvalid input.")

        elif choice == "5":
            roll_no = input(
                "\nEnter Roll Number to delete: "
            ).strip()

            confirmation = input(
                "Are you sure? (yes/no): "
            ).lower()

            if confirmation == "yes":
                manager.delete_student(roll_no)
            else:
                print("Delete operation cancelled.")

        elif choice == "6":
            print("\nThank you for using Student Management System.")
            break

        else:
            print("\nInvalid choice. Please select between 1 and 6.")


if __name__ == "__main__":
    main()
from services.student_manager import StudentManager
from services.grade_calculator import GradeCalculator
from models.student import Student
from utils.validators import (
    is_valid_age,
    is_valid_marks,
    is_valid_email,
    is_duplicate_id,
    is_not_empty,
    get_valid_input,
)


def display_menu():
    print("\n" + "=" * 30)
    print("   STUDENT MANAGEMENT SYSTEM")
    print("=" * 30)
    print("1. Add a new student")
    print("2. View all students")
    print("3. Search for a student")
    print("4. Update student information")
    print("5. Delete a student")
    print("6. Manage student marks")
    print("7. Calculate student grades")
    print("8. Exit")
    print("=" * 30)


def add_student_ui(manager):
    print("\n--- Add New Student ---")

    student_id = get_valid_input(
        "Enter Student ID: ",
        lambda x: is_not_empty(x) and not is_duplicate_id(x, manager.students),
        "Error: Student ID is required and must be unique.",
    )

    name = get_valid_input(
        "Enter Name: ",
        is_not_empty,
        "Error: Name cannot be empty.",
    )

    age = get_valid_input(
        "Enter Age: ",
        is_valid_age,
        "Error: Age must be a number between 5 and 100.",
    )

    email = get_valid_input(
        "Enter Email: ",
        is_valid_email,
        "Error: Please enter a valid email address.",
    )

    department = get_valid_input(
        "Enter Department: ",
        is_not_empty,
        "Error: Department cannot be empty.",
    )

    semester = get_valid_input(
        "Enter Semester: ",
        is_not_empty,
        "Error: Semester cannot be empty.",
    )

    student = Student(student_id, name, age, email, department, semester)

    if manager.add_student(student):
        print("Student added successfully!")
    else:
        print("Error: A student with this ID already exists.")


def view_students_ui(manager):
    print("\n--- All Students ---")
    manager.view_students()


def search_student_ui(manager):
    print("\n--- Search Student ---")
    student_id = input("Enter Student ID to search: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    student = manager.search_student(student_id)
    if student:
        student.display_info()
    else:
        print(f"No student found with ID: {student_id}")


def update_student_ui(manager):
    print("\n--- Update Student ---")
    student_id = input("Enter Student ID to update: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    if manager.update_student(student_id):
        print("Student updated successfully!")
    else:
        print(f"No student found with ID: {student_id}")


def delete_student_ui(manager):
    print("\n--- Delete Student ---")
    student_id = input("Enter Student ID to delete: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    if manager.delete_student(student_id):
        print("Student deleted successfully!")
    else:
        print(f"No student found with ID: {student_id}")


def manage_marks_ui(manager):
    print("\n--- Manage Marks ---")
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    student = manager.search_student(student_id)
    if student is None:
        print(f"No student found with ID: {student_id}")
        return

    subject = input("Enter subject name: ").strip()
    if not subject:
        print("Error: Subject name cannot be empty.")
        return

    score_input = get_valid_input(
        f"Enter marks for {subject} (0-100): ",
        is_valid_marks,
        "Error: Marks must be a number between 0 and 100.",
    )

    score = float(score_input)

    if manager.add_marks(student_id, subject, score):
        print(f"Marks for {subject} added/updated successfully!")
    else:
        print(f"No student found with ID: {student_id}")


def calculate_grades_ui(manager, calculator):
    print("\n--- Calculate Grades ---")
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    student = manager.search_student(student_id)
    if student is None:
        print(f"No student found with ID: {student_id}")
        return

    if not student.marks:
        print("No marks recorded for this student.")
        return

    total = calculator.calculate_total(student.marks)
    average = calculator.calculate_average(student.marks)
    grade = calculator.calculate_grade(average)

    print(f"\nResults for {student.name} (ID: {student.student_id}):")
    print(f"Total Marks : {total}")
    print(f"Average     : {average:.2f}")
    print(f"Grade       : {grade}")


def main():
    manager = StudentManager()
    calculator = GradeCalculator()
    manager.load_from_file()

    while True:
        try:
            display_menu()
            choice = input("Enter your choice (1-8): ").strip()

            if choice == "1":
                add_student_ui(manager)
            elif choice == "2":
                view_students_ui(manager)
            elif choice == "3":
                search_student_ui(manager)
            elif choice == "4":
                update_student_ui(manager)
            elif choice == "5":
                delete_student_ui(manager)
            elif choice == "6":
                manage_marks_ui(manager)
            elif choice == "7":
                calculate_grades_ui(manager, calculator)
            elif choice == "8":
                print("\nThank you for using Student Management System. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 8.")
        except KeyboardInterrupt:
            print("\n\nApplication interrupted by user. Goodbye!")
            break
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            print("Returning to main menu...")


if __name__ == "__main__":
    main()

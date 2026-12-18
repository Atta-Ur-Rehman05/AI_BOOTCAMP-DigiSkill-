import json
import os
from models.student import Student


class StudentManager:
    def __init__(self, data_file="data/students.json"):
        self.students = []
        self.data_file = data_file

    def add_student(self, student):
        for existing in self.students:
            if existing.student_id == student.student_id:
                return False
        self.students.append(student)
        self.save_to_file()
        return True

    def view_students(self):
        if not self.students:
            print("No students found.")
            return
        for student in self.students:
            student.display_info()
            print()

    def search_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def update_student(self, student_id):
        student = self.search_student(student_id)
        if student is None:
            return False
        student.update_info()
        self.save_to_file()
        return True

    def delete_student(self, student_id):
        for index, student in enumerate(self.students):
            if student.student_id == student_id:
                self.students.pop(index)
                self.save_to_file()
                return True
        return False

    def add_marks(self, student_id, subject, score):
        student = self.search_student(student_id)
        if student is None:
            return False
        student.marks[subject] = score
        self.save_to_file()
        return True

    def view_marks(self, student_id):
        student = self.search_student(student_id)
        if student is None:
            return None
        return student.marks

    def save_to_file(self):
        data = [student.to_dict() for student in self.students]
        directory = os.path.dirname(self.data_file)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        with open(self.data_file, "w") as file:
            json.dump(data, file, indent=4)

    def load_from_file(self):
        if not os.path.exists(self.data_file):
            print(f"Data file '{self.data_file}' not found. Starting with empty records.")
            return
        try:
            with open(self.data_file, "r") as file:
                content = file.read().strip()
                if not content:
                    print("Data file is empty. Starting with empty records.")
                    return
                data = json.loads(content)
                self.students = [Student.from_dict(item) for item in data]
                print(f"Loaded {len(self.students)} student record(s) from '{self.data_file}'.")
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error loading data file: {e}. Starting with empty records.")
            self.students = []

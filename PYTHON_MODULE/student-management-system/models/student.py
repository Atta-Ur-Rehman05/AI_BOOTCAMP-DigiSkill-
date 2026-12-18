class Student:
    def __init__(self, student_id, name, age, email, department, semester, marks=None):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.email = email
        self.department = department
        self.semester = semester
        self.marks = marks if marks is not None else {}

    def display_info(self):
        print("=" * 40)
        print(f"Student ID   : {self.student_id}")
        print(f"Name         : {self.name}")
        print(f"Age          : {self.age}")
        print(f"Email        : {self.email}")
        print(f"Department   : {self.department}")
        print(f"Semester     : {self.semester}")
        print(f"Marks        : {self.marks}")
        print("=" * 40)

    def update_info(self):
        print(f"\nUpdating info for Student ID: {self.student_id}")
        print("Press Enter to keep current value.")

        try:
            name = input(f"Name [{self.name}]: ").strip()
        except EOFError:
            name = ""
        if name:
            self.name = name

        try:
            age = input(f"Age [{self.age}]: ").strip()
        except EOFError:
            age = ""
        if age:
            self.age = age

        try:
            email = input(f"Email [{self.email}]: ").strip()
        except EOFError:
            email = ""
        if email:
            self.email = email

        try:
            department = input(f"Department [{self.department}]: ").strip()
        except EOFError:
            department = ""
        if department:
            self.department = department

        try:
            semester = input(f"Semester [{self.semester}]: ").strip()
        except EOFError:
            semester = ""
        if semester:
            self.semester = semester

        print("\nStudent information updated successfully!")

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "department": self.department,
            "semester": self.semester,
            "marks": self.marks,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            student_id=data["student_id"],
            name=data["name"],
            age=data["age"],
            email=data["email"],
            department=data["department"],
            semester=data["semester"],
            marks=data.get("marks", {}),
        )

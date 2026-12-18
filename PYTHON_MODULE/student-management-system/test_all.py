import json
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models.student import Student
from services.student_manager import StudentManager
from services.grade_calculator import GradeCalculator
from utils.validators import (
    is_valid_age, is_valid_marks, is_valid_email,
    is_duplicate_id, is_not_empty
)

PASS = 0
FAIL = 0


def check(name, condition, expected=True):
    global PASS, FAIL
    if condition == expected:
        PASS += 1
        print(f"  PASS: {name}")
    else:
        FAIL += 1
        print(f"  FAIL: {name} (got {condition}, expected {expected})")


def test_student_class():
    print("\n=== Student Class Tests ===")

    s = Student("S001", "Alice", 20, "a@x.com", "CS", "Fall", {"Math": 85})
    check("student_id", s.student_id == "S001")
    check("name", s.name == "Alice")
    check("age", s.age == 20)
    check("email", s.email == "a@x.com")
    check("department", s.department == "CS")
    check("semester", s.semester == "Fall")
    check("marks", s.marks == {"Math": 85})

    # Default marks
    s2 = Student("S002", "Bob", 21, "b@x.com", "EE", "Spring")
    check("default marks empty", s2.marks == {})

    # to_dict / from_dict roundtrip
    d = s.to_dict()
    check("to_dict keys", set(d.keys()) == {"student_id", "name", "age", "email", "department", "semester", "marks"})
    s3 = Student.from_dict(d)
    check("from_dict roundtrip id", s3.student_id == "S001")
    check("from_dict roundtrip name", s3.name == "Alice")
    check("from_dict roundtrip marks", s3.marks == {"Math": 85})

    # from_dict with missing marks key
    d_no_marks = {"student_id": "S003", "name": "Carol", "age": 22, "email": "c@x.com", "department": "ME", "semester": "Fall"}
    s4 = Student.from_dict(d_no_marks)
    check("from_dict missing marks defaults to {}", s4.marks == {})


def test_grade_calculator():
    print("\n=== GradeCalculator Tests ===")

    calc = GradeCalculator()

    # Total
    check("total empty", calc.calculate_total({}) == 0)
    check("total single", calc.calculate_total({"Math": 85}) == 85)
    check("total multiple", calc.calculate_total({"Math": 85, "Phys": 78, "Chem": 92}) == 255)

    # Average
    check("average empty", calc.calculate_average({}) == 0)
    check("average single", calc.calculate_average({"Math": 85}) == 85)
    check("average multiple", calc.calculate_average({"Math": 85, "Phys": 78}) == 81.5)

    # Grade boundaries
    check("grade 95 -> A", calc.calculate_grade(95) == "A")
    check("grade 85 -> A", calc.calculate_grade(85) == "A")
    check("grade 84 -> B", calc.calculate_grade(84) == "B")
    check("grade 70 -> B", calc.calculate_grade(70) == "B")
    check("grade 69 -> C", calc.calculate_grade(69) == "C")
    check("grade 60 -> C", calc.calculate_grade(60) == "C")
    check("grade 59 -> D", calc.calculate_grade(59) == "D")
    check("grade 50 -> D", calc.calculate_grade(50) == "D")
    check("grade 49 -> F", calc.calculate_grade(49) == "F")
    check("grade 0 -> F", calc.calculate_grade(0) == "F")


def test_validators():
    print("\n=== Validators Tests ===")

    # Age
    check("age 20 valid", is_valid_age(20) is True)
    check("age 5 valid", is_valid_age(5) is True)
    check("age 100 valid", is_valid_age(100) is True)
    check("age 4 invalid", is_valid_age(4) is False)
    check("age 101 invalid", is_valid_age(101) is False)
    check("age 'abc' invalid", is_valid_age("abc") is False)
    check("age -5 invalid", is_valid_age(-5) is False)

    # Marks
    check("marks 85 valid", is_valid_marks(85) is True)
    check("marks 0 valid", is_valid_marks(0) is True)
    check("marks 100 valid", is_valid_marks(100) is True)
    check("marks 101 invalid", is_valid_marks(101) is False)
    check("marks -1 invalid", is_valid_marks(-1) is False)
    check("marks 'abc' invalid", is_valid_marks("abc") is False)

    # Email
    check("email a@b.com valid", is_valid_email("a@b.com") is True)
    check("email user@domain.edu valid", is_valid_email("user@domain.edu") is True)
    check("email invalid invalid", is_valid_email("invalid") is False)
    check("email '' invalid", is_valid_email("") is False)

    # Duplicate ID
    class FakeStudent:
        def __init__(self, sid):
            self.student_id = sid
    students = [FakeStudent("S001"), FakeStudent("S002")]
    check("duplicate S001", is_duplicate_id("S001", students) is True)
    check("unique S999", is_duplicate_id("S999", students) is False)

    # Not empty
    check("not empty 'hello'", is_not_empty("hello") is True)
    check("not empty '   '", is_not_empty("   ") is False)
    check("not empty ''", is_not_empty("") is False)
    check("not empty None", is_not_empty(None) is False)


def test_student_manager_crud():
    print("\n=== StudentManager CRUD Tests ===")

    mgr = StudentManager(data_file="data/test_crud.json")

    # Add
    s1 = Student("S001", "Alice", 20, "a@x.com", "CS", "Fall", {"Math": 85})
    check("add new student", mgr.add_student(s1) is True)

    # Duplicate
    s_dup = Student("S001", "Dup", 20, "d@x.com", "CS", "Fall")
    check("add duplicate ID", mgr.add_student(s_dup) is False)

    # View
    check("view count", len(mgr.students) == 1)

    # Search
    check("search existing", mgr.search_student("S001") is not None)
    check("search missing", mgr.search_student("S999") is None)

    # Update (non-interactive - just test return value)
    check("update existing", mgr.update_student("S001") is True)
    check("update missing", mgr.update_student("S999") is False)

    # Delete
    check("delete existing", mgr.delete_student("S001") is True)
    check("delete missing", mgr.delete_student("S999") is False)
    check("after delete empty", len(mgr.students) == 0)

    # Cleanup test file
    if os.path.exists("data/test_crud.json"):
        os.remove("data/test_crud.json")


def test_student_manager_persistence():
    print("\n=== StudentManager Persistence Tests ===")

    test_file = "data/test_persist.json"
    if os.path.exists(test_file):
        os.remove(test_file)

    mgr = StudentManager(data_file=test_file)
    mgr.add_student(Student("S001", "Alice", 20, "a@x.com", "CS", "Fall", {"Math": 85}))
    mgr.add_student(Student("S002", "Bob", 21, "b@x.com", "EE", "Fall", {"Phys": 78}))

    # Verify file was created
    check("file created", os.path.exists(test_file) is True)

    # Load into new manager
    mgr2 = StudentManager(data_file=test_file)
    mgr2.load_from_file()
    check("loaded count", len(mgr2.students) == 2)
    check("loaded S001 name", mgr2.search_student("S001").name == "Alice")
    check("loaded S001 marks", mgr2.search_student("S001").marks == {"Math": 85})
    check("loaded S002 name", mgr2.search_student("S002").name == "Bob")

    # Missing file
    mgr3 = StudentManager(data_file="data/does_not_exist.json")
    mgr3.load_from_file()
    check("missing file -> empty", len(mgr3.students) == 0)

    # Empty file
    empty_file = "data/test_empty.json"
    with open(empty_file, "w") as f:
        f.write("")
    mgr4 = StudentManager(data_file=empty_file)
    mgr4.load_from_file()
    check("empty file -> empty", len(mgr4.students) == 0)

    # Cleanup
    for f in [test_file, empty_file]:
        if os.path.exists(f):
            os.remove(f)


def test_marks_and_grades_integration():
    print("\n=== Marks and Grades Integration Tests ===")

    mgr = StudentManager(data_file="data/test_marks.json")
    calc = GradeCalculator()

    mgr.add_student(Student("S001", "Alice", 20, "a@x.com", "CS", "Fall"))
    mgr.add_marks("S001", "Math", 85)
    mgr.add_marks("S001", "Physics", 78)
    mgr.add_marks("S001", "Chemistry", 92)

    marks = mgr.view_marks("S001")
    check("marks stored", marks == {"Math": 85, "Physics": 78, "Chemistry": 92})

    total = calc.calculate_total(marks)
    check("total 255", total == 255)

    avg = calc.calculate_average(marks)
    check("average 85", avg == 85.0)

    grade = calc.calculate_grade(avg)
    check("grade A", grade == "A")

    # Marks for non-existent student
    check("add marks missing student", mgr.add_marks("S999", "Math", 50) is False)
    check("view marks missing student", mgr.view_marks("S999") is None)

    # Cleanup
    if os.path.exists("data/test_marks.json"):
        os.remove("data/test_marks.json")


if __name__ == "__main__":
    test_student_class()
    test_grade_calculator()
    test_validators()
    test_student_manager_crud()
    test_student_manager_persistence()
    test_marks_and_grades_integration()

    print(f"\n{'='*40}")
    print(f"Results: {PASS} passed, {FAIL} failed out of {PASS + FAIL}")
    print(f"{'='*40}")
    if FAIL > 0:
        sys.exit(1)
    else:
        print("All tests passed!")

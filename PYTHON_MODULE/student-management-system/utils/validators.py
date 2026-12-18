import re


def is_valid_age(age):
    """Check if age is a positive integer within a reasonable range."""
    try:
        age_int = int(age)
        return 5 <= age_int <= 100
    except (ValueError, TypeError):
        return False


def is_valid_marks(marks):
    """Check if marks are a number between 0 and 100."""
    try:
        score = float(marks)
        return 0 <= score <= 100
    except (ValueError, TypeError):
        return False


def is_valid_email(email):
    """Basic email format validation."""
    if not email or "@" not in email or "." not in email:
        return False
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None


def is_duplicate_id(student_id, students):
    """Check if a student ID already exists in the list."""
    for student in students:
        if student.student_id == student_id:
            return True
    return False


def is_not_empty(value):
    """Check if a string value is not empty after stripping."""
    return value is not None and value.strip() != ""


def get_valid_input(prompt, validator, error_message):
    """Prompt user until valid input is provided."""
    while True:
        value = input(prompt).strip()
        if validator(value):
            return value
        print(error_message)

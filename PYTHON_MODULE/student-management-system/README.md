# Student Management System (CLI)

A beginner-friendly console-based Student Management System built with core Python.
No external libraries, frameworks, or databases — just Python built-ins, OOP, and JSON.

## Features

- Add a new student
- View all students
- Search for a student by ID
- Update student information
- Delete a student
- Manage student marks (add/update subject scores)
- Calculate total, average, and letter grade
- JSON-based data persistence (auto-save on every change)

## Project Structure

```
student-management-system/
├── main.py                     # Entry point: menu loop & user interaction
├── README.md                   # Project documentation
├── .gitignore                  # Git ignore rules
├── test_all.py                 # Comprehensive test suite
│
├── models/                     # Data models
│   ├── __init__.py
│   └── student.py              # Student class: attributes, display_info, update_info, to_dict, from_dict
│
├── services/                   # Business logic
│   ├── __init__.py
│   ├── student_manager.py      # CRUD operations + JSON save/load
│   └── grade_calculator.py     # Total, average, letter grade calculation
│
├── utils/                      # Helper utilities
│   ├── __init__.py
│   └── validators.py           # Input validation: age, marks, email, duplicate ID, non-empty
│
└── data/                       # Persistent storage
    └── students.json           # JSON file storing student records
```

## File Responsibilities

| File | Responsibility |
|------|----------------|
| `main.py` | Entry point. Displays the main menu, reads user choice, validates input, calls service methods. Handles `KeyboardInterrupt` and unexpected errors. |
| `models/student.py` | Defines the `Student` class with attributes (id, name, age, email, department, semester, marks) and methods (`display_info`, `update_info`, `to_dict`, `from_dict`). |
| `services/student_manager.py` | Defines `StudentManager` class. Holds a list of `Student` objects. Implements add, view, search, update, delete, add_marks, view_marks, save_to_file, load_from_file. |
| `services/grade_calculator.py` | Defines `GradeCalculator` class. Pure functions to compute total, average, and letter grade from marks. |
| `utils/validators.py` | Helper functions to validate age (5-100), marks (0-100), email format, duplicate student IDs, and non-empty strings. |
| `data/students.json` | Persistent storage. Loaded at startup, saved after every change. |

## How Files Communicate

```
main.py  ──calls──►  student_manager.py  ──uses──►  student.py
       │              │                       ▲
       │              └──uses──►  grade_calculator.py
       │
       └──uses──►  validators.py
```

1. `main.py` instantiates `StudentManager` and `GradeCalculator`.
2. `StudentManager` creates and stores `Student` objects in a list.
3. `GradeCalculator` receives marks from `StudentManager` and returns computed values.
4. `validators.py` is called by `main.py` to check input before processing.

## Grading System

| Grade | Average Score |
|-------|---------------|
| A     | 85–100        |
| B     | 70–84         |
| C     | 60–69         |
| D     | 50–59         |
| F     | Below 50      |

Marks must be between 0 and 100.

## Getting Started

### Prerequisites

- Python 3.x installed

### Run the Application

```bash
cd student-management-system
python main.py
```

### Menu Options

| Choice | Action |
|--------|--------|
| 1 | Add a new student (with input validation) |
| 2 | View all students |
| 3 | Search for a student by ID |
| 4 | Update student information |
| 5 | Delete a student |
| 6 | Manage student marks (add/update subject scores) |
| 7 | Calculate student grades (total, average, letter grade) |
| 8 | Exit the application |

## Data Persistence

Student records are automatically saved to `data/students.json` after every add, update, delete, or marks operation. When the application starts, it loads existing records from the file. Missing, empty, or corrupt JSON files are handled gracefully.

## Running Tests

A comprehensive test suite is included:

```bash
python test_all.py
```

Tests cover:
- `Student` class: attributes, `to_dict`, `from_dict` roundtrip
- `GradeCalculator`: total, average, all grade boundaries (A–F)
- `validators`: age, marks, email, duplicate ID, non-empty checks
- `StudentManager`: CRUD operations, duplicate prevention, JSON save/load, missing/empty/corrupt file handling
- Marks and grades integration

## Validation Rules

| Field | Rule |
|-------|------|
| Student ID | Required, must be unique |
| Name | Required, non-empty |
| Age | Integer between 5 and 100 |
| Email | Valid format (must contain @ and .) |
| Department | Required, non-empty |
| Semester | Required, non-empty |
| Marks | Number between 0 and 100 |

## Built With

- Python 3.x (standard library only)
- `json` module for data persistence
- `os` module for file path operations
- `re` module for email validation

## License

This project is open source and available for educational use.

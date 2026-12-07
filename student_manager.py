
"""Student Management System - Lab 2.

Add students, calculate grades and save student records.
"""

import json
from datetime import date
from pathlib import Path
from statistics import mean

# Location where student records are saved.
DATA_FILE = Path(__file__).resolve().parent / "data" / "students.json"


def load_students(path: Path) -> list[dict]:
    """Load student records from a JSON file."""
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_students(path: Path, students: list[dict]) -> None:
    """Save student records to a JSON file."""
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=2)


def next_id(students: list[dict]) -> int:
    """Generate a unique student ID."""
    return max(
        (student["id"] for student in students),
        default=0
    ) + 1


def average(marks: dict[str, int]) -> float | None:
    """Calculate a student's average mark."""
    if not marks:
        return None

    return round(mean(marks.values()), 1)


def grade_band(mark: float | None) -> str:
    """Return the grade band for a student's average."""
    if mark is None:
        return "No marks"
    if mark >= 70:
        return "Distinction"
    if mark >= 60:
        return "Merit"
    if mark >= 50:
        return "Pass"

    return "Fail"


def describe_start(start_date: str, today: date) -> str:
    """Describe how long ago a course started or when it starts."""
    days = (date.fromisoformat(start_date) - today).days

    if days > 0:
        return f"starts in {days} days"

    return f"{-days / 365.25:.1f} years"


def show_students(students: list[dict], today: date) -> None:
    """Display all student records in a table."""
    if not students:
        print("No students to show.")
        return

    print(
        f"{'ID':<4}{'Name':<20}{'Course':<22}"
        f"{'Status':<10}{'Average':<9}{'Grade':<13}"
        f"{'Studying for'}"
    )

    for student in students:
        mark = average(student["marks"])
        shown = "-" if mark is None else mark

        print(
            f"{student['id']:<4}{student['name']:<20}"
            f"{student['course']:<22}{student['status']:<10}"
            f"{shown:<9}{grade_band(mark):<13}"
            f"{describe_start(student['start_date'], today)}"
        )


def create_student(students: list[dict]) -> dict:
    """Ask for details and return a new student dictionary."""
    return {
        "id": next_id(students),
        "name": input("Name: "),
        "email": input("Email: "),
        "phone": input("Phone number: "),
        "course": input("Course: "),
        "start_date": input("Start date (YYYY-MM-DD): "),
        "status": "Applied",
        "marks": {},
    }


def class_average(students: list[dict]) -> float | None:
    """Calculate the average of all student averages."""
    averages = [
        average(student["marks"])
        for student in students
        if student["marks"]
    ]

    if not averages:
        return None

    return round(mean(averages), 1)


def count_by_course(students: list[dict]) -> dict:
    """Count the number of students on each course."""
    course_counts = {}

    for student in students:
        course = student["course"]

        if course not in course_counts:
            course_counts[course] = 0

        course_counts[course] += 1

    return course_counts


def main() -> None:
    """Load, display, add and save student records."""
    today = date.today()
    students = load_students(DATA_FILE)

    print(
        f"Student Management System, "
        f"{today.strftime('%d %B %Y')}\n"
    )

    show_students(students, today)

    answer = input("\nAdd a student? (yes/no): ")

    if answer.strip().lower() == "yes":
        student = create_student(students)
        students.append(student)

        save_students(DATA_FILE, students)

        print(
            f"\nAdded {student['name']} "
            f"with ID {student['id']}.\n"
        )

        show_students(students, today)

    result = class_average(students)

    print(
        "\nClass average:",
        result if result is not None else "No marks yet"
    )

    print("\nStudents per course:")

    for course, total in count_by_course(students).items():
        print(f"{course}: {total}")


if __name__ == "__main__":
    main()

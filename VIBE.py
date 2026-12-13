#Kevin Ezeta
#CIS261
#WK10 VIBE Coding

from typing import TypedDict


DATA_FILE = "student_grades.txt"


class Student(TypedDict):
    name: str
    id: str
    test1: float
    test2: float
    test3: float
    average: float
    grade: str


def calculate_average(test1: float, test2: float, test3: float) -> float:
    return (test1 + test2 + test3) / 3


def calculate_grade(average: float) -> str:
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def make_student(name: str, student_id: str, scores: list[float]) -> Student:
    average = calculate_average(scores[0], scores[1], scores[2])
    return {
        "name": name,
        "id": student_id,
        "test1": scores[0],
        "test2": scores[1],
        "test3": scores[2],
        "average": average,
        "grade": calculate_grade(average),
    }


def load_students(filename: str = DATA_FILE) -> list[Student]:
    students: list[Student] = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}: expected 7 fields.")
                    continue

                name, student_id = fields[0].strip(), fields[1].strip()
                try:
                    scores = [float(value) for value in fields[2:5]]
                    saved_average = float(fields[5])
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}: scores must be numbers.")
                    continue

                if (
                    not name
                    or not student_id
                    or any(not 0 <= score <= 100 for score in scores)
                    or not 0 <= saved_average <= 100
                    or not fields[6].strip()
                ):
                    print(f"Skipping invalid record on line {line_number}: invalid student data.")
                    continue
                students.append(make_student(name, student_id, scores))
    except FileNotFoundError:
        print("No saved records found. Starting with an empty student list.")
    except OSError as error:
        print(f"Error loading student records: {error}")
    return students


def save_students(students: list[Student], filename: str = DATA_FILE) -> bool:
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as error:
        print(f"Error saving student records: {error}")
        return False

    print(f"Saved {len(students)} student record(s) to {filename}.")
    return True


def prompt_text(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be empty.")
        elif "|" in value:
            print("The pipe character (|) cannot be used in this field.")
        else:
            return value


def prompt_score(test_number: int) -> float:
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if not 0 <= score <= 100:
            print("Scores must be between 0 and 100.")
            continue
        return score


def add_student(students: list[Student]) -> None:
    print("\nAdd a Student")
    name = prompt_text("Student name: ")
    student_id = prompt_text("Student ID: ")
    scores = [prompt_score(test_number) for test_number in range(1, 4)]
    student = make_student(name, student_id, scores)
    students.append(student)
    print(
        f"Added {student['name']}: average {student['average']:.2f}, "
        f"grade {student['grade']}."
    )
    save_students(students)


def display_students(students: list[Student]) -> None:
    if not students:
        print("\nNo student records to display.")
        return

    print("\nStudent Records")
    print(
        f"{'Name':<22} {'Student ID':<14} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>7}"
    )
    print("-" * 82)
    for student in students:
        print(
            f"{student['name']:<22} {student['id']:<14} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>9.2f} "
            f"{student['grade']:>7}"
        )


def display_statistics(students: list[Student]) -> None:
    if not students:
        print("\nNo student records available for class statistics.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)
    print("\nClass Statistics")
    print(f"Highest average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest average:  {lowest['average']:.2f} ({lowest['name']})")
    print(f"Class average:   {class_average:.2f}")


def search_student(students: list[Student]) -> None:
    if not students:
        print("\nNo student records available to search.")
        return

    query = input("\nEnter all or part of the student's name: ").strip().casefold()
    if not query:
        print("Search name cannot be empty.")
        return

    matches = [
        student for student in students if query in student["name"].casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No students found matching '{query}'.")


def main() -> None:
    students = load_students()
    print("\nStudent Grade Calculator")

    while True:
        print(
            "\n[A]dd student  [D]isplay students  [C]lass statistics  "
            "[S]earch by name  [V]iew save  [ESC] Exit"
        )
        choice = input("Choose an option (type ESC to exit): ").strip().casefold()

        if choice in {"\x1b", "esc"}:
            save_students(students)
            print("Goodbye!")
            break
        if choice in {"a", "add"}:
            add_student(students)
        elif choice in {"d", "display"}:
            display_students(students)
        elif choice in {"c", "statistics"}:
            display_statistics(students)
        elif choice in {"s", "search"}:
            search_student(students)
        elif choice in {"v", "save"}:
            save_students(students)
        else:
            print("Invalid option. Please choose an option from the menu.")


if __name__ == "__main__":
    main()

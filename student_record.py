import csv
import json
import os

DATA_DIR = "data"
CSV_FILE = os.path.join(DATA_DIR, "students.csv")
JSON_FILE = os.path.join(DATA_DIR, "students.json")
FIELDS = ["student_id", "name", "age", "course", "email"]

def ensure_files():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()
    if not os.path.exists(JSON_FILE):
        with open(JSON_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4)

def load_students(storage):
    ensure_files()
    try:
        if storage == "json":
            with open(JSON_FILE, encoding="utf-8") as f:
                data = json.load(f)
                if not isinstance(data, list):
                    raise ValueError("JSON must contain a list")
                return data
        with open(CSV_FILE, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except (OSError, ValueError, csv.Error) as error:
        print("Read error:", error)
        return []

def save_students(students, storage):
    ensure_files()
    try:
        if storage == "json":
            with open(JSON_FILE, "w", encoding="utf-8") as f:
                json.dump(students, f, indent=4)
        else:
            with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(students)
        return True
    except (OSError, TypeError, csv.Error) as error:
        print("Save error:", error)
        return False

def add_student(storage):
    students = load_students(storage)
    sid = input("Student ID: ").strip()
    if not sid or any(s["student_id"] == sid for s in students):
        print("ID is empty or already exists.")
        return
    name = input("Name: ").strip()
    try:
        age = int(input("Age: "))
        if age <= 0:
            raise ValueError("Age must be positive")
    except ValueError as error:
        print("Invalid age:", error)
        return
    course = input("Course: ").strip()
    email = input("Email: ").strip()
    students.append({"student_id": sid, "name": name, "age": str(age),
                     "course": course, "email": email})
    if save_students(students, storage):
        print("Student added successfully.")

def view_students(storage):
    students = load_students(storage)
    if not students:
        print("No records found.")
        return
    print("\nID | Name | Age | Course | Email")
    print("-" * 65)
    for s in students:
        print(f'{s["student_id"]} | {s["name"]} | {s["age"]} | {s["course"]} | {s["email"]}')

def search_student(storage):
    sid = input("Enter student ID to search: ").strip()
    result = next((s for s in load_students(storage) if s["student_id"] == sid), None)
    print(result if result else "Student not found.")

def update_student(storage):
    students = load_students(storage)
    sid = input("Enter student ID to update: ").strip()
    for s in students:
        if s["student_id"] == sid:
            course = input("New course (Enter to keep): ").strip()
            email = input("New email (Enter to keep): ").strip()
            if course: s["course"] = course
            if email: s["email"] = email
            if save_students(students, storage): print("Record updated.")
            return
    print("Student not found.")

def delete_student(storage):
    students = load_students(storage)
    sid = input("Enter student ID to delete: ").strip()
    updated = [s for s in students if s["student_id"] != sid]
    if len(updated) == len(students):
        print("Student not found.")
    elif save_students(updated, storage):
        print("Record deleted.")

def show_courses(storage):
    courses = [s["course"] for s in load_students(storage) if s.get("course")]
    print(sorted(courses, key=lambda item: item.lower()))

def main():
    ensure_files()
    while True:
        choice = input("\nStorage (1 CSV / 2 JSON): ").strip()
        if choice == "1": storage = "csv"; break
        if choice == "2": storage = "json"; break
        print("Choose 1 or 2.")
    actions = {"1": add_student, "2": view_students, "3": search_student,
               "4": update_student, "5": delete_student, "6": show_courses}
    while True:
        print("\n--- STUDENT RECORD MANAGEMENT ---")
        print("1 Add  2 View  3 Search  4 Update  5 Delete  6 List Courses  7 Change Storage  0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0":
                print("Thank you!")
                break
            elif choice == "7":
                storage = "json" if storage == "csv" else "csv"
                print("Storage changed to", storage.upper())
            elif choice in actions:
                actions[choice](storage)
            else:
                print("Invalid menu choice.")
        except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted.")
        except Exception as error:
            print("Unexpected error:", error)

if __name__ == "__main__":
    main()

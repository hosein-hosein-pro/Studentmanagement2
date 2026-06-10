import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    name = input("Student name: ")
    age = input("Student age: ")

    students.append({
        "name": name,
        "age": age
    })

    save_students(students)
    print("Student added successfully.")


def show_students(students):
    if not students:
        print("No students found.")
        return

    for i, student in enumerate(students, start=1):
        print(f"{i}. Name: {student['name']} | Age: {student['age']}")


def search_student(students):
    keyword = input("Enter student name: ").lower()

    found = False

    for student in students:
        if keyword in student["name"].lower():
            print(student)
            found = True

    if not found:
        print("Student not found.")


def delete_student(students):
    name = input("Enter student name to delete: ")

    for student in students:
        if student["name"].lower() == name.lower():
            students.remove(student)
            save_students(students)
            print("Student deleted.")
            return

    print("Student not found.")


def main():
    students = load_students()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            show_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            delete_student(students)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
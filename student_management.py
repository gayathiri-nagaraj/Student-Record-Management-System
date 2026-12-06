
import json
import os

FILE_NAME = "students.json"
students = []


# Load student records
def load_students():
    global students

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                students = json.load(file)

        except (json.JSONDecodeError, OSError):
            students = []
            print("Unable to load student records.")

    else:
        students = []


# Save student records
def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add Student
def add_student():
    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID is required!")
        return

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()
    department = input("Enter Department: ").strip()

    try:
        age = int(input("Enter Age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid age!")
        return

    if not name or not department:
        print("All fields are required!")
        return

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "department": department
    }

    students.append(student)
    save_students()

    print("Student added successfully!")


# View Students
def view_students():
    if not students:
        print("No student records found!")
        return

    for student in students:
        print("---------------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Department:", student["department"])


# Search Student
def search_student():
    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("Student Found!")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Department:", student["department"])
            return

    print("Student not found!")


# Update Student
def update_student():
    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("Student Found!")

            name = input("Enter New Name: ").strip()
            department = input("Enter New Department: ").strip()

            try:
                age = int(input("Enter New Age: "))

                if age <= 0:
                    print("Age must be greater than zero!")
                    return

            except ValueError:
                print("Please enter a valid age!")
                return

            if not name or not department:
                print("All fields are required!")
                return

            student["name"] = name
            student["age"] = age
            student["department"] = department

            save_students()
            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete Student
def delete_student():
    student_id = input("Enter Student ID to delete: ").strip()

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Main Menu
def main():
    load_students()

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()

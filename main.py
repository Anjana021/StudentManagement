
students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    students.append({
        "name": name,
        "roll": roll
    })

    print("Student added successfully!")

def view_students():
    if len(students) == 0:
        print("No students found.")
    else:
        print("\nStudent Details:")
        for student in students:
            print(student["roll"], "-", student["name"])

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
def welcome():
    print("Welcome to Student Management System!")
def display_message():
    print("New feature branch is working!")

import os

FILE_NAME = "students.txt"

def student_exists(roll_no):
    if not os.path.exists(FILE_NAME):
        return False

    with open(FILE_NAME, "r") as file:
        for record in file:
            roll, _, _ = record.strip().split(",")
            if roll == roll_no:
                return True
    return False

def add_student():
    roll = input("Enter Roll Number: ")

    if student_exists(roll):
        print("Roll Number already exists!")
        return

    name = input("Enter Student Name: ")
    course = input("Enter Course: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{roll},{name},{course}\n")

    print("Student added successfully!")

def view_students():
    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as file:
        records = file.readlines()

    if not records:
        print("No records found.")
        return

    print("\n{:<10} {:<25} {:<15}".format("Roll No", "Name", "Course"))
    print("-" * 55)

    for record in records:
        roll, name, course = record.strip().split(",")
        print("{:<10} {:<25} {:<15}".format(roll, name, course))

def search_student():
    roll_no = input("Enter Roll Number: ")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as file:
        for record in file:
            roll, name, course = record.strip().split(",")
            if roll == roll_no:
                print("\nStudent Found")
                print(f"Roll No : {roll}")
                print(f"Name    : {name}")
                print(f"Course  : {course}")
                return

    print("Student not found.")

def update_student():
    roll_no = input("Enter Roll Number to Update: ")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    updated_records = []
    found = False

    with open(FILE_NAME, "r") as file:
        for record in file:
            roll, name, course = record.strip().split(",")

            if roll == roll_no:
                found = True
                new_name = input("Enter New Name: ")
                new_course = input("Enter New Course: ")
                updated_records.append(f"{roll},{new_name},{new_course}\n")
            else:
                updated_records.append(record)

    with open(FILE_NAME, "w") as file:
        file.writelines(updated_records)

    if found:
        print("Student updated successfully!")
    else:
        print("Student not found.")

def delete_student():
    roll_no = input("Enter Roll Number to Delete: ")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    records = []
    found = False

    with open(FILE_NAME, "r") as file:
        for record in file:
            roll, name, course = record.strip().split(",")

            if roll != roll_no:
                records.append(record)
            else:
                found = True

    with open(FILE_NAME, "w") as file:
        file.writelines(records)

    if found:
        print("Student deleted successfully!")
    else:
        print("Student not found.")

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")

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
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
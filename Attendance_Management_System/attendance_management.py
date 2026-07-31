import csv
from datetime import datetime

STUDENT_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"


def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")

    with open(STUDENT_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name])

    print("Student added successfully!")


def view_students():
    try:
        with open(STUDENT_FILE, "r") as file:
            reader = csv.reader(file)

            print("\n----- Student List -----")

            for row in reader:
                print("Student ID:", row[0], "| Name:", row[1])

    except FileNotFoundError:
        print("No students found.")


def mark_attendance():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")

    status = input("Enter attendance (Present/Absent): ").capitalize()

    date = datetime.now().strftime("%Y-%m-%d")

    with open(ATTENDANCE_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name, date, status])

    print("Attendance marked successfully!")


def view_attendance():
    try:
        with open(ATTENDANCE_FILE, "r") as file:
            reader = csv.reader(file)

            print("\n----- Attendance Records -----")

            for row in reader:
                print(
                    "Student ID:", row[0],
                    "| Name:", row[1],
                    "| Date:", row[2],
                    "| Status:", row[3]
                )

    except FileNotFoundError:
        print("No attendance records found.")


def main():
    while True:

        print("\n===== ATTENDANCE MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Mark Attendance")
        print("4. View Attendance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            mark_attendance()

        elif choice == "4":
            view_attendance()

        elif choice == "5":
            print("Thank you for using Attendance Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


main()

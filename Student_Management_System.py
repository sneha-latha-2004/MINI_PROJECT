import json

FILE_NAME = "students.json"

def load_students():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


class Student:

    def __init__(self, usn, name, college, grade, sem):
        self.usn = usn
        self.name = name
        self.college = college
        self.grade = grade
        self.sem = sem

    def to_dict(self):

        return {
            "USN": self.usn,
            "Name": self.name,
            "College": self.college,
            "Grade": self.grade,
            "Semester": self.sem
        }


def add_student():

    students = load_students()

    usn = input("Enter USN: ")
    name = input("Enter Student Name: ")
    college = input("Enter College Name: ")
    grade = input("Enter Grade: ")
    sem = input("Enter Semester: ")

    student = Student(usn, name, college, grade, sem)

    students.append(student.to_dict())

    save_students(students)

    print("Student added successfully!")


def update_student():

    students = load_students()

    usn = input("Enter USN to update: ")

    for s in students:

        if s["USN"] == usn:

            s["Name"] = input("Enter new name: ")
            s["College"] = input("Enter new college: ")
            s["Grade"] = input("Enter new grade: ")
            s["Semester"] = input("Enter new semester: ")

            save_students(students)

            print("Student updated successfully!")

            return

    print("Student not found.")


def delete_student():

    students = load_students()

    usn = input("Enter USN to delete: ")

    new_students = [s for s in students if s["USN"] != usn]

    if len(new_students) == len(students):

        print("Student not found")

    else:

        save_students(new_students)

        print("Student deleted successfully")


def search_student():

    students = load_students()

    usn = input("Enter USN to search: ")

    for s in students:

        if s["USN"] == usn:

            print("\nStudent Found")

            print("USN:", s["USN"])
            print("Name:", s["Name"])
            print("College:", s["College"])
            print("Grade:", s["Grade"])
            print("Semester:", s["Semester"])

            return

    print("Student not found")


def display_students():

    students = load_students()

    if not students:

        print("No student records found")

        return

    for s in students:

        print("-----------------------------")

        print("USN:", s["USN"])
        print("Name:", s["Name"])
        print("College:", s["College"])
        print("Grade:", s["Grade"])
        print("Semester:", s["Semester"])

def main():

    while True:

        print("\n----- Student Management System -----")

        print("1 Add Student")
        print("2 Update Student")
        print("3 Delete Student")
        print("4 Search Student")
        print("5 Display Students")
        print("6 Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            add_student()

        elif choice == "2":

            update_student()

        elif choice == "3":

            delete_student()

        elif choice == "4":

            search_student()

        elif choice == "5":

            display_students()

        elif choice == "6":

            print("Program Ended")

            break

        else:

            print("Invalid choice")


main()
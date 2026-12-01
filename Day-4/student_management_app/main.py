

FILE_NAME = "students.txt"


students = [
    {"id": 101, "name": "Rohit", "age": 25, "course": "Python", "marks": 85},
    {"id": 102, "name": "Amit", "age": 23, "course": "React", "marks": 90},
    {"id": 103, "name": "Sneha", "age": 24, "course": "Python", "marks": 78},
    {"id": 104, "name": "Priya", "age": 22, "course": "Java", "marks": 95},
    {"id": 105, "name": "Rahul", "age": 26, "course": "Python", "marks": 72}
]


def add_student():

    try:
        student_id = int(input("Enter Student ID: "))

        for student in students:
            if student["id"] == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter Student Name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        age = int(input("Enter Student Age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

        course = input("Enter Course: ").strip()

        if not course:
            print("Course cannot be empty!")
            return

        marks = float(input("Enter Marks: "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100!")
            return

        student = {
            "id": student_id,
            "name": name,
            "age": age,
            "course": course,
            "marks": marks
        }

        students.append(student)

        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Please enter valid numeric values.")


def view_students():

    if not students:
        print("No student records found!")
        return

    print("\n========== STUDENT RECORDS ==========")

    for student in students:

        print("-------------------------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Marks:", student["marks"])

    print("-------------------------------------")


def search_by_id():

    try:
        student_id = int(input("Enter Student ID: "))

        for student in students:

            if student["id"] == student_id:
                print("\nStudent Found!")
                print(student)
                return

        print("Student not found!")

    except ValueError:
        print("Please enter a valid numeric ID!")


def search_by_name():

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    found = False

    for student in students:

        if student["name"].lower() == name.lower():
            print("\nStudent Found!")
            print(student)
            found = True

    if not found:
        print("Student not found!")


def sort_by_name():

    if not students:
        print("No student records found!")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student["name"].lower()
    )

    print("\nStudents Sorted By Name:")

    for student in sorted_students:
        print(student["name"], "-", student["marks"])


def sort_by_marks():

    if not students:
        print("No student records found!")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student["marks"],
        reverse=True
    )

    print("\nStudents Sorted By Marks:")

    for student in sorted_students:
        print(student["name"], "-", student["marks"])


def update_student():

    try:
        student_id = int(input("Enter Student ID to update: "))

        for student in students:

            if student["id"] == student_id:

                print("Student Found!")
                print("1. Update Name")
                print("2. Update Age")
                print("3. Update Course")
                print("4. Update Marks")

                choice = input("Enter your choice: ")

                if choice == "1":
                    name = input("Enter New Name: ").strip()

                    if name:
                        student["name"] = name
                    else:
                        print("Name cannot be empty!")
                        return

                elif choice == "2":
                    age = int(input("Enter New Age: "))

                    if age <= 0:
                        print("Invalid age!")
                        return

                    student["age"] = age

                elif choice == "3":
                    course = input("Enter New Course: ").strip()

                    if not course:
                        print("Course cannot be empty!")
                        return

                    student["course"] = course

                elif choice == "4":
                    marks = float(input("Enter New Marks: "))

                    if not 0 <= marks <= 100:
                        print("Marks must be between 0 and 100!")
                        return

                    student["marks"] = marks

                else:
                    print("Invalid choice!")
                    return

                print("Student updated successfully!")
                return

        print("Student not found!")

    except ValueError:
        print("Invalid input! Please enter valid numeric values.")


def delete_student():

    try:
        student_id = int(input("Enter Student ID to delete: "))

        for student in students:

            if student["id"] == student_id:

                students.remove(student)

                print("Student deleted successfully!")
                return

        print("Student not found!")

    except ValueError:
        print("Please enter a valid numeric ID!")


def find_top_students():

    top_students = [
        student for student in students
        if student["marks"] > 80
    ]

    if not top_students:
        print("No students scored above 80!")
        return

    print("\nStudents Scoring Above 80:")

    for student in top_students:
        print(student["name"], "-", student["marks"])


def save_students():

    try:
        with open(FILE_NAME, "w") as file:

            for student in students:

                line = (
                    f'{student["id"]},'
                    f'{student["name"]},'
                    f'{student["age"]},'
                    f'{student["course"]},'
                    f'{student["marks"]}\n'
                )

                file.write(line)

        print("Student records saved successfully!")

    except OSError:
        print("Unable to save student records!")


def load_students():

    try:
        with open(FILE_NAME, "r") as file:

            loaded_students = []

            for line in file:

                student_id, name, age, course, marks = (
                    line.strip().split(",")
                )

                student = {
                    "id": int(student_id),
                    "name": name,
                    "age": int(age),
                    "course": course,
                    "marks": float(marks)
                }

                loaded_students.append(student)

            students.clear()
            students.extend(loaded_students)

        print("Student records loaded successfully!")

    except FileNotFoundError:
        print("Student file does not exist!")

    except (ValueError, OSError):
        print("Unable to load records. Check the file format!")


def main():

    while True:

        print("\n====================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student By ID")
        print("4. Search Student By Name")
        print("5. Sort Students By Name")
        print("6. Sort Students By Marks")
        print("7. Update Student")
        print("8. Delete Student")
        print("9. Find Students Scoring Above 80")
        print("10. Save Records To File")
        print("11. Load Records From File")
        print("12. Exit")

        try:
            choice = int(input("\nEnter Your Choice: "))

            print("DEBUG: Selected choice:", choice)
            print("DEBUG: Total students:", len(students))

            if choice == 1:
                add_student()

            elif choice == 2:
                print("DEBUG: View option selected")
                print("DEBUG: Student count:", len(students))
                view_students()

            elif choice == 3:
                search_by_id()

            elif choice == 4:
                search_by_name()

            elif choice == 5:
                sort_by_name()

            elif choice == 6:
                sort_by_marks()

            elif choice == 7:
                update_student()

            elif choice == 8:
                delete_student()

            elif choice == 9:
                find_top_students()

            elif choice == 10:
                save_students()

            elif choice == 11:
                load_students()

            elif choice == 12:
                print("Thank you for using Student Management System!")
                break

            else:
                print("Invalid choice! Please select 1-12.")

        except ValueError:
            print("Invalid input! Please enter a number.")


if __name__ == "__main__":
    main()

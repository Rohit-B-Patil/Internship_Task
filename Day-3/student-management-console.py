
class Student:

    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print("--------------------------------")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("--------------------------------")


class StudentManagement:

    def __init__(self):

        self.__students = {}

    def add_student(self):
        student_id = input("Enter Student ID: ")

        if student_id in self.__students:
            print("Student ID already exists!")
            return

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")

        student = Student(student_id, name, age, course)

        self.__students[student_id] = student

        print("Student added successfully!")

    def view_students(self):
        if not self.__students:
            print("No student records found!")
            return

        for student in self.__students.values():
            student.display_details()

    def search_student(self):
        student_id = input("Enter Student ID to search: ")

        if student_id in self.__students:
            self.__students[student_id].display_details()
        else:
            print("Student not found!")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        if student_id not in self.__students:
            print("Student not found!")
            return

        student = self.__students[student_id]

        student.name = input("Enter New Name: ")
        student.age = int(input("Enter New Age: "))
        student.course = input("Enter New Course: ")

        print("Student updated successfully!")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        if student_id in self.__students:
            del self.__students[student_id]
            print("Student deleted successfully!")
        else:
            print("Student not found!")


def main():

    management = StudentManagement()

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                management.add_student()

            elif choice == "2":
                management.view_students()

            elif choice == "3":
                management.search_student()

            elif choice == "4":
                management.update_student()

            elif choice == "5":
                management.delete_student()

            elif choice == "6":
                print("Thank you for using Student Management System!")
                break

            else:
                print("Invalid choice! Please try again.")

        except ValueError:
            print("Invalid input! Please enter a valid age.")


if __name__ == "__main__":
    main()

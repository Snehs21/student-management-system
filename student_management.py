
import json
import os

# ---------- Student Class ----------
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


# ---------- Manager Class ----------
class StudentManager:
    FILE_NAME = "students.json"

    def __init__(self):
        self.students = {}
        self.load_students()

    def load_students(self):
        if os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "r") as file:
                self.students = json.load(file)

    def save_students(self):
        with open(self.FILE_NAME, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self, student_id, name, grade):
        if student_id in self.students:
            print("❌ Student ID already exists!")
            return

        student = Student(student_id, name, grade)
        self.students[student_id] = student.to_dict()
        self.save_students()
        print("✅ Student added successfully!")

    def update_student(self, student_id, name, grade):
        if student_id not in self.students:
            print("❌ Student not found!")
            return

        self.students[student_id]["name"] = name
        self.students[student_id]["grade"] = grade
        self.save_students()
        print("✅ Student updated successfully!")

    def delete_student(self, student_id):
        if student_id not in self.students:
            print("❌ Student not found!")
            return

        del self.students[student_id]
        self.save_students()
        print("✅ Student deleted successfully!")

    def list_students(self):
        if not self.students:
            print("📭 No student records found.")
            return

        print("\n📋 Student Records")
        print("-" * 40)
        print(f"{'ID':<10}{'Name':<15}{'Grade':<10}")
        print("-" * 40)

        for student in self.students.values():
            print(f"{student['id']:<10}{student['name']:<15}{student['grade']:<10}")

        print("-" * 40)


# ---------- CLI Menu ----------
def main():
    manager = StudentManager()

    while True:
        print("\n🎓 Student Management System")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            sid = input("Enter Student ID: ")
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            manager.add_student(sid, name, grade)

        elif choice == "2":
            sid = input("Enter Student ID to update: ")
            name = input("Enter New Name: ")
            grade = input("Enter New Grade: ")
            manager.update_student(sid, name, grade)

        elif choice == "3":
            sid = input("Enter Student ID to delete: ")
            manager.delete_student(sid)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

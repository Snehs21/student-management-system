
import streamlit as st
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
            return False
        self.students[student_id] = Student(
            student_id, name, grade
        ).to_dict()
        self.save_students()
        return True

    def update_student(self, student_id, name, grade):
        if student_id not in self.students:
            return False
        self.students[student_id]["name"] = name
        self.students[student_id]["grade"] = grade
        self.save_students()
        return True

    def delete_student(self, student_id):
        if student_id not in self.students:
            return False
        del self.students[student_id]
        self.save_students()
        return True

    def get_students(self):
        return list(self.students.values())


# ---------- Streamlit UI ----------
st.set_page_config(page_title="Student Management System", layout="centered")

st.title("🎓 Student Management System")
st.markdown("Manage student records using **Streamlit + Python OOP**")

manager = StudentManager()

menu = st.sidebar.radio(
    "Navigation",
    ["Add Student", "Update Student", "Delete Student", "View Students"]
)

# ---------- Add Student ----------
if menu == "Add Student":
    st.subheader("➕ Add New Student")

    student_id = st.text_input("Student ID")
    name = st.text_input("Student Name")
    grade = st.text_input("Grade")

    if st.button("Add Student"):
        if not student_id or not name or not grade:
            st.warning("⚠️ All fields are required")
        elif manager.add_student(student_id, name, grade):
            st.success("✅ Student added successfully")
        else:
            st.error("❌ Student ID already exists")

# ---------- Update Student ----------
elif menu == "Update Student":
    st.subheader("✏️ Update Student")

    student_id = st.text_input("Student ID to Update")
    name = st.text_input("New Name")
    grade = st.text_input("New Grade")

    if st.button("Update Student"):
        if manager.update_student(student_id, name, grade):
            st.success("✅ Student updated successfully")
        else:
            st.error("❌ Student not found")

# ---------- Delete Student ----------
elif menu == "Delete Student":
    st.subheader("🗑️ Delete Student")

    student_id = st.text_input("Student ID to Delete")

    if st.button("Delete Student"):
        if manager.delete_student(student_id):
            st.success("✅ Student deleted successfully")
        else:
            st.error("❌ Student not found")

# ---------- View Students ----------
elif menu == "View Students":
    st.subheader("📋 Student Records")

    students = manager.get_students()

    if students:
        st.table(students)
    else:
        st.info("No student records available")

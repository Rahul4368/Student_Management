import json
import os


class Student:
    def __init__(self, roll_no, name, age, course, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks,
            "grade": self.calculate_grade()
        }


class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self.load_students()

    def load_students(self):
        if not os.path.exists(self.filename):
            return []

        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self, student):
        for existing_student in self.students:
            if existing_student["roll_no"] == student.roll_no:
                print("Student already exists.")
                return

        self.students.append(student.to_dict())
        self.save_students()
        print("Student added successfully.")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            print("\n-------------------------")
            print("Roll No:", student["roll_no"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("Marks:", student["marks"])
            print("Grade:", student["grade"])

    def search_student(self, roll_no):
        for student in self.students:
            if student["roll_no"] == roll_no:
                print(student)
                return

        print("Student not found.")

    def delete_student(self, roll_no):
        for student in self.students:
            if student["roll_no"] == roll_no:
                self.students.remove(student)
                self.save_students()
                print("Student deleted successfully.")
                return

        print("Student not found.")
from src.services.student_service import StudentService
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/app.log"),
        logging.StreamHandler()
    ]
)

class StudentInformationSystem:
    def __init__(self):
        self.student_service = StudentService()
        self.logger = logging.getLogger(__name__)

    def display_menu(self):
        print("\n=== Student Information System ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. View Student by ID")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

    def add_student(self):
        name = input("Enter student name: ")
        email = input("Enter student email: ")
        course = input("Enter student course: ")
        year_level = input("Enter year level: ")

        new_student = {
            "student_id": None,
            "name": name,
            "email": email,
            "course": course,
            "year_level": year_level
        }

        student = self.student_service.add_student(new_student)
        print(f"Student added successfully! ID: {student['student_id']}")

    def view_all_students(self):
        print("\n--- All Students ---")
        students = self.student_service.get_all_students()
        if not students:
            print("No students found.")
            return
        for s in students:
            print(f"ID: {s['student_id']}, Name: {s['name']}, Email: {s['email']}, Course: {s['course']}")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-6): ")
            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_all_students()
            elif choice == "3":
                sid = input("Enter Student ID: ")
                student = self.student_service.get_student(sid)
                if student:
                    print(student)
                else:
                    print("Student not found.")
            elif choice == "4":
                print("Update function not implemented yet.")
            elif choice == "5":
                print("Delete function not implemented yet.")
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")

if __name__ == "__main__":
    app = StudentInformationSystem()
    app.run()

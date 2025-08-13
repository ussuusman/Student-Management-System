import json
import os

DATA_FILE = "data.json"

# main Python program

class Student:
    def __init__(self, roll_no, name, age, grade):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.grade = grade
# __init__ method to initialize student details or it is a constructor 
# eg: self.Roll_no = Roll_no is used to assign the value of the parameter Roll_no to the instance variable self.Roll_no
    def display_information(self):
        print(f"Roll No: {self.roll_no}, Name: {self.name}, Age: {self.age}, Grade: {self.grade}")
# display_information: This method prints the student’s details in a readable format.

# Test It with __main__

# def main():
#     student1 = Student(316,"Charan",22,"A")
#     student2 = Student(318,"Usman",21,"B")
#     student3 = Student(319,"Upendra",21,"A")

#     student1.display_information()
#     student2.display_information()
#     student3.display_information()

# if __name__ == "__main__":
#     main() #- main() is your entry point for testing.
# O/P: Welcome to Student Management System
# Roll No: 316, Name: Charan, Age: 22, Grade: A
# Roll No: 318, Name: Usman, Age: 21, Grade: B
# Roll No: 319, Name: Upendra, Age: 21, Grade: A

# This is only text case so we can remove test case or use comments

#  Menu Structure
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            raw_data = json.load(f)
            return [Student(**s) for s in raw_data]
    return []
def save_data(students):
    with open(DATA_FILE, "w") as f:
        json.dump([s.__dict__ for s in students], f, indent=2)
def show_menu():
    print("Welcome to Student Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Search Student")
    print("5. Update Student")
    print("6. Exit")
def main():
    # print("Welcome to Student Management System")
    students = load_data()
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            print("\n➕ Add New Student")
            name = input("Enter Name: ").strip()
            roll_no = input("Enter Roll No: ").strip()
            age = input("Enter Age: ").strip()
            grade = input("Enter Grade: ").strip()

            if not name or not roll_no or not age or not grade:
                print("⚠️ All fields are required.")
            elif not age.isdigit() or not (5 <= int(age) <= 100):
                print("⚠️ Age must be a number between 5 and 100.")
            elif any(s.roll_no == roll_no for s in students):
                print(f"❌ Roll number '{roll_no}' already exists.")
            else:
                new_student = Student(roll_no, name, int(age), grade)
                students.append(new_student)
                print(f"✅ Student '{name}' added successfully.")
        elif choice == "2":
            print("\n📋 Student List")
            if not students:
                print("⚠️ No students found.")
            else:
                for student in students:
                    student.display_information()
        # option delete
        elif choice == "3":
            print("\n Delete Student")
            roll_to_delete = input("Enter roll number to delete: ").strip()

            # Search for student
            student = next((s for s in students if s.roll_no == roll_to_delete), None)

            if not student:
                print(f"No student found with roll number '{roll_to_delete}'.")
            else:
                confirm = input(f"Are you sure you want to delete '{student.name}'? (y/N): ").strip().lower()
                if confirm == 'y':
                    students.remove(student)
                    print("Student deleted successfully.")
                else:
                    print("Deletion cancelled.")
        elif choice == "4":
            print("\n Search Student")
            keyword = input("Enter roll number to search: ").strip()
            found = False
            for student in students:
                if student.roll_no == keyword:
                    student.display_information()
                    found = True
            if not found:
                print("No matching student found.")
        elif choice == "5":
            print("\n Update Student")
            roll_to_update = input("Enter roll number to update: ").strip()
            student = next((s for s in students if s.roll_no == roll_to_update), None)
            if not student:
                print(f"No student found with roll number '{roll_to_update}'.")
            else:
                print("Press enter to keep existing value")
                new_name  = input(f"Enter new name [{student.name}]: ").strip()
                if new_name:
                    student.name = new_name

                new_age = input(f"Age [{student.age}]: ").strip()
                if new_age:
                    if new_age.isdigit():
                        student.age = int(new_age)
                    else:
                        print("⚠️ Invalid age. Keeping old value.")

                new_grade = input(f"Grade [{student.grade}]: ").strip()
                if new_grade:
                    student.grade = new_grade

                    print("✅ Student updated successfully.")
        


        # Option Exit
        elif choice == "6":
            save_data(students)
            print("👋 Data saved. Exiting...")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()




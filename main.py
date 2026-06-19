"""
main.py
Core script of the project.
Driver script that provides the UI and routes data between modules.
"""

import students_ops as ops
import analytics as ana

def print_menu():
    """Displays the main user interface options."""
    print("==========================")
    print("Student Analytics Manager")
    print("==========================")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Topper Student")
    print("6. Class Analytics")
    print("7. Rank wise Students")
    print("8. Exit Program")

def add_student():
    """Gathers user input, validates types, and routes to the data layer."""
    print("=== Adding Student ===")
    id = input("Enter id: ").strip()
    name = input("Enter name: ").strip()
    gender = input("Enter gender (m/f): ").strip().lower()
    phone = input("Enter phone: ").strip()
    attendance = input("Enter attendance: ").strip()
    marks = input("Enter comma sep marks value (eg 80,90,95) : ").strip()

    if gender!="m" and gender!="f":
        print(f"Error: Invalid gender (m or f) : {gender}")
        return

    try:
        attendance = float(attendance)
    except ValueError:
        print(f"Error: Invalid attendance (numeric) : {attendance}")
        return
    
    try:
        marks = [float(x.strip()) for x in marks.split(',')]
    except ValueError:
        print(f"Error: Marks must be numeric values seperated by commas")
        return
    
    ops.add_student(id, name, gender, phone, attendance, marks)

def display_students():
    """Routes the display request to the operations module."""
    print("=== Displaying Students ===")
    ops.display_information()

def search_student():
    """Gathers search key and routes to the operations module."""
    print("=== Searching Student ===")
    key = input("Enter id(preferred) or name to search: ").strip().lower()
    if not key:
        print("Error: No search key entered to search")
        return
    ops.search_student(key)

def delete_student():
    """Gathers ID and routes the deletion request to the operations module."""
    print("=== Deleting Student ===")
    id = input("Enter id to delete: ").strip()
    if not id:
        print("Error: No id entered to delete")
        return
    ops.delete_student(id)

def topper_student():
    """Routes global data to the analytics module to find the highest performer."""
    print("=== Fetching Topper Student ===")
    ana.get_topper(ops.students)

def class_analytics():
    """Routes global data to the analytics module for statistical breakdown."""
    print("=== Calculating Class Analytics ===")
    ana.get_analytics(ops.students)

def rank_wise_students():
    """Routes global data to the analytics module to generate a leaderboard."""
    print("=== Analyzing Best Performers ===")
    ana.rank_students(ops.students)

def exit_program():
    """Safely terminates the application loop."""
    print("Exiting program ...")

# main app loop
while True:
    print_menu()
    choice = input("Enter Choice: ").strip()
    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        topper_student()
    elif choice == "6":
        class_analytics()
    elif choice == "7":
        rank_wise_students()
    elif choice == "8":
        exit_program()
        break
    else:
        print(f"Error: Invalid choice {choice}! Must be any one of the value between 1 and 8")
    
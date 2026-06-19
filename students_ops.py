"""
students_ops.py
Script handling core data operations.
Manages the global state and executes Create, Read, Update, and Delete actions.
"""

# Global database (Dictionary of Dictionaries for O(1) lookups)
students = {
    "101": {
        "personal_info": {"name": "Ashok", "gender": "m", "phone": "12345-67890"},
        "academic_info": {"attendance": 76.89, "marks": [68, 56, 82]}
    },
    "102": {
        "personal_info": {"name": "Geetha", "gender": "f", "phone": "44444-55555"},
        "academic_info": {"attendance": 87.98, "marks": [80, 75, 90]}
    }
}

def add_student(id, name, gender, phone, attendance, marks):
    """
    Creates a new student record and adds it to the global database.
    Prevents duplicate IDs.

    Args:
        id (str): Unique identifier for the student.
        name (str): Full name of the student.
        gender (str): Gender character ('m' or 'f').
        phone (str): Contact number.
        attendance (float): Attendance percentage.
        marks (list of float): List of academic scores.
    """
    if id in students:
        print(f"Error: Student with {id} already exsts")
        return
    personal_info = {"name": name, "gender": gender, "phone": phone}
    academic_info = {"attendance": attendance, "marks": marks}
    students[id] = {
        "personal_info" : personal_info,
        "academic_info" : academic_info
    }
    print(f"Success: Student with new id {id} created")

def display_information():
    """
    Iterates through the global database and prints all students in a formatted table.
    """
    if len(students) == 0:
        print("Error: No Students data to display")
        return

    print("ID NAME GENDER ATTENDANCE")
    print("----------------------------------")
    for studentId in students:
        student = students[studentId]
        personal_info = student['personal_info']
        academic_info = student['academic_info']
        name = personal_info['name']
        gender = personal_info['gender']
        attendance = academic_info['attendance']
        print(f"{studentId} {name} {gender} {attendance:.2f}")
    print("----------------------\n")

def search_student_by_id(id):
    """
    Looks up a student using their unique ID (Fast O(1) lookup).

    Args:
        id (str): The target student ID.

    Returns:
        dict: The student's nested dictionary data, or None if not found.
    """
    if id in students:
        return students[id]
    else:
        return None
    
def search_student_by_name(name):
    """
    Scans the database to find all students matching a specific name (case-insensitive).

    Args:
        name (str): The target name to search for.

    Returns:
        list: A list of matching student dictionaries.
    """
    target = name.strip().lower()
    results = []
    for student in students:
        student_name = students[student]['personal_info']['name'].strip().lower()
        if target == student_name:
            results.append(students[student])
    return results

def search_student(key):
    """
    Smart search that checks for an ID match first, then falls back to a name search.
    Prints formatted results directly to the console.

    Args:
        key (str): The ID or Name entered by the user.
    """
    results = []

    student_by_id = search_student_by_id(key)
    if student_by_id:
        results.append(student_by_id)
    else:
        results.extend(search_student_by_name(key))
    
    if not results:
        print(f"Error: No Student with {key} id or name exists in data")
        return
    
    print("\n--Search Results--\n")
    for student in results:
        name = student['personal_info']['name']
        attendance = student['academic_info']['attendance']
        marks = student['academic_info']['marks']
        print(f"Name: {name} | Attendance: {attendance:.2f}% | Marks: {marks}")
    print("----------------------\n")

def delete_student(id):
    """
    Permanently removes a student from the global database using their ID.

    Args:
        id (str): The ID of the student to remove.
    """
    if id in students:
        students.pop(id)
        print(f"Success: Student with {id} deleted.")
    else:
        print(f"Error: No Student with {id} id found to delete")
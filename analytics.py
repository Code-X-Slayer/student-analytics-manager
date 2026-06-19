"""
analytics.py
Script providing mathematical and statistical analysis.
Pure functions that isolate number-crunching from state operations.
"""

def calculate_average(marks_list):
    """
    Calculates the arithmetic mean of a list of numbers.

    Args:
        marks_list (list of float): The list of scores.

    Returns:
        float: The average score (returns 0 if list is empty).
    """
    if len(marks_list) == 0:
        return 0
    total_marks = sum(marks_list)
    count = len(marks_list)
    return total_marks / count


def get_highest_average(students):
    """
    Finds the single highest average score across the entire class.

    Args:
        students (dict): The global students database.

    Returns:
        float: The maximum average found.
    """
    if len(students) == 0:
        return 0
    highest_average = -1
    for student in students:
        marks = students[student]['academic_info']['marks']
        average = calculate_average(marks)
        highest_average = max(highest_average, average)
    return highest_average

def get_lowest_average(students):
    """
    Finds the single lowest average score across the entire class.

    Args:
        students (dict): The global students database.

    Returns:
        float: The minimum average found.
    """
    if len(students) == 0:
        return 0
    lowest_average = 9999
    for student in students:
        marks = students[student]['academic_info']['marks']
        average = calculate_average(marks)
        lowest_average = min(lowest_average, average)
    return lowest_average

def get_class_average(students):
    """
    Calculates the cumulative average of all students combined.

    Args:
        students (dict): The global students database.

    Returns:
        float: The overall class average.
    """
    if len(students) == 0:
        return 0
    total = 0
    for student in students:
        marks = students[student]['academic_info']['marks']
        average = calculate_average(marks)
        total += average
    return total / len(students)


def get_topper(students):
    """
    Identifies and prints the details of the student with the highest average.

    Args:
        students (dict): The global students database.
    """
    if len(students) == 0:
        print(f"No Students marks data exists to calculate")
        return
    max_perfomer = None
    highest_average = get_highest_average(students)
    for student in students:
        marks = students[student]['academic_info']['marks']
        average = calculate_average(marks)
        if average == highest_average:
            max_perfomer = student
            break
    print("Top Performer")
    print("-------------")
    print(f"Name: {students[max_perfomer]['personal_info']['name']}")
    print(f"Average: {highest_average:.2f}")

def get_analytics(students):
    """
    Generates and prints a high-level statistical overview of the entire class.

    Args:
        students (dict): The global students database.
    """
    if len(students) == 0:
        print("Error: No Students data found to provide analytics")
        return
    print("Class level Analytics")
    print("--------------------")
    print(f"Total Students: {len(students)}")
    print(f"Highest Average: {get_highest_average(students):.2f}")
    print(f"Lowest Average: {get_lowest_average(students):.2f}")
    print(f"Class Average: {get_class_average(students):.2f}")

def rank_students(students):
    """
    Sorts all students from highest average to lowest and prints a leaderboard.

    Args:
        students (dict): The global students database.
    """
    if(len(students) == 0):
        print("Error: No Students marks data to order by average marks")
        return
    
    avearge_list = []
    for student in students:
        name = students[student]['personal_info']['name']
        marks = students[student]['academic_info']['marks']
        average = calculate_average(marks)
        avearge_list.append((name, average))

    avearge_list.sort(key= lambda x: x[1], reverse=True)
    
    print("Class Rankings")
    print("--------------")
    for index, (name, average) in enumerate(avearge_list, start=1):
        print(f"{index}. {name} - {average:.2f}%")
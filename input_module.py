# ============================================================
#   input_module.py
#   Handles all user input for the Grade Checker program.
# ============================================================


def get_student_name():
    """Prompt the user to enter the student's name."""
    name = input("Enter student name: ").strip()
    return name


def get_number_of_courses():
    """Prompt the user for the number of courses and validate input."""
    while True:
        try:
            num = int(input("How many courses did you take this semester? "))
            if num <= 0:
                print("Please enter a positive number of courses.")
            else:
                return num
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_course_details(course_number):
    """Prompt the user for a course name, credit unit, and score."""
    print(f"\n--- Course {course_number} ---")
    course_name = input("  Course name: ").strip()

    while True:
        try:
            credit_unit = int(input("  Credit unit (e.g. 2 or 3): "))
            if credit_unit <= 0:
                print("  Credit unit must be a positive number.")
            else:
                break
        except ValueError:
            print("  Invalid input. Please enter a whole number.")

    while True:
        try:
            score = float(input("  Score (0 - 100): "))
            if 0 <= score <= 100:
                break
            else:
                print("  Score must be between 0 and 100.")
        except ValueError:
            print("  Invalid input. Please enter a number.")

    return course_name, credit_unit, score

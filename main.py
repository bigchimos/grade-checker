# ============================================================
#   main.py
#   Entry point for the Grade Checker program (modular version).
#   Imports and coordinates all other modules.
# ============================================================

from input_module import get_student_name, get_number_of_courses, get_course_details
from logic_module import process_courses, calculate_gpa
from output_module import display_result_table


def main():
    print("=" * 65)
    print("   NIGERIAN UNIVERSITY GRADE CHECKER (5.0 CGPA SCALE)")
    print("=" * 65)

    # Step 1: Get input
    student_name = get_student_name()
    num_courses = get_number_of_courses()

    # Step 2: Process logic
    courses = process_courses(num_courses, get_course_details)
    gpa = calculate_gpa(courses)

    # Step 3: Display output
    display_result_table(student_name, courses, gpa)


if __name__ == "__main__":
    main()

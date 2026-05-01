# ============================================================
#   logic_module.py
#   Handles all grading logic and GPA calculation.
# ============================================================


def get_grade_and_point(score):
    """Return the letter grade and grade point for a given score."""
    if score >= 70:
        return "A", 5.0
    elif score >= 60:
        return "B", 4.0
    elif score >= 50:
        return "C", 3.0
    elif score >= 45:
        return "D", 2.0
    elif score >= 40:
        return "E", 1.0
    else:
        return "F", 0.0


def calculate_gpa(courses):
    """
    Calculate the GPA from a list of course results.
    Each course is a dict: {name, credit_unit, score, grade, grade_point}
    GPA = sum(credit_unit * grade_point) / sum(credit_unit)
    """
    total_quality_points = sum(c["credit_unit"] * c["grade_point"] for c in courses)
    total_credit_units = sum(c["credit_unit"] for c in courses)

    if total_credit_units == 0:
        return 0.0

    gpa = total_quality_points / total_credit_units
    return round(gpa, 2)


def get_class_of_degree(gpa):
    """Return the class of degree based on GPA."""
    if gpa >= 4.50:
        return "First Class Honours"
    elif gpa >= 3.50:
        return "Second Class Upper (2:1)"
    elif gpa >= 2.40:
        return "Second Class Lower (2:2)"
    elif gpa >= 1.50:
        return "Third Class"
    elif gpa >= 1.00:
        return "Pass"
    else:
        return "Fail"


def process_courses(num_courses, get_course_details_fn):
    """
    Collect and process all course details.
    Accepts a function reference for getting course details (from input_module).
    Returns a list of course result dictionaries.
    """
    courses = []
    for i in range(1, num_courses + 1):
        course_name, credit_unit, score = get_course_details_fn(i)
        grade, grade_point = get_grade_and_point(score)
        courses.append({
            "name": course_name,
            "credit_unit": credit_unit,
            "score": score,
            "grade": grade,
            "grade_point": grade_point
        })
    return courses

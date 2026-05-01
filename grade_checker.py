# ============================================================
#   GRADE CHECKER PROGRAM — NIGERIAN 5.0 CGPA SCALE
#   Task 1: Single file, broken into functions
# ============================================================


# ---------- INPUT FUNCTIONS ----------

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


# ---------- LOGIC FUNCTIONS ----------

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


def process_courses(num_courses):
    """Collect and process all course details, returning a list of course results."""
    courses = []
    for i in range(1, num_courses + 1):
        course_name, credit_unit, score = get_course_details(i)
        grade, grade_point = get_grade_and_point(score)
        courses.append({
            "name": course_name,
            "credit_unit": credit_unit,
            "score": score,
            "grade": grade,
            "grade_point": grade_point
        })
    return courses


# ---------- OUTPUT FUNCTIONS ----------

def display_result_table(student_name, courses, gpa):
    """Display a formatted result table for the student."""
    class_of_degree = get_class_of_degree(gpa)

    print("\n" + "=" * 65)
    print(f"  SEMESTER RESULT — {student_name.upper()}")
    print("=" * 65)
    print(f"  {'Course':<25} {'Credit':>6}  {'Score':>6}  {'Grade':>5}  {'Point':>5}")
    print("-" * 65)

    for course in courses:
        print(
            f"  {course['name']:<25} {course['credit_unit']:>6}  "
            f"{course['score']:>6.1f}  {course['grade']:>5}  {course['grade_point']:>5.1f}"
        )

    print("-" * 65)
    print(f"  GPA: {gpa:.2f} / 5.00")
    print(f"  Class of Degree: {class_of_degree}")
    print("=" * 65)


# ---------- MAIN FUNCTION ----------

def main():
    print("=" * 65)
    print("   NIGERIAN UNIVERSITY GRADE CHECKER (5.0 CGPA SCALE)")
    print("=" * 65)

    student_name = get_student_name()
    num_courses = get_number_of_courses()
    courses = process_courses(num_courses)
    gpa = calculate_gpa(courses)
    display_result_table(student_name, courses, gpa)


if __name__ == "__main__":
    main()

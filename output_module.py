# ============================================================
#   output_module.py
#   Handles all result display and output formatting.
# ============================================================

from logic_module import get_class_of_degree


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

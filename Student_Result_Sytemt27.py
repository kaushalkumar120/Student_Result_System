from typing import List, Dict

# ------------------ INPUT FUNCTIONS ------------------

def get_valid_marks(subject: str) -> float:
    """Get valid marks between 0-100"""
    while True:
        try:
            marks = float(input(f"Enter marks for {subject}: "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("❌ Marks must be between 0 and 100!")
        except ValueError:
            print("❌ Please enter a valid number!")

def get_student_details() -> Dict:
    """Take student input"""
    print("\n" + "="*40)
    print("📝 ENTER STUDENT DETAILS")
    print("="*40)

    name = input("👤 Name: ").strip().title()
    roll = input("🆔 Roll No: ").strip().upper()

    subjects = ["Math", "Science", "English", "Computer", "History"]
    marks = []

    print("\n📚 Enter Marks (0-100):")
    for sub in subjects:
        marks.append(get_valid_marks(sub))

    return {
        "name": name,
        "roll": roll,
        "marks": marks
    }

# ------------------ CALCULATION ------------------

def calculate_result(student: Dict) -> Dict:
    """Calculate total, percentage, grade, result"""
    total = sum(student["marks"])
    percentage = total / len(student["marks"])

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "Fail"

    result = "Pass" if percentage >= 50 else "Fail"

    student.update({
        "total": round(total, 2),
        "percentage": round(percentage, 2),
        "grade": grade,
        "result": result
    })

    return student

# ------------------ DISPLAY ------------------

def display_student(student: Dict):
    """Display single student result"""
    print("\n" + "🎓 STUDENT RESULT".center(40, "="))
    print(f"Name       : {student['name']}")
    print(f"Roll No    : {student['roll']}")
    print(f"Total      : {student['total']}/500")
    print(f"Percentage : {student['percentage']}%")
    print(f"Grade      : {student['grade']}")
    print(f"Result     : {student['result']}")
    print("="*40)

def display_all_students(students: List[Dict]):
    """Display all students in table format"""
    if not students:
        print("\n❌ No records found!")
        return

    print("\n" + "📋 ALL STUDENT RESULTS".center(70, "="))
    print(f"{'S.No':<5}{'Name':<15}{'Roll':<10}{'Total':<10}{'%':<8}{'Grade':<8}{'Result':<10}")
    print("-"*70)

    for i, s in enumerate(students, 1):
        print(f"{i:<5}{s['name']:<15}{s['roll']:<10}{s['total']:<10}"
              f"{s['percentage']:<8}{s['grade']:<8}{s['result']:<10}")

    print("="*70)

# ------------------ FILE SAVE ------------------

def save_to_file(students: List[Dict]):
    """Save results to file"""
    try:
        with open("student_results.txt", "w") as f:
            f.write("STUDENT RESULT SYSTEM\n")
            f.write("="*50 + "\n")

            for s in students:
                f.write(f"\nName: {s['name']}\n")
                f.write(f"Roll: {s['roll']}\n")
                f.write(f"Total: {s['total']}/500\n")
                f.write(f"Percentage: {s['percentage']}%\n")
                f.write(f"Grade: {s['grade']}\n")
                f.write(f"Result: {s['result']}\n")
                f.write("-"*30 + "\n")

        print("\n💾 Results saved successfully!")
    except Exception as e:
        print(f"❌ Error: {e}")

# ------------------ MAIN ------------------

def main():
    students = []

    print("🎓 Welcome to Student Result System")
    print("="*40)

    while True:
        student = get_student_details()
        student = calculate_result(student)

        display_student(student)
        students.append(student)

        choice = input("\n➕ Add another student? (y/n): ").lower()
        if choice != 'y':
            break

    display_all_students(students)
    save_to_file(students)

    print("\n✨ Thank you! Program finished.")

# ------------------ RUN ------------------

if __name__ == "__main__":
    main()
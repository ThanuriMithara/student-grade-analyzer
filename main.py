# Week 1

# Grade
def get_grade(average):
    if average >= 75:
        return "A"
    elif average >= 65:
        return "B"
    elif average >= 55:
        return "C"
    elif average >= 40:
        return "S"
    else:
        return "F"


      
# Input
def get_marks(subjects):
    marks = {}
    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks for {subject}: "))
                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a number.")
    return marks


    # Calculations
def calculate(marks):
    total = sum(marks.values())
    average = total / len(marks)
    return total, average


# Report
def show_report(student):
    print("\n===== REPORT CARD =====")
    print("Name:", student["name"])
    for subject, mark in student["marks"].items():
        print(f"{subject}: {mark}")
    print("Total:", student["total"])
    print("Average:", round(student["average"], 2))
    print("Grade:", student["grade"])
    print("Status:", student["status"])

    # Save
def save_report(student):
    with open("reports.txt", "a") as file:
        file.write("===== REPORT CARD =====\n")
        file.write(f"Name: {student['name']}\n")
        for subject, mark in student["marks"].items():
            file.write(f"{subject}: {mark}\n")
        file.write(f"Total: {student['total']}\n")
        file.write(f"Average: {round(student['average'], 2)}\n")
        file.write(f"Grade: {student['grade']}\n")
        file.write(f"Status: {student['status']}\n\n")


SUBJECTS = ["Maths", "Science", "English"]


def analyze_student(name, marks):
    total, average = calculate(marks)
    return {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": get_grade(average),
        "status": "Pass" if average >= 40 else "Fail",
    }


def run_terminal():
    subjects = SUBJECTS
    students = []

    while True:
        name = input("\nEnter student name (or type 'done' to finish): ")
        if name.lower() == "done":
            break

        marks = get_marks(subjects)
        student = analyze_student(name, marks)
        students.append(student)
        show_report(student)
        save_report(student)

        # Summary
    if students:
        best = max(students, key=lambda s: s["average"])
        class_avg = sum(s["average"] for s in students) / len(students)
        print("\n===== CLASS SUMMARY =====")
        print("Students:", len(students))
        print("Class average:", round(class_avg, 2))
        print("Top student:", best["name"], "-", round(best["average"], 2))


if __name__ == "__main__":
    run_terminal()

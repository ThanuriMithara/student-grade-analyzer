import tkinter as tk
from tkinter import ttk

from main import SUBJECTS, analyze_student, save_report


def run_app():
    window = tk.Tk()
    window.title("Student Grade Analyzer")
    window.minsize(400, 330)
    window.columnconfigure(0, weight=1)

    panel = ttk.Frame(window, padding=20)
    panel.grid(sticky="ew")
    panel.columnconfigure(1, weight=1)
    ttk.Label(panel, text="Student Grade Analyzer", font=("Segoe UI", 16, "bold")).grid(
        row=0, columnspan=2, sticky="w", pady=(0, 12)
    )

    entries = {}
    values = {}
    fields = ["Student name", *SUBJECTS]
    for row, field in enumerate(fields, start=1):
        ttk.Label(panel, text=field).grid(row=row, column=0, sticky="w", padx=(0, 16))
        values[field] = tk.StringVar()
        entry = ttk.Entry(panel, textvariable=values[field])
        entry.grid(row=row, column=1, sticky="ew", pady=4)
        entries[field] = entry

    result = tk.StringVar()
    feedback = tk.StringVar()
    student = None

    def clear_result(*_):
        nonlocal student
        student = None
        result.set("")
        feedback.set("")
        save_button.state(["disabled"])

    def calculate_result(event=None):
        nonlocal student
        clear_result()
        name = entries["Student name"].get().strip()
        if not name:
            feedback.set("Enter the student's name.")
            entries["Student name"].focus_set()
            return

        marks = {}
        for subject in SUBJECTS:
            try:
                mark = float(entries[subject].get())
            except ValueError:
                mark = float("nan")
            if not 0 <= mark <= 100:
                feedback.set(f"Enter a mark from 0 to 100 for {subject}.")
                entries[subject].focus_set()
                return
            marks[subject] = mark

        student = analyze_student(name, marks)
        result.set(
            f"Total: {student['total']:g} / {100 * len(SUBJECTS)}\n"
            f"Average: {student['average']:.2f}%\n"
            f"Grade: {student['grade']}    Status: {student['status']}"
        )
        save_button.state(["!disabled"])

    def save_result():
        if student is None:
            return
        try:
            save_report(student)
        except (OSError, UnicodeError) as error:
            feedback.set(f"Could not save the report: {error}")
            return
        feedback.set("Report saved to reports.txt.")
        save_button.state(["disabled"])

    button_row = len(fields) + 1
    ttk.Button(panel, text="Calculate", command=calculate_result).grid(
        row=button_row, column=0, sticky="w", pady=10
    )
    save_button = ttk.Button(panel, text="Save report", command=save_result)
    save_button.grid(row=button_row, column=1, sticky="w", pady=10)
    save_button.state(["disabled"])
    ttk.Label(panel, textvariable=result).grid(row=button_row + 1, columnspan=2, sticky="w")
    ttk.Label(panel, textvariable=feedback, wraplength=350).grid(
        row=button_row + 2, columnspan=2, sticky="w", pady=(8, 0)
    )

    for value in values.values():
        value.trace_add("write", clear_result)
    entries["Student name"].focus_set()
    window.bind("<Return>", calculate_result)
    window.mainloop()


if __name__ == "__main__":
    run_app()

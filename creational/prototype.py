# prototype.py
# Pattern: Prototype (Creational)
# Definition: The Prototype pattern is a creational pattern that creates new
#             objects by cloning an existing object rather than building one
#             from scratch. It is useful when object creation is expensive or
#             complex, and you need many similar objects quickly — for example,
#             cloning a document template and filling in different details.
# Scenario: A school has a standard report card template.
# Instead of creating a brand new one for each student from scratch,
# they COPY (clone) the template and fill in the student's specific details.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Game level design — clone a base level map and tweak it to create variations.
# 2. Document templates — copy a contract template and fill in client-specific data.
# 3. GUI components — clone a styled button and customize its label and color.
# 4. Configuration objects — clone a default config and override specific settings per environment.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Imagine a school that uses a standard report card template. Instead
#  of building a fresh one from scratch for every student, they clone
#  the template and fill in the specific details. That's Prototype
#  — creating new objects by copying an existing one rather than
#  constructing from zero. It's useful when object creation is
#  expensive or complex and you just need slight variations. I'd
#  use it for game level design or document template systems."
# ==============================================================

import copy


class ReportCard:
    def __init__(self, school_name, academic_year):
        self.school_name = school_name
        self.academic_year = academic_year
        self.student_name = "[ Not Filled ]"
        self.grades = {}

    def clone(self):
        # deepcopy ensures nested objects (like the grades dict) are also copied
        return copy.deepcopy(self)

    def set_student(self, name):
        self.student_name = name

    def add_grade(self, subject, grade):
        self.grades[subject] = grade

    def display(self):
        print(f"  School: {self.school_name}  |  Year: {self.academic_year}")
        print(f"  Student: {self.student_name}")
        if self.grades:
            for subject, grade in self.grades.items():
                print(f"    {subject}: {grade}")
        else:
            print("    Grades: (empty)")


if __name__ == "__main__":
    print("=== Prototype Pattern: School Report Card ===\n")

    # Create the master blank template
    template = ReportCard("Sunshine Elementary School", "2024-2025")
    print("Original blank template:")
    template.display()

    # Clone and fill in for Alice
    alice_card = template.clone()
    alice_card.set_student("Alice Johnson")
    alice_card.add_grade("Mathematics", "A")
    alice_card.add_grade("Science", "B+")
    alice_card.add_grade("English", "A-")

    # Clone and fill in for Bob
    bob_card = template.clone()
    bob_card.set_student("Bob Smith")
    bob_card.add_grade("Mathematics", "B")
    bob_card.add_grade("Science", "A")
    bob_card.add_grade("English", "B+")

    print("\nAlice's Report Card:")
    alice_card.display()

    print("\nBob's Report Card:")
    bob_card.display()

    print("\nOriginal template is still blank (cloning doesn't affect it):")
    template.display()

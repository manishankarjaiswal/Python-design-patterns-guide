# chain_of_responsibility.py
# Pattern: Chain of Responsibility (Behavioral)
# Definition: The Chain of Responsibility pattern is a behavioral pattern
#             that passes a request along a chain of handlers. Each handler
#             decides either to process the request or to pass it to the next
#             handler in the chain. It is useful when more than one object may
#             handle a request and the handler is not known in advance, such as
#             customer support tiers or permission escalation workflows.
# Scenario: A student submits a complaint. It first goes to the class Teacher.
# If the teacher can't handle it, it's escalated to the Principal.
# If the principal can't handle it, it goes to the School Board.
# Each handler only deals with complaints within their authority level.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Customer support tiers — Level 1 agent → Level 2 specialist → Manager escalation.
# 2. Web request middleware — authentication check → rate limiter → business logic handler.
# 3. Logging levels — DEBUG messages handled differently from WARNING or ERROR messages.
# 4. ATM cash dispenser — tries $100 bills first, then $50, then $20 until amount is met.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Imagine a school complaint system. A student first takes their
#  complaint to the class teacher. If it's too serious for the
#  teacher, it gets escalated to the principal. If even the
#  principal can't handle it, it goes to the school board. Each
#  handler only deals with what falls within their authority level
#  — otherwise they just pass it up the chain. That's Chain of
#  Responsibility. I'd use it for customer support tiers, where
#  a Level 1 agent handles easy issues and escalates the hard
#  ones to specialists, without the customer needing to know
#  who's actually going to resolve it."
# ==============================================================


class SchoolHandler:
    def __init__(self, name, authority_level):
        self.name = name
        self.authority_level = authority_level
        self.next_handler = None

    def set_next(self, handler):
        self.next_handler = handler
        return handler  # allows chaining: teacher.set_next(principal).set_next(board)

    def handle(self, severity, complaint_text):
        if severity <= self.authority_level:
            print(f"  ✅ [{self.name}] Resolved: \"{complaint_text}\"")
        elif self.next_handler:
            print(f"  ⬆️  [{self.name}] Beyond my authority. Escalating...")
            self.next_handler.handle(severity, complaint_text)
        else:
            print(f"  ❌ Complaint could not be resolved: \"{complaint_text}\"")


if __name__ == "__main__":
    print("=== Chain of Responsibility Pattern: School Complaints ===\n")

    # Build the chain
    teacher = SchoolHandler("Class Teacher", authority_level=2)
    principal = SchoolHandler("Principal", authority_level=4)
    school_board = SchoolHandler("School Board", authority_level=6)

    teacher.set_next(principal).set_next(school_board)

    complaints = [
        (1, "I lost my pencil case"),
        (2, "The classroom is too noisy"),
        (3, "A student is being bullied on the playground"),
        (5, "A teacher acted unfairly and failed the whole class"),
        (6, "There is a structural safety issue in the gym"),
        (7, "Systemic curriculum fraud at district level"),  # Beyond everyone's level
    ]

    for severity, text in complaints:
        print(f"Complaint (Severity {severity}): \"{text}\"")
        teacher.handle(severity, text)
        print()

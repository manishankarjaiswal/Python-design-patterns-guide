# interpreter.py
# Pattern: Interpreter (Behavioral)
# Definition: The Interpreter pattern is a behavioral pattern that defines a
#             grammar for a language and provides an interpreter to evaluate
#             sentences written in that grammar. Each rule or symbol in the
#             grammar is represented as a class, and complex expressions are
#             built by composing them into a tree that is then evaluated
#             recursively — used in parsers, calculators, and rule engines.
# Scenario: A simple pocket calculator that can interpret and evaluate math expressions
# like "5 + 3", "10 - 4", or "6 * 7". Each part of the expression is represented as
# its own object, and they all know how to "interpret" (evaluate) themselves.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. SQL parsers — SELECT, WHERE, and JOIN are interpreted as expression tree nodes.
# 2. Regular expressions — patterns like "\d+" are parsed into an interpreter tree.
# 3. HTML/template engines — tags like {{name}} are interpreted and substituted.
# 4. Game scripting — simple event scripts like "if health < 10 then flee" are interpreted.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a pocket calculator. When you type '5 + 3', the app
#  doesn't treat that as raw text — it parses it into a tree of
#  objects: a NumberExpression for 5, a NumberExpression for 3,
#  and an AddExpression that wraps both. Each object knows how to
#  interpret itself, so calling interpret() on the root gives you
#  the answer. That's Interpreter — you define a small grammar
#  and represent each rule as a class. I'd use it for a rule
#  engine or a template system where users write simple expressions
#  like 'if stock < 10 then reorder', and the app evaluates those
#  rules at runtime without hardcoding every possible condition."
# ==============================================================


class NumberExpression:
    """A terminal expression — represents a single number. Has no sub-expressions."""
    def __init__(self, value):
        self.value = value

    def interpret(self):
        return self.value


class AddExpression:
    """Non-terminal: computes left + right."""
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def interpret(self):
        return self.left.interpret() + self.right.interpret()


class SubtractExpression:
    """Non-terminal: computes left - right."""
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def interpret(self):
        return self.left.interpret() - self.right.interpret()


class MultiplyExpression:
    """Non-terminal: computes left * right."""
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def interpret(self):
        return self.left.interpret() * self.right.interpret()


def evaluate(expression_str):
    """Parse a simple 'number op number' string and evaluate it."""
    parts = expression_str.strip().split()
    left = NumberExpression(int(parts[0]))
    operator = parts[1]
    right = NumberExpression(int(parts[2]))

    if operator == "+":
        return AddExpression(left, right).interpret()
    elif operator == "-":
        return SubtractExpression(left, right).interpret()
    elif operator == "*":
        return MultiplyExpression(left, right).interpret()
    else:
        raise ValueError(f"Unknown operator: '{operator}'")


if __name__ == "__main__":
    print("=== Interpreter Pattern: Pocket Calculator ===\n")

    expressions = [
        "5 + 3",
        "10 - 4",
        "6 * 7",
        "100 - 37",
        "8 + 15",
        "12 * 12",
    ]

    print("Simple expressions:")
    for expr in expressions:
        print(f"  {expr} = {evaluate(expr)}")

    print("\nBuilding a complex expression manually: (5 + 3) * 2")
    five = NumberExpression(5)
    three = NumberExpression(3)
    two = NumberExpression(2)
    sum_expr = AddExpression(five, three)       # 5 + 3
    final = MultiplyExpression(sum_expr, two)   # (5 + 3) * 2
    print(f"  (5 + 3) * 2 = {final.interpret()}")

    print("\nAnother one: (20 - 8) + (3 * 4)")
    diff = SubtractExpression(NumberExpression(20), NumberExpression(8))  # 20 - 8 = 12
    prod = MultiplyExpression(NumberExpression(3), NumberExpression(4))   # 3 * 4 = 12
    combined = AddExpression(diff, prod)                                   # 12 + 12
    print(f"  (20 - 8) + (3 * 4) = {combined.interpret()}")

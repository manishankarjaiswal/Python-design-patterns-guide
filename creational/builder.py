# builder.py
# Pattern: Builder (Creational)
# Definition: The Builder pattern is a creational pattern that separates the
#             construction of a complex object from its final representation.
#             It lets you build an object step by step, choosing only the parts
#             you need. This is useful when an object has many optional fields
#             and you want to avoid a constructor with dozens of parameters.
# Scenario: A burger restaurant lets you build your own custom burger step by step.
# You choose the bun, patty, and any toppings. The builder assembles it for you.
# Each method returns 'self' so you can chain calls together neatly.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. SQL query builder — build SELECT, WHERE, ORDER BY, LIMIT step by step.
# 2. HTML email builder — compose header, body, image, and footer blocks.
# 3. HTTP request builder — set URL, headers, auth, and body before sending.
# 4. Report generator — choose title, date range, charts, and tables before exporting.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of building a custom burger — you pick the bun, then the
#  patty, then the toppings, one step at a time. The Builder pattern
#  works the same way. Instead of a constructor with ten optional
#  parameters, you chain method calls to set only what you need.
#  It keeps object creation readable and flexible. I'd use it for
#  a SQL query builder or an HTTP request builder where some fields
#  are required and many others are optional."
# ==============================================================


class Burger:
    def __init__(self):
        self.bun = None
        self.patty = None
        self.cheese = False
        self.lettuce = False
        self.tomato = False
        self.sauce = None

    def describe(self):
        parts = [self.bun, self.patty]
        if self.cheese:
            parts.append("cheese")
        if self.lettuce:
            parts.append("lettuce")
        if self.tomato:
            parts.append("tomato")
        if self.sauce:
            parts.append(f"{self.sauce} sauce")
        print("  Your Burger: " + " + ".join(parts))


class BurgerBuilder:
    def __init__(self):
        self.burger = Burger()

    def set_bun(self, bun_type):
        self.burger.bun = bun_type
        return self  # Returning self allows method chaining

    def set_patty(self, patty_type):
        self.burger.patty = patty_type
        return self

    def add_cheese(self):
        self.burger.cheese = True
        return self

    def add_lettuce(self):
        self.burger.lettuce = True
        return self

    def add_tomato(self):
        self.burger.tomato = True
        return self

    def set_sauce(self, sauce):
        self.burger.sauce = sauce
        return self

    def build(self):
        return self.burger


if __name__ == "__main__":
    print("=== Builder Pattern: Custom Burger Restaurant ===\n")

    print("Customer 1 (Classic Cheeseburger):")
    classic = (BurgerBuilder()
               .set_bun("sesame seed bun")
               .set_patty("beef patty")
               .add_cheese()
               .add_lettuce()
               .add_tomato()
               .set_sauce("ketchup")
               .build())
    classic.describe()

    print("\nCustomer 2 (Vegan Burger):")
    vegan = (BurgerBuilder()
             .set_bun("whole wheat bun")
             .set_patty("veggie patty")
             .add_lettuce()
             .add_tomato()
             .set_sauce("mustard")
             .build())
    vegan.describe()

    print("\nCustomer 3 (Plain & Simple):")
    simple = (BurgerBuilder()
              .set_bun("plain bun")
              .set_patty("chicken patty")
              .build())
    simple.describe()

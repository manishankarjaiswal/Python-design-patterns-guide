# abstract_factory.py
# Pattern: Abstract Factory (Creational)
# Definition: The Abstract Factory pattern is a creational pattern that
#             provides an interface for creating families of related objects
#             without specifying their concrete classes. It guarantees that
#             the objects produced by one factory are compatible with each
#             other, such as a UI theme kit that produces matching buttons,
#             inputs, and modals all in the same style.
# Scenario: A furniture store sells two styles of furniture — Modern and Vintage.
# Each style has its own matching chair and table.
# The factory ensures all pieces you get belong to the same style.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. UI theme kits — dark/light theme factory creates matching buttons, inputs, and modals.
# 2. Cross-platform apps — Windows/Mac factory creates platform-matching dialogs and menus.
# 3. Game environments — Desert/Forest factory creates matching enemies, terrain, and weather.
# 4. Car manufacturing — Sedan/SUV factory creates matching engine, chassis, and suspension.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Imagine a furniture store that sells two styles — Modern and Vintage.
#  When you pick a style, the factory gives you a matching chair AND
#  table that are guaranteed to go together. That's Abstract Factory
#  — it creates entire families of related objects. The key point is
#  compatibility: everything produced by the same factory works
#  together. I'd use it for a UI theme system where you need all
#  your buttons, inputs, and modals to always match the chosen theme."
# ==============================================================


# --- Products ---

class ModernChair:
    def describe(self):
        return "A sleek modern chair with polished metal legs and minimal cushioning."


class VintageChair:
    def describe(self):
        return "A cozy vintage armchair with hand-carved wooden frame and velvet upholstery."


class ModernTable:
    def describe(self):
        return "A minimalist modern dining table with a tempered glass top."


class VintageTable:
    def describe(self):
        return "A rustic vintage dining table crafted from solid reclaimed oak."


# --- Factories ---

class ModernFurnitureFactory:
    def create_chair(self):
        return ModernChair()

    def create_table(self):
        return ModernTable()


class VintageFurnitureFactory:
    def create_chair(self):
        return VintageChair()

    def create_table(self):
        return VintageTable()


def furnish_room(factory, style_name):
    print(f"--- {style_name} Style Room ---")
    chair = factory.create_chair()
    table = factory.create_table()
    print(f"  Chair: {chair.describe()}")
    print(f"  Table: {table.describe()}")


if __name__ == "__main__":
    print("=== Abstract Factory Pattern: Furniture Store ===\n")

    furnish_room(ModernFurnitureFactory(), "Modern")
    print()
    furnish_room(VintageFurnitureFactory(), "Vintage")

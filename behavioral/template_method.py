# template_method.py
# Pattern: Template Method (Behavioral)
# Definition: The Template Method pattern is a behavioral pattern that defines
#             the skeleton of an algorithm in a base class, while deferring
#             some steps to subclasses. Subclasses can override specific steps
#             without changing the overall structure or order of the algorithm.
#             It is useful when multiple classes share the same process but
#             differ in the details of certain steps, such as data pipelines,
#             report generators, or game AI routines.
# Scenario: Making a hot drink (tea, coffee, or hot chocolate) follows the same
# overall recipe: boil water → add main ingredient → pour into cup → add extras.
# The TEMPLATE defines this fixed order. Subclasses fill in the specific steps.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Data processing pipeline — read → validate → transform → save (steps vary by data type).
# 2. Game AI turn structure — each unit type follows same turn flow but different logic.
# 3. Report generator — gather data → format → export (format/export varies: PDF, CSV, Excel).
# 4. Web scraper — connect → download → parse → store (parse step varies per website).
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of making a hot drink. Whether you're making tea, coffee,
#  or hot chocolate, the steps are always the same: boil water,
#  add the main ingredient, pour into a cup, add extras. The base
#  class defines that fixed order — that's the template. Each
#  subclass only fills in the steps that are unique to it, like
#  steeping a tea bag or filtering ground coffee. The overall
#  algorithm never changes. That's Template Method — it locks in
#  the structure and lets subclasses customise specific steps.
#  I'd use it for a data pipeline where every source goes through
#  the same read → validate → transform → save flow, but the
#  validate and transform steps differ depending on whether the
#  data is CSV, JSON, or XML."
# ==============================================================


class HotDrinkRecipe:
    """Template — defines the fixed steps. Subclasses override the variable ones."""

    def make_drink(self):
        self._boil_water()
        self._add_main_ingredient()
        self._pour_into_cup()
        self._add_extras()
        print("  ✅ Your drink is ready!\n")

    def _boil_water(self):
        print("  Step 1: Boiling water...")

    def _pour_into_cup(self):
        print("  Step 3: Pouring into a warm cup...")

    def _add_main_ingredient(self):
        raise NotImplementedError("Subclasses must define this step.")

    def _add_extras(self):
        pass  # Optional — subclasses can override this


class TeaRecipe(HotDrinkRecipe):
    def _add_main_ingredient(self):
        print("  Step 2: Steeping a tea bag for 3 minutes.")

    def _add_extras(self):
        print("  Step 4: Squeezing in a slice of lemon.")


class CoffeeRecipe(HotDrinkRecipe):
    def _add_main_ingredient(self):
        print("  Step 2: Adding 2 scoops of ground coffee and filtering.")

    def _add_extras(self):
        print("  Step 4: Adding a splash of milk and half a spoon of sugar.")


class HotChocolateRecipe(HotDrinkRecipe):
    def _add_main_ingredient(self):
        print("  Step 2: Stirring in 3 heaped spoons of cocoa powder.")

    def _add_extras(self):
        print("  Step 4: Topping with a handful of mini marshmallows.")


class PlainHotWaterRecipe(HotDrinkRecipe):
    """Skips ingredient and extras — plain hot water for someone with a sore throat."""
    def _add_main_ingredient(self):
        print("  Step 2: (No ingredient added — just pure water.)")


if __name__ == "__main__":
    print("=== Template Method Pattern: Hot Drink Recipes ===\n")

    print("--- Making TEA ---")
    TeaRecipe().make_drink()

    print("--- Making COFFEE ---")
    CoffeeRecipe().make_drink()

    print("--- Making HOT CHOCOLATE ---")
    HotChocolateRecipe().make_drink()

    print("--- Making PLAIN HOT WATER ---")
    PlainHotWaterRecipe().make_drink()

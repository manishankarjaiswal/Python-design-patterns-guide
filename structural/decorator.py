# decorator.py
# Pattern: Decorator (Structural)
# Definition: The Decorator pattern is a structural pattern that attaches
#             additional responsibilities to an object dynamically by wrapping
#             it in decorator objects. It provides a flexible alternative to
#             subclassing for extending functionality, because you can stack
#             multiple decorators in any combination at runtime without
#             changing the original class.
# Scenario: You start with a plain vanilla ice cream.
# You can add toppings one at a time — each topping WRAPS the previous scoop
# and adds its own description and cost, without changing the original ice cream class.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Web middleware — logging, authentication, and caching each wrap the core request handler.
# 2. Java I/O Streams — BufferedReader wraps InputStreamReader for efficient file reading.
# 3. Coffee shop app — add milk, sugar, caramel syrup to a base espresso drink.
# 4. Text formatting — apply Bold, Italic, Underline wrappers around a base Text object.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Start with a plain vanilla ice cream. Add chocolate syrup — it
#  wraps the ice cream and adds to the description and price. Add
#  sprinkles on top — that wraps the chocolate layer and adds more.
#  You can stack as many toppings as you want in any order, and
#  each one adds its own behaviour without changing the original
#  class. That's Decorator. I'd use it for web middleware — logging,
#  authentication, and caching each wrapping the core request
#  handler independently."
# ==============================================================


class VanillaIceCream:
    """The base item — plain and simple."""
    def get_description(self):
        return "Vanilla Ice Cream"

    def get_cost(self):
        return 2.00


class ToppingDecorator:
    """Base decorator — wraps any ice cream (or another topping)."""
    def __init__(self, ice_cream):
        self.ice_cream = ice_cream

    def get_description(self):
        return self.ice_cream.get_description()

    def get_cost(self):
        return self.ice_cream.get_cost()


class ChocolateSyrup(ToppingDecorator):
    def get_description(self):
        return self.ice_cream.get_description() + ", Chocolate Syrup"

    def get_cost(self):
        return self.ice_cream.get_cost() + 0.50


class Sprinkles(ToppingDecorator):
    def get_description(self):
        return self.ice_cream.get_description() + ", Sprinkles"

    def get_cost(self):
        return self.ice_cream.get_cost() + 0.25


class WhippedCream(ToppingDecorator):
    def get_description(self):
        return self.ice_cream.get_description() + ", Whipped Cream"

    def get_cost(self):
        return self.ice_cream.get_cost() + 0.75


class CherryOnTop(ToppingDecorator):
    def get_description(self):
        return self.ice_cream.get_description() + ", Cherry on Top"

    def get_cost(self):
        return self.ice_cream.get_cost() + 0.30


if __name__ == "__main__":
    print("=== Decorator Pattern: Ice Cream Shop ===\n")

    print("Step 1 — Plain scoop:")
    order = VanillaIceCream()
    print(f"  {order.get_description()} → ${order.get_cost():.2f}")

    print("\nStep 2 — Add Chocolate Syrup:")
    order = ChocolateSyrup(order)
    print(f"  {order.get_description()} → ${order.get_cost():.2f}")

    print("\nStep 3 — Add Sprinkles:")
    order = Sprinkles(order)
    print(f"  {order.get_description()} → ${order.get_cost():.2f}")

    print("\nStep 4 — Add Whipped Cream:")
    order = WhippedCream(order)
    print(f"  {order.get_description()} → ${order.get_cost():.2f}")

    print("\nStep 5 — Add Cherry on Top:")
    order = CherryOnTop(order)
    print(f"  {order.get_description()} → ${order.get_cost():.2f}")

    print("\n--- Final Order ---")
    print(f"  Description: {order.get_description()}")
    print(f"  Total Cost:  ${order.get_cost():.2f}")

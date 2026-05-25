# factory_method.py
# Pattern: Factory Method (Creational)
# Definition: The Factory Method pattern is a creational pattern that provides
#             an interface for creating objects without specifying their exact
#             class. Instead of calling a constructor directly, the caller asks
#             a factory to produce the right object based on the input. This
#             makes it easy to add new types without changing existing code.
# Scenario: A pizza restaurant can make different types of pizza.
# You just say what type you want, and the factory creates the right one for you.
# The factory hides the messy creation details.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Payment processing — factory creates the right processor: PayPal, Stripe, or Card.
# 2. Notification service — factory creates Email, SMS, or Push notification sender.
# 3. Document export — factory creates PDF, Word, or CSV exporter based on user choice.
# 4. Game characters — factory creates Warrior, Mage, or Archer based on player choice.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Imagine a pizza restaurant where you just say 'give me a Margherita'
#  — you don't care how it's made, you just get the right pizza back.
#  That's Factory Method. Instead of calling a constructor directly,
#  the caller asks a factory function to produce the right object
#  based on the input. The big benefit is that you can add new types
#  later — like a new pizza or a new payment processor — without
#  changing the code that asks for them."
# ==============================================================


class Pizza:
    def __init__(self, name, ingredients):
        self.name = name
        self.ingredients = ingredients

    def describe(self):
        print(f"  Pizza: {self.name}")
        print(f"  Ingredients: {', '.join(self.ingredients)}")


class PizzaFactory:
    @staticmethod
    def create_pizza(pizza_type):
        if pizza_type == "margherita":
            return Pizza("Margherita", ["tomato sauce", "mozzarella", "fresh basil"])
        elif pizza_type == "pepperoni":
            return Pizza("Pepperoni", ["tomato sauce", "mozzarella", "pepperoni"])
        elif pizza_type == "veggie":
            return Pizza("Veggie Supreme", ["tomato sauce", "mozzarella", "bell peppers", "mushrooms", "olives"])
        elif pizza_type == "bbq_chicken":
            return Pizza("BBQ Chicken", ["BBQ sauce", "mozzarella", "grilled chicken", "red onion"])
        else:
            raise ValueError(f"Unknown pizza type: '{pizza_type}'")


if __name__ == "__main__":
    print("=== Factory Method Pattern: Pizza Restaurant ===\n")

    factory = PizzaFactory()
    orders = ["margherita", "pepperoni", "veggie", "bbq_chicken"]

    for order in orders:
        print(f"--- Order: {order.upper()} ---")
        pizza = factory.create_pizza(order)
        pizza.describe()
        print()

# strategy.py
# Pattern: Strategy (Behavioral)
# Definition: The Strategy pattern is a behavioral pattern that defines a
#             family of algorithms, encapsulates each one as a separate object,
#             and makes them interchangeable at runtime. The context object
#             holds a reference to the active strategy and delegates work to
#             it. This allows the algorithm to vary independently from the
#             clients that use it — used in sorting, payment processing,
#             navigation, and compression systems.
# Scenario: A student can travel to school in different ways — by bike, by bus, or walking.
# The travel strategy can be swapped at any time (e.g., it's raining, so take the bus today).
# The student object doesn't change — only the strategy it uses does.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Sorting algorithms — swap between QuickSort, MergeSort, or BubbleSort at runtime.
# 2. Payment methods — swap between Credit Card, PayPal, or Crypto payment strategy.
# 3. File compression — swap between ZIP, GZIP, or BZIP2 strategy based on file type.
# 4. Navigation apps — swap between "fastest route", "shortest route", or "avoid tolls".
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a student who can travel to school by bike, by bus,
#  or on foot. Each option is a separate strategy object. On a
#  sunny day they use the bike strategy; on a rainy day they swap
#  to the bus strategy — the student object itself never changes,
#  only the strategy it holds does. That's Strategy — you
#  encapsulate each algorithm as its own object and swap them at
#  runtime without touching the context. I'd use it for a payment
#  system where you can plug in a CreditCardStrategy, a
#  PayPalStrategy, or a CryptoStrategy, and the checkout flow
#  works exactly the same regardless of which one is active."
# ==============================================================


class BikeStrategy:
    def travel(self, destination):
        print(f"  🚲 Riding bike to {destination}. Fun and fast! (~10 min)")


class BusStrategy:
    def travel(self, destination):
        print(f"  🚌 Taking the bus to {destination}. Comfortable but slow. (~25 min)")


class WalkingStrategy:
    def travel(self, destination):
        print(f"  🚶 Walking to {destination}. Great for a clear day! (~40 min)")


class CarPoolStrategy:
    def travel(self, destination):
        print(f"  🚗 Carpooling to {destination}. Quick and cheap with friends! (~15 min)")


class Student:
    def __init__(self, name, travel_strategy):
        self.name = name
        self.travel_strategy = travel_strategy

    def set_strategy(self, strategy):
        self.travel_strategy = strategy

    def go_to_school(self):
        print(f"{self.name} is heading to school:")
        self.travel_strategy.travel("Springfield Elementary")


if __name__ == "__main__":
    print("=== Strategy Pattern: Traveling to School ===\n")

    alice = Student("Alice", BikeStrategy())

    print("Monday (Sunny day):")
    alice.go_to_school()

    print("\nTuesday (Rainy day — switching to bus):")
    alice.set_strategy(BusStrategy())
    alice.go_to_school()

    print("\nWednesday (Bike is broken — walking):")
    alice.set_strategy(WalkingStrategy())
    alice.go_to_school()

    print("\nThursday (Friend offers a ride):")
    alice.set_strategy(CarPoolStrategy())
    alice.go_to_school()

    print("\nBob always walks:")
    bob = Student("Bob", WalkingStrategy())
    bob.go_to_school()

# state.py
# Pattern: State (Behavioral)
# Definition: The State pattern is a behavioral pattern that allows an object
#             to alter its behavior when its internal state changes, making it
#             appear as though the object has changed its class. Each state is
#             encapsulated in its own class with its own logic. It is useful
#             for objects that must behave differently depending on their
#             current state, such as vending machines, media players, or
#             order management systems.
# Scenario: A traffic light cycles through Red, Green, and Yellow states.
# Each state knows its own behavior (what to display) and what the NEXT state is.
# The traffic light object itself doesn't change — its internal STATE object does.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Vending machine — states: idle, item selected, payment received, dispensing item.
# 2. Online order — states: pending, confirmed, shipped, delivered, cancelled.
# 3. Media player — states: stopped, playing, paused, loading/buffering.
# 4. ATM machine — states: waiting for card, card inserted, PIN entered, dispensing cash.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a traffic light. It behaves completely differently
#  depending on whether it's red, green, or yellow — and it knows
#  which state comes next. Instead of writing one big class with
#  lots of if-statements checking the current colour, you give each
#  state its own class with its own behaviour and transition logic.
#  The traffic light object just calls methods on whichever state
#  it's currently in. That's State — the object's behaviour changes
#  because its internal state object changes. I'd use it for an
#  online order system where the order behaves differently when
#  it's pending, confirmed, shipped, or delivered, and each state
#  controls which transitions are allowed."
# ==============================================================


class RedLightState:
    def display(self):
        print("  🔴 RED   — STOP! Cars must wait. Pedestrians may cross.")

    def next_state(self, traffic_light):
        traffic_light.state = GreenLightState()


class GreenLightState:
    def display(self):
        print("  🟢 GREEN — GO! Cars may proceed. Pedestrians wait.")

    def next_state(self, traffic_light):
        traffic_light.state = YellowLightState()


class YellowLightState:
    def display(self):
        print("  🟡 YELLOW — CAUTION! Prepare to stop. Almost changing.")

    def next_state(self, traffic_light):
        traffic_light.state = RedLightState()


class TrafficLight:
    def __init__(self):
        self.state = RedLightState()  # Always starts on RED

    def show(self):
        self.state.display()

    def change(self):
        self.state.next_state(self)


if __name__ == "__main__":
    print("=== State Pattern: Traffic Light System ===\n")

    light = TrafficLight()

    print("Running through 2 full cycles:\n")
    for cycle in range(1, 3):
        print(f"  --- Cycle {cycle} ---")
        light.show()
        light.change()
        light.show()
        light.change()
        light.show()
        light.change()
        print()

    print("Final state after 2 full cycles (back to RED):")
    light.show()

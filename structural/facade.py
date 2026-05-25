# facade.py
# Pattern: Facade (Structural)
# Definition: The Facade pattern is a structural pattern that provides a
#             simplified, unified interface to a complex subsystem. It hides
#             the complexity of multiple interacting classes behind a single
#             easy-to-use entry point, making the system easier to use without
#             removing access to the underlying details when needed.
# Scenario: A smart home has many separate systems: lights, AC, TV, and a security alarm.
# Instead of operating each one individually, you press a single button like "Movie Night"
# and the smart home app (Facade) handles all the complexity behind the scenes.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. E-commerce checkout — one "Place Order" button hides inventory, payment, email & shipping.
# 2. Computer startup — pressing the power button hides BIOS, bootloader, OS, and drivers.
# 3. Compiler — running "compile" hides lexing, parsing, optimization, and code generation.
# 4. Travel booking — "Book Trip" hides separate calls to flights API, hotels API, and payment.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of pressing 'Movie Night' on a smart home app. Behind that
#  one button, the lights dim, the TV turns on, the AC adjusts, and
#  the alarm sets. You don't touch any individual system — the app's
#  Facade handles all of it. That's Facade: a simple, unified entry
#  point that hides the complexity of many interacting subsystems.
#  I'd use it for an e-commerce checkout that coordinates inventory,
#  payment, email, and shipping behind a single 'Place Order' call."
# ==============================================================


# --- Complex subsystems (each has its own details) ---

class SmartLights:
    def turn_off(self):
        print("  Lights: Turned OFF.")

    def set_dim(self, level):
        print(f"  Lights: Dimmed to {level}%.")

    def turn_on_full(self):
        print("  Lights: Set to full brightness.")


class AirConditioner:
    def set_temperature(self, temp):
        print(f"  AC: Temperature set to {temp}°C.")

    def turn_off(self):
        print("  AC: Turned OFF.")


class Television:
    def turn_on(self):
        print("  TV: Powered ON.")

    def set_input(self, source):
        print(f"  TV: Input set to {source}.")

    def turn_off(self):
        print("  TV: Powered OFF.")


class SecurityAlarm:
    def arm(self):
        print("  Security Alarm: Armed — monitoring all doors and windows.")

    def disarm(self):
        print("  Security Alarm: Disarmed.")


# --- The Facade — one simple interface for all the complexity ---

class SmartHomeFacade:
    def __init__(self):
        self.lights = SmartLights()
        self.ac = AirConditioner()
        self.tv = Television()
        self.alarm = SecurityAlarm()

    def movie_night(self):
        print("[ Movie Night mode activated ]")
        self.lights.set_dim(20)
        self.ac.set_temperature(22)
        self.tv.turn_on()
        self.tv.set_input("HDMI 1")
        self.alarm.disarm()

    def good_night(self):
        print("[ Good Night mode activated ]")
        self.lights.turn_off()
        self.ac.set_temperature(18)
        self.tv.turn_off()
        self.alarm.arm()

    def good_morning(self):
        print("[ Good Morning mode activated ]")
        self.lights.turn_on_full()
        self.ac.set_temperature(24)
        self.alarm.disarm()


if __name__ == "__main__":
    print("=== Facade Pattern: Smart Home System ===\n")

    home = SmartHomeFacade()

    print("--- Pressing 'Movie Night' button ---")
    home.movie_night()

    print("\n--- Pressing 'Good Night' button ---")
    home.good_night()

    print("\n--- Pressing 'Good Morning' button ---")
    home.good_morning()

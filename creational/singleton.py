# singleton.py
# Pattern: Singleton (Creational)
# Definition: The Singleton pattern is a creational pattern that restricts
#             the instantiation of a class to a single object. It is useful
#             when exactly one instance is needed to coordinate actions across
#             a system, such as managing a database connection, a logging
#             service, or application-wide configuration settings.
# Scenario: A school has only ONE bell system that controls all the bells.
# No matter how many times you ask for the bell controller, you always get the same one.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Database connection pool — one shared connection manager for the whole app.
# 2. Logging service — one logger that writes to a single log file.
# 3. App configuration — one object holding all settings (theme, language, etc.).
# 4. Print spooler — one print queue managing all documents in an office.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a school that has one bell system. No matter how many
#  times someone tries to create a new bell controller, they always
#  get the same one back. That's the Singleton — the first time you
#  ask for it, the instance gets created; every time after that, you
#  get the exact same object. I would use this for things like a
#  database connection pool or a logging service, where having two
#  separate instances would cause conflicts or waste resources."
# ==============================================================

import copy
import pickle
import multiprocessing

class SchoolBellSystem:
    _instance = None  # Holds the one and only instance

    # __new__ is the constructor method responsible for creating and
    #  returning a new instance of a class
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.volume = 100
            cls._instance.schedule = []
        return cls._instance

    def set_volume(self, volume):
        self.volume = volume

    def add_bell_time(self, time_str):
        self.schedule.append(time_str)

    def show_schedule(self):
        print(f"Bell Schedule (Volume: {self.volume}%): {self.schedule}")

def create_singleton():
    singleton = SchoolBellSystem()
    print(f"Instance in process: {singleton}")

if __name__ == "__main__":
    print("=== Singleton Pattern: School Bell System ===\n")

    # Teacher 1 gets the bell controller
    bell1 = SchoolBellSystem()
    bell1.set_volume(80)
    bell1.add_bell_time("8:00 AM")
    bell1.add_bell_time("12:00 PM")

    # Teacher 2 also gets the bell controller — it's the SAME one!
    bell2 = SchoolBellSystem()
    bell2.add_bell_time("3:30 PM")

    # Attempt to copy the singleton (should still be the same instance)
    bell2_copy = copy.copy(bell2)

    # Attempt to deepcopy the singleton (should still be the same instance)
    bell2_deepcopy = copy.deepcopy(bell2)

    # Attempt to create a new instance using __new__ directly (should still be the same instance)
    bell2_new = SchoolBellSystem.__new__(SchoolBellSystem)

    singleton_pickled = pickle.loads(pickle.dumps(bell2))

    print(f"Are bell1 and bell2 the same object? {bell1 is bell2}")
    print(f"Are bell2 and bell2_copy the same object? {bell2 is bell2_copy}")
    print(f"Are bell2 and bell2_deepcopy the same object? {bell2 is bell2_deepcopy}")
    print(f"Are bell2 and bell2_new the same object? {bell2 is bell2_new}")
    print(f"Are bell2 and singleton_pickled the same object? {bell2 is singleton_pickled}")
    print("bell1's schedule:")
    bell1.show_schedule()
    print("bell2's schedule (identical — it's the same object!):")
    bell2.show_schedule()

    # Testing multiprocessing to see if we get the same instance across processes (we won't, because each process has its own memory space)
    process1 = multiprocessing.Process(target=create_singleton)
    process2 = multiprocessing.Process(target=create_singleton)
    process1.start()
    process2.start()
    process1.join()
    process2.join()

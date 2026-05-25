# mediator.py
# Pattern: Mediator (Behavioral)
# Definition: The Mediator pattern is a behavioral pattern that defines a
#             central object (the mediator) that encapsulates how a set of
#             objects interact. Instead of objects referring to each other
#             directly, they communicate only through the mediator. This
#             reduces dependencies between objects and makes the system easier
#             to maintain — used in chat systems, air traffic control, and
#             event buses.
# Scenario: In a classroom group chat, students don't message each other directly.
# All messages go through the ClassroomChat (the Mediator), which receives a message
# and forwards it to all other students. This keeps students decoupled from each other.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Air traffic control — aircraft don't talk to each other; the tower mediates all communication.
# 2. Chat server — users send messages to the server, which routes them to the right recipients.
# 3. UI event bus — components fire events to a central bus instead of calling each other directly.
# 4. Auction house — bidders don't deal with each other; the auctioneer coordinates all bids.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a classroom group chat. Students don't message each
#  other directly — they all send messages to the chat room, and
#  the chat room forwards the message to everyone else. No student
#  needs to know who the other students are or how many there are.
#  If a new student joins, the others don't have to update any
#  references. That's Mediator — a central object that controls
#  all communication so components stay completely decoupled from
#  each other. I'd use it in an air traffic control system where
#  every aircraft communicates through the control tower, not
#  directly with other aircraft — otherwise the system would
#  become unmanageably complex."
# ==============================================================


class ClassroomChat:
    """The Mediator — all messages pass through here."""
    def __init__(self, name):
        self.name = name
        self.members = []

    def join(self, student):
        self.members.append(student)
        student.classroom = self
        print(f"  [{self.name}] {student.name} joined the chat.")

    def broadcast(self, message, sender):
        print(f"\n  [{self.name}] {sender.name}: \"{message}\"")
        for member in self.members:
            if member != sender:
                member.receive(message, sender.name)


class Student:
    def __init__(self, name):
        self.name = name
        self.classroom = None

    def send(self, message):
        if self.classroom:
            self.classroom.broadcast(message, self)
        else:
            print(f"  {self.name}: Not in a chat room!")

    def receive(self, message, from_name):
        print(f"    → {self.name} received from {from_name}: \"{message}\"")


if __name__ == "__main__":
    print("=== Mediator Pattern: Classroom Group Chat ===\n")

    chat = ClassroomChat("Class 10B Chat")

    alice = Student("Alice")
    bob = Student("Bob")
    charlie = Student("Charlie")
    diana = Student("Diana")

    chat.join(alice)
    chat.join(bob)
    chat.join(charlie)
    chat.join(diana)

    print()
    alice.send("Hey everyone! Did anyone finish the homework?")
    bob.send("Yes! Question 5 was really tricky though.")
    charlie.send("I need help with question 3. Can anyone explain it?")

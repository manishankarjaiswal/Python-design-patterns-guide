# visitor.py
# Pattern: Visitor (Behavioral)
# Definition: The Visitor pattern is a behavioral pattern that lets you add
#             new operations to existing objects without modifying their classes.
#             A visitor object is passed to each element in a structure, and
#             each element "accepts" the visitor and calls the matching method
#             on it. It is useful when you need to perform many distinct
#             operations on a set of objects, such as a compiler traversing
#             an AST or a tax calculator processing different product types.
# Scenario: A zoo has different animals. A tour guide (visitor) visits each
# and gives a different educational talk for each animal. A vet (another visitor)
# also visits each animal but performs a health check instead.
# You can add new visitor types without changing any of the animal classes.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Compiler AST — a visitor traverses nodes (IfNode, LoopNode) for type-checking or code gen.
# 2. Tax calculator — a visitor processes different cart items (food, electronics, clothing).
# 3. Document exporter — a visitor converts the same document tree to HTML, PDF, or plain text.
# 4. Game balance analyzer — a visitor calculates stats for each unit type (warrior, mage, archer).
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Imagine a zoo with lions, penguins, and parrots. A tour guide
#  visits each animal and gives a talk specific to that species.
#  Then a vet visits the same animals and performs a health check.
#  Then a zookeeper visits and feeds them. Each visitor does
#  something completely different, but none of the animal classes
#  ever change — you just create a new visitor class and pass it
#  through. That's Visitor — you separate an operation from the
#  objects it operates on, so you can add new operations without
#  touching the original classes. I'd use it for a compiler that
#  needs to traverse the same AST for type-checking, code
#  generation, and optimisation — three visitors, zero changes
#  to the AST node classes."
# ==============================================================


# --- Animals (Elements) ---

class Lion:
    def get_name(self):
        return "Simba the Lion"

    def accept(self, visitor):
        visitor.visit_lion(self)


class Penguin:
    def get_name(self):
        return "Pete the Penguin"

    def accept(self, visitor):
        visitor.visit_penguin(self)


class Parrot:
    def get_name(self):
        return "Polly the Parrot"

    def accept(self, visitor):
        visitor.visit_parrot(self)


# --- Visitors ---

class TourGuideVisitor:
    def visit_lion(self, lion):
        print(f"  Tour Guide about {lion.get_name()}: "
              f"\"Lions are the apex predators of the African savanna!\"")

    def visit_penguin(self, penguin):
        print(f"  Tour Guide about {penguin.get_name()}: "
              f"\"Penguins can swim at speeds up to 25 mph underwater!\"")

    def visit_parrot(self, parrot):
        print(f"  Tour Guide about {parrot.get_name()}: "
              f"\"Parrots can learn over 100 words and mimic human speech!\"")


class VetVisitor:
    def visit_lion(self, lion):
        print(f"  Vet checking {lion.get_name()}: "
              f"Heart rate 60 bpm — normal. Coat shiny. Teeth in good condition.")

    def visit_penguin(self, penguin):
        print(f"  Vet checking {penguin.get_name()}: "
              f"Feathers healthy. Weight 4.2 kg — ideal. Flippers strong.")

    def visit_parrot(self, parrot):
        print(f"  Vet checking {parrot.get_name()}: "
              f"Beak trimmed. Eye clarity good. Vocalisation normal.")


class FeedingVisitor:
    def visit_lion(self, lion):
        print(f"  Feeding {lion.get_name()}: Serving 5 kg of raw meat.")

    def visit_penguin(self, penguin):
        print(f"  Feeding {penguin.get_name()}: Tossing 10 fresh herrings.")

    def visit_parrot(self, parrot):
        print(f"  Feeding {parrot.get_name()}: Offering sunflower seeds and mango slices.")


if __name__ == "__main__":
    print("=== Visitor Pattern: Zoo Tour ===\n")

    animals = [Lion(), Penguin(), Parrot()]

    print("--- Tour Guide is visiting the exhibits ---")
    guide = TourGuideVisitor()
    for animal in animals:
        animal.accept(guide)

    print("\n--- Vet is doing the weekly health checkups ---")
    vet = VetVisitor()
    for animal in animals:
        animal.accept(vet)

    print("\n--- Zookeeper is doing the afternoon feeding ---")
    feeder = FeedingVisitor()
    for animal in animals:
        animal.accept(feeder)

# memento.py
# Pattern: Memento (Behavioral)
# Definition: The Memento pattern is a behavioral pattern that captures and
#             stores an object's internal state at a specific point in time so
#             that it can be restored later. It does this without violating
#             encapsulation — the object does not expose its internals to the
#             outside world. It is commonly used to implement undo/redo
#             functionality, save states in games, and browser history.
# Scenario: A video game lets you save your progress to a slot and load it later.
# When you die or make a mistake, you can restore a previous saved state
# without knowing the internal details of how the game stores data.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Text editor undo — each edit state is saved as a memento you can step back through.
# 2. Browser back button — each page visit is a snapshot you can navigate back to.
# 3. Database transactions — save state before a risky operation; roll back on failure.
# 4. Form wizard — save each step's input so the user can go back and change previous answers.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a video game save system. While you're playing, you
#  can hit Save to capture your exact state — level, health,
#  score, and location — as a snapshot. If you die in the dungeon
#  five minutes later, you hit Load and you're back exactly where
#  you saved, without the game needing to expose any of its
#  internal data to do that. That's Memento — the object saves
#  its own state into a sealed snapshot, and a separate caretaker
#  just holds it. I'd use it for an undo stack in a text editor,
#  where every edit creates a memento so Ctrl+Z can restore the
#  document to any previous state."
# ==============================================================


class GameSave:
    """Memento — a read-only snapshot of the game state at a point in time."""
    def __init__(self, level, health, score, location):
        self._level = level
        self._health = health
        self._score = score
        self._location = location

    def get_state(self):
        return (self._level, self._health, self._score, self._location)


class VideoGame:
    """The game — creates and restores its own saves."""
    def __init__(self, title):
        self.title = title
        self.level = 1
        self.health = 100
        self.score = 0
        self.location = "Starting Village"

    def play(self, level, health, score, location):
        self.level = level
        self.health = health
        self.score = score
        self.location = location

    def save(self):
        print(f"  💾 Saving: Level {self.level} | HP {self.health} | "
              f"Score {self.score} | {self.location}")
        return GameSave(self.level, self.health, self.score, self.location)

    def load(self, save):
        self.level, self.health, self.score, self.location = save.get_state()
        print(f"  📂 Loaded: Level {self.level} | HP {self.health} | "
              f"Score {self.score} | {self.location}")

    def status(self):
        print(f"  Current: Level {self.level} | HP {self.health} | "
              f"Score {self.score} | {self.location}")


class SaveManager:
    """Caretaker — stores multiple save slots without knowing what's inside them."""
    def __init__(self):
        self._slots = {}

    def save_to_slot(self, slot_name, save):
        self._slots[slot_name] = save
        print(f"  (Stored in save slot '{slot_name}')")

    def load_from_slot(self, slot_name):
        if slot_name in self._slots:
            return self._slots[slot_name]
        print(f"  No save found in slot '{slot_name}'!")
        return None


if __name__ == "__main__":
    print("=== Memento Pattern: Video Game Save System ===\n")

    game = VideoGame("Dragon Quest")
    saves = SaveManager()

    print("Starting the game:")
    game.status()

    print("\nPlaying for a while...")
    game.play(level=3, health=85, score=1200, location="Enchanted Forest")
    game.status()

    print("\nSaving progress to Slot 1:")
    saves.save_to_slot("Slot 1", game.save())

    print("\nContinuing — entering the dangerous dungeon:")
    game.play(level=5, health=10, score=2800, location="Dragon's Dungeon")
    game.status()
    print("  ☠️  Warning: health is critically low!")

    print("\nLoading back to Slot 1:")
    game.load(saves.load_from_slot("Slot 1"))

    print("\nStatus after loading:")
    game.status()

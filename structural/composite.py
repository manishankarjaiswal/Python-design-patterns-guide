# composite.py
# Pattern: Composite (Structural)
# Definition: The Composite pattern is a structural pattern that composes
#             objects into tree structures to represent part-whole hierarchies.
#             It lets clients treat individual objects (leaves) and groups of
#             objects (composites) uniformly through the same interface — for
#             example, a file system where files and folders both support
#             the same operations like get_size() and show().
# Scenario: A student's school bag has folders and individual files.
# A folder can contain files AND other folders nested inside it.
# You can call show() and get_size() on BOTH files and folders the same way.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Operating system file system — folders hold files and other folders recursively.
# 2. Company org chart — a manager has employees who can also be managers with their own teams.
# 3. GUI layout system — a Panel contains Buttons and other Panels (like HTML's div nesting).
# 4. Menu system — a menu entry can be a single item or a sub-menu with more items inside.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a file system — a single file and a folder with hundreds
#  of files inside both support the same operations: you can get
#  their size, display them, or delete them. A folder just delegates
#  those operations to whatever is inside it. That's Composite — it
#  lets you treat individual objects and groups of objects through
#  the same interface. I'd use it for any tree structure: menus,
#  org charts, or nested UI layouts."
# ==============================================================


class SchoolFile:
    """A leaf node — cannot contain other items."""
    def __init__(self, name, size_kb):
        self.name = name
        self.size_kb = size_kb

    def show(self, indent=0):
        print("  " * indent + f"📄 {self.name}  ({self.size_kb} KB)")

    def get_size(self):
        return self.size_kb


class SchoolFolder:
    """A composite node — can contain files and other folders."""
    def __init__(self, name):
        self.name = name
        self.contents = []

    def add(self, item):
        self.contents.append(item)

    def show(self, indent=0):
        print("  " * indent + f"📁 {self.name}/")
        for item in self.contents:
            item.show(indent + 1)

    def get_size(self):
        return sum(item.get_size() for item in self.contents)


if __name__ == "__main__":
    print("=== Composite Pattern: School Bag File System ===\n")

    # Individual files
    math_notes = SchoolFile("math_notes.txt", 15)
    history_essay = SchoolFile("history_essay.docx", 45)
    class_photo = SchoolFile("class_photo.jpg", 300)
    timetable = SchoolFile("timetable.pdf", 5)

    # Science folder with its own files
    science_folder = SchoolFolder("Science")
    science_folder.add(SchoolFile("science_notes.txt", 20))
    science_folder.add(SchoolFile("experiment_results.txt", 10))

    # Homework folder containing files and the science folder
    homework_folder = SchoolFolder("Homework")
    homework_folder.add(math_notes)
    homework_folder.add(history_essay)
    homework_folder.add(science_folder)  # A folder inside a folder!

    # Top-level school bag
    school_bag = SchoolFolder("My School Bag")
    school_bag.add(homework_folder)
    school_bag.add(class_photo)
    school_bag.add(timetable)

    # Treat the whole structure uniformly
    school_bag.show()
    print(f"\nTotal size of everything in school bag: {school_bag.get_size()} KB")
    print(f"Size of just the Homework folder: {homework_folder.get_size()} KB")
    print(f"Size of a single file (math_notes): {math_notes.get_size()} KB")

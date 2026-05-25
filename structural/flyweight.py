# flyweight.py
# Pattern: Flyweight (Structural)
# Definition: The Flyweight pattern is a structural pattern that reduces
#             memory usage by sharing as much data as possible between similar
#             objects. It splits an object's state into intrinsic data (shared,
#             stored once in a factory) and extrinsic data (unique per instance).
#             It is useful when a program needs to create a very large number
#             of similar objects, such as characters in a text editor or
#             trees in a game world.
# Scenario: A video game has a forest with thousands of trees.
# Each tree has a type (oak, pine), color, and texture — but most trees share the same type.
# Instead of storing the full type data for every single tree, we store it ONCE and share it.
# Each tree only stores its unique position (x, y).

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Text editors — font name/size/style is stored once, shared across millions of characters.
# 2. Particle systems — particle appearance is shared; only position and velocity differ.
# 3. Browser rendering — the same CSS style object is reused for matching DOM elements.
# 4. Map tile applications — the same tile image is shared; only screen coordinates differ.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Imagine a game with a forest of 100,000 trees. Every oak tree has
#  the same texture and colour — only its position on the map differs.
#  Flyweight stores that shared data once in a factory, and each tree
#  object just holds a reference to it plus its own unique position.
#  Instead of 100,000 full objects, you get a handful of shared types
#  and 100,000 tiny position objects. I'd use this for a text editor
#  where millions of characters all share the same font object."
# ==============================================================


class TreeType:
    """Flyweight — stores shared (intrinsic) data for a type of tree. Created only once per type."""
    def __init__(self, name, color, texture):
        self.name = name
        self.color = color
        self.texture = texture

    def draw(self, x, y):
        print(f"  Drawing {self.name} [{self.color}, {self.texture}] at position ({x}, {y})")


class TreeTypeFactory:
    """Manages the pool of shared TreeType objects — creates a new one only when needed."""
    _tree_types = {}

    @classmethod
    def get_tree_type(cls, name, color, texture):
        key = (name, color, texture)
        if key not in cls._tree_types:
            cls._tree_types[key] = TreeType(name, color, texture)
            print(f"  [Factory] New shared type created: '{name}'")
        return cls._tree_types[key]

    @classmethod
    def count(cls):
        return len(cls._tree_types)


class Tree:
    """Each tree only stores its unique (extrinsic) position. All type data is shared."""
    def __init__(self, x, y, tree_type):
        self.x = x
        self.y = y
        self.tree_type = tree_type

    def draw(self):
        self.tree_type.draw(self.x, self.y)


class Forest:
    def __init__(self):
        self.trees = []

    def plant_tree(self, x, y, name, color, texture):
        tree_type = TreeTypeFactory.get_tree_type(name, color, texture)
        self.trees.append(Tree(x, y, tree_type))

    def draw_all(self):
        for tree in self.trees:
            tree.draw()


if __name__ == "__main__":
    print("=== Flyweight Pattern: Video Game Forest ===\n")

    forest = Forest()

    print("Planting trees (shared types are only created once per unique kind):")
    forest.plant_tree(1, 2, "Oak", "green", "rough bark")
    forest.plant_tree(5, 8, "Oak", "green", "rough bark")       # Reuses Oak type
    forest.plant_tree(3, 4, "Pine", "dark green", "smooth bark")
    forest.plant_tree(7, 1, "Oak", "green", "rough bark")       # Reuses Oak type
    forest.plant_tree(2, 9, "Pine", "dark green", "smooth bark") # Reuses Pine type
    forest.plant_tree(6, 3, "Birch", "white", "papery bark")
    forest.plant_tree(9, 5, "Birch", "white", "papery bark")    # Reuses Birch type

    print(f"\nTotal trees planted: {len(forest.trees)}")
    print(f"Unique tree types stored in memory: {TreeTypeFactory.count()}  (memory saved!)\n")

    print("Drawing the forest:")
    forest.draw_all()

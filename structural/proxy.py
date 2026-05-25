# proxy.py
# Pattern: Proxy (Structural)
# Definition: The Proxy pattern is a structural pattern that provides a
#             substitute or placeholder object that controls access to another
#             object. The proxy sits in front of the real object and can add
#             logic such as access control, logging, caching, or lazy loading
#             before forwarding the request — without the caller knowing the
#             difference.
# Scenario: Students can't walk directly into the library storage room.
# They must request books through the librarian (the Proxy).
# The librarian checks if the student has permission, enforces the borrow limit,
# and logs who borrowed what — before forwarding the request to the actual storage.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Internet proxy server — monitors and controls web access in schools or offices.
# 2. Lazy-loading images — image is loaded from disk only when it's about to appear on screen.
# 3. ATM machine — acts as a proxy for your bank account (access control + transaction logging).
# 4. ORM virtual proxy — related database records are fetched only when you first access them.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a school librarian. Students can't walk directly into the
#  storage room — they go through the librarian, who checks their
#  permission, enforces the borrowing limit, logs the transaction,
#  and then fetches the book. The student doesn't even know there's
#  a storage room behind the librarian. That's Proxy — it sits in
#  front of the real object and controls access. I'd use it for
#  lazy loading, access control, or caching results so the real
#  object isn't hit unless absolutely necessary."
# ==============================================================


class LibraryStorage:
    """The real library — stores the actual books and manages availability."""
    def __init__(self):
        self.books = {
            "Harry Potter": True,
            "The Hobbit": True,
            "1984": False,   # Already borrowed by someone
            "Dune": True,
        }

    def borrow_book(self, title):
        if title not in self.books:
            return f"We don't carry '{title}'."
        if not self.books[title]:
            return f"'{title}' is currently checked out."
        self.books[title] = False
        return f"'{title}' borrowed successfully."

    def return_book(self, title):
        if title in self.books:
            self.books[title] = True
            return f"'{title}' returned. Thank you!"
        return f"We don't have '{title}' in our library."


class LibrarianProxy:
    """The librarian — controls, logs, and limits access to the real library storage."""
    BORROW_LIMIT = 2

    def __init__(self):
        self.library = LibraryStorage()
        self.student_borrowed_count = {}

    def borrow_book(self, student_name, title):
        count = self.student_borrowed_count.get(student_name, 0)
        if count >= self.BORROW_LIMIT:
            print(f"  Librarian: Sorry {student_name}, you've hit the {self.BORROW_LIMIT}-book limit!")
            return
        result = self.library.borrow_book(title)
        if "successfully" in result:
            self.student_borrowed_count[student_name] = count + 1
            new_count = self.student_borrowed_count[student_name]
            print(f"  Librarian → {student_name}: {result} (You now have {new_count}/{self.BORROW_LIMIT} books)")
        else:
            print(f"  Librarian → {student_name}: {result}")

    def return_book(self, student_name, title):
        result = self.library.return_book(title)
        if "Thank you" in result:
            count = self.student_borrowed_count.get(student_name, 0)
            self.student_borrowed_count[student_name] = max(0, count - 1)
        print(f"  Librarian → {student_name}: {result}")


if __name__ == "__main__":
    print("=== Proxy Pattern: School Library ===\n")

    librarian = LibrarianProxy()

    print("Alice borrows books:")
    librarian.borrow_book("Alice", "Harry Potter")
    librarian.borrow_book("Alice", "The Hobbit")
    librarian.borrow_book("Alice", "Dune")          # Blocked — limit reached

    print("\nBob tries to borrow a checked-out book:")
    librarian.borrow_book("Bob", "1984")             # Already checked out

    print("\nAlice returns a book:")
    librarian.return_book("Alice", "Harry Potter")

    print("\nBob tries again after Alice returned 1984:")
    librarian.borrow_book("Bob", "Dune")

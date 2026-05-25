# iterator.py
# Pattern: Iterator (Behavioral)
# Definition: The Iterator pattern is a behavioral pattern that provides a
#             way to sequentially access elements of a collection without
#             exposing its underlying structure. It separates the traversal
#             logic from the collection itself, so the same collection can be
#             iterated in different ways. Python's built-in for-loop relies
#             on this pattern via the __iter__ and __next__ protocol.
# Scenario: A music player lets you step through a playlist one song at a time,
# either forwards or in reverse — without needing to know how the songs are stored internally.
# Python's built-in for-loop uses this exact pattern under the hood.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Database cursors — iterate over query result rows one at a time without loading all at once.
# 2. File system walker — step through files and subfolders in a directory tree.
# 3. Social media feed — iterate through posts, loading more as the user scrolls down.
# 4. Python built-ins — lists, dicts, generators, and files all use the iterator protocol.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Imagine a music player with a playlist. You can press Next to
#  move to the next song one at a time, without knowing whether
#  the songs are stored in a list, a database, or a stream. The
#  player just calls next() and the iterator handles where to look.
#  You can even have different iterators on the same playlist —
#  one going forwards, one in reverse — without changing the
#  playlist itself. That's Iterator. Python actually uses this
#  pattern under the hood for every for-loop via the __iter__ and
#  __next__ protocol. I'd use it to traverse a large database
#  result set one row at a time instead of loading everything
#  into memory at once."
# ==============================================================


class Playlist:
    def __init__(self, name):
        self.name = name
        self._songs = []

    def add_song(self, title, artist):
        self._songs.append(f"{title} — {artist}")

    def __iter__(self):
        """Returns a forward iterator (used by Python's for-loop)."""
        return PlaylistIterator(self._songs)

    def reversed_iterator(self):
        """Returns a reverse iterator."""
        return PlaylistIterator(self._songs, reverse=True)


class PlaylistIterator:
    def __init__(self, songs, reverse=False):
        self._songs = list(reversed(songs)) if reverse else songs
        self._position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._position < len(self._songs):
            song = self._songs[self._position]
            self._position += 1
            return song
        raise StopIteration


if __name__ == "__main__":
    print("=== Iterator Pattern: Music Playlist ===\n")

    playlist = Playlist("Weekend Vibes")
    playlist.add_song("Bohemian Rhapsody", "Queen")
    playlist.add_song("Stairway to Heaven", "Led Zeppelin")
    playlist.add_song("Hotel California", "Eagles")
    playlist.add_song("Imagine", "John Lennon")
    playlist.add_song("Smells Like Teen Spirit", "Nirvana")

    print(f"Playing '{playlist.name}' — Forward:")
    for i, song in enumerate(playlist, 1):
        print(f"  {i}. {song}")

    print(f"\nPlaying '{playlist.name}' — Reverse:")
    for i, song in enumerate(playlist.reversed_iterator(), 1):
        print(f"  {i}. {song}")

    print("\nManual iteration (calling next() yourself):")
    it = iter(playlist)
    print(f"  First song:  {next(it)}")
    print(f"  Second song: {next(it)}")
    print(f"  Third song:  {next(it)}")

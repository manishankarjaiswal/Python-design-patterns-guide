# observer.py
# Pattern: Observer (Behavioral)
# Definition: The Observer pattern is a behavioral pattern that defines a
#             one-to-many dependency between objects. When one object (the
#             subject) changes its state, all registered dependents (observers)
#             are notified and updated automatically. It is widely used in
#             event systems, UI frameworks, and real-time dashboards where
#             multiple parts of a system need to react to the same change.
# Scenario: A YouTube channel notifies all its subscribers automatically whenever
# a new video is uploaded. Subscribers can join (subscribe) or leave (unsubscribe)
# at any time, and the channel doesn't need to know anything about them.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. News app push notifications — all subscribers receive an alert when breaking news drops.
# 2. Stock market dashboard — all investor views update when a tracked stock price changes.
# 3. MVC architecture — the View (observer) auto-updates when the Model (subject) changes.
# 4. UI event listeners — a button notifies all registered click handlers when pressed.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a YouTube channel. When a creator uploads a new video,
#  every subscriber instantly gets a notification. The channel
#  doesn't know anything specific about the subscribers — it just
#  loops through its list and calls notify on each one. Subscribers
#  can join or leave at any time without the channel needing to
#  change. That's Observer — a one-to-many relationship where the
#  subject broadcasts changes and observers react automatically.
#  I'd use it for a stock price dashboard where multiple investor
#  views all update in real time the moment a tracked stock price
#  changes, without any view polling for data."
# ==============================================================


class YouTubeChannel:
    """Observable — maintains a subscriber list and notifies them of new uploads."""
    def __init__(self, channel_name):
        self.channel_name = channel_name
        self._subscribers = []
        self.latest_video = None

    def subscribe(self, viewer):
        self._subscribers.append(viewer)
        print(f"  🔔 {viewer.username} subscribed to '{self.channel_name}'")

    def unsubscribe(self, viewer):
        self._subscribers.remove(viewer)
        print(f"  🔕 {viewer.username} unsubscribed from '{self.channel_name}'")

    def upload_video(self, title):
        self.latest_video = title
        print(f"\n  📹 New upload on '{self.channel_name}': \"{title}\"")
        self._notify_subscribers()

    def _notify_subscribers(self):
        if not self._subscribers:
            print("  (No subscribers to notify)")
            return
        for viewer in self._subscribers:
            viewer.receive_notification(self.channel_name, self.latest_video)


class Viewer:
    """Observer — gets notified when a channel they follow uploads a new video."""
    def __init__(self, username):
        self.username = username

    def receive_notification(self, channel_name, video_title):
        print(f"    🎬 {self.username}: New video alert — \"{video_title}\" on {channel_name}")


if __name__ == "__main__":
    print("=== Observer Pattern: YouTube Subscription System ===\n")

    channel = YouTubeChannel("TechWithTim")

    alice = Viewer("Alice")
    bob = Viewer("Bob")
    charlie = Viewer("Charlie")

    print("Subscribing viewers:")
    channel.subscribe(alice)
    channel.subscribe(bob)
    channel.subscribe(charlie)

    channel.upload_video("Python Design Patterns — Full Guide!")

    print()
    channel.unsubscribe(bob)
    print("  (Bob unsubscribed)")

    channel.upload_video("Top 10 Python Libraries You Must Know")

    print()
    channel.unsubscribe(alice)
    channel.unsubscribe(charlie)

    channel.upload_video("How I Built a SaaS in 30 Days")

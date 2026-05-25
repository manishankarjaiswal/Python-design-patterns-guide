# command.py
# Pattern: Command (Behavioral)
# Definition: The Command pattern is a behavioral pattern that encapsulates
#             a request as a standalone object containing all the information
#             needed to perform an action. This allows requests to be queued,
#             logged, scheduled, or undone without the caller needing to know
#             the details of the action — for example, undo/redo in a text
#             editor or job queues in a background task system.
# Scenario: A TV remote control has buttons that each trigger a command.
# Each button press is wrapped in a Command object.
# The remote can also Undo the last action, reverting to the previous state.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Text editor undo/redo — every keystroke or edit is a command object stored in a stack.
# 2. Restaurant order system — waiter records the order as a command and passes it to the kitchen.
# 3. Game input recording — player actions are command objects that can be replayed or replayed.
# 4. Task schedulers — jobs are command objects queued to run at a specific time in the future.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a TV remote. When you press Volume Up, that press is
#  wrapped into a VolumeUpCommand object. The remote doesn't know
#  how the TV works — it just calls execute() on whatever command
#  is attached to that button. And because every command also has
#  an undo() method, pressing Undo simply reverses the last action.
#  That's Command — you turn actions into objects so you can queue
#  them, log them, or undo them. I'd use it in a text editor where
#  every keystroke is a command stored in a stack, so Ctrl+Z walks
#  back through history without the editor knowing anything about
#  the individual edit operations."
# ==============================================================


class Television:
    """The actual device that gets controlled."""
    def __init__(self):
        self.volume = 50
        self.channel = 1
        self.is_on = False

    def power_on(self):
        self.is_on = True
        print(f"  TV: Powered ON. (Volume: {self.volume}, Channel: {self.channel})")

    def power_off(self):
        self.is_on = False
        print("  TV: Powered OFF.")

    def volume_up(self):
        self.volume = min(100, self.volume + 10)
        print(f"  TV: Volume raised to {self.volume}.")

    def volume_down(self):
        self.volume = max(0, self.volume - 10)
        print(f"  TV: Volume lowered to {self.volume}.")

    def channel_up(self):
        self.channel += 1
        print(f"  TV: Switched to channel {self.channel}.")

    def channel_down(self):
        self.channel -= 1
        print(f"  TV: Switched back to channel {self.channel}.")


# --- Command objects ---

class PowerOnCommand:
    def __init__(self, tv):
        self.tv = tv

    def execute(self):
        self.tv.power_on()

    def undo(self):
        self.tv.power_off()


class VolumeUpCommand:
    def __init__(self, tv):
        self.tv = tv

    def execute(self):
        self.tv.volume_up()

    def undo(self):
        self.tv.volume_down()


class ChannelUpCommand:
    def __init__(self, tv):
        self.tv = tv

    def execute(self):
        self.tv.channel_up()

    def undo(self):
        self.tv.channel_down()


# --- The Remote Control (Invoker) ---

class RemoteControl:
    """Stores and executes commands. Also keeps history for undo."""
    def __init__(self):
        self.history = []

    def press(self, command):
        command.execute()
        self.history.append(command)

    def press_undo(self):
        if self.history:
            last = self.history.pop()
            print("  [Undo]")
            last.undo()
        else:
            print("  [Undo] Nothing to undo.")


if __name__ == "__main__":
    print("=== Command Pattern: TV Remote Control ===\n")

    tv = Television()
    remote = RemoteControl()

    print("Pressing buttons:")
    remote.press(PowerOnCommand(tv))
    remote.press(VolumeUpCommand(tv))
    remote.press(VolumeUpCommand(tv))
    remote.press(ChannelUpCommand(tv))
    remote.press(ChannelUpCommand(tv))

    print("\nPressing Undo three times:")
    remote.press_undo()  # Undo second channel change
    remote.press_undo()  # Undo first channel change
    remote.press_undo()  # Undo second volume up

# bridge.py
# Pattern: Bridge (Structural)
# Definition: The Bridge pattern is a structural pattern that decouples an
#             abstraction from its implementation so that the two can vary
#             independently. Instead of one large inheritance hierarchy that
#             mixes two concerns, you split them into two separate hierarchies
#             that can be combined freely — like mixing any remote type with
#             any TV brand.
# Scenario: You have different types of remote controls (Basic, Smart) and
# different TV brands (Samsung, LG). The Bridge pattern separates the remote type
# from the TV brand so you can mix and match any remote with any TV freely.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Drawing app — separate Shape (circle, square) from Renderer (vector, raster).
# 2. Messaging app — separate Message type (urgent, normal) from Channel (email, SMS).
# 3. Payment system — separate Transaction type (refund, charge) from Gateway (PayPal, Stripe).
# 4. Logging — separate log level (DEBUG, ERROR) from destination (file, console, database).
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Imagine you have two TV brands and two remote types. Without Bridge
#  you'd need a class for every combination — SamsungBasicRemote,
#  LGSmartRemote, and so on. Bridge separates the two concerns into
#  their own hierarchies so you can mix and match freely. Any remote
#  works with any TV. I'd use this whenever I have two dimensions of
#  variation — like message type and delivery channel — that need
#  to evolve independently of each other."
# ==============================================================


# --- TV Brands (the "implementation" side) ---

class SamsungTV:
    def turn_on(self):
        print("  Samsung TV: Powering ON with Samsung startup animation.")

    def turn_off(self):
        print("  Samsung TV: Powering OFF.")

    def set_channel(self, channel):
        print(f"  Samsung TV: Switching to channel {channel}.")


class LgTV:
    def turn_on(self):
        print("  LG TV: Powering ON with LG WebOS home screen.")

    def turn_off(self):
        print("  LG TV: Powering OFF.")

    def set_channel(self, channel):
        print(f"  LG TV: Switching to channel {channel}.")


# --- Remote Controls (the "abstraction" side) ---

class BasicRemote:
    def __init__(self, tv):
        self.tv = tv  # Bridge: holds a reference to any TV brand

    def power_on(self):
        self.tv.turn_on()

    def power_off(self):
        self.tv.turn_off()

    def change_channel(self, channel):
        self.tv.set_channel(channel)


class SmartRemote(BasicRemote):
    """Extended remote — adds smart features on top of the basic ones."""
    def open_app(self, app_name):
        print(f"  Smart Remote: Launching app '{app_name}' on TV.")

    def voice_command(self, command):
        print(f"  Smart Remote: Voice command heard — '{command}'")


if __name__ == "__main__":
    print("=== Bridge Pattern: TV Remote Control ===\n")

    print("--- Basic Remote + Samsung TV ---")
    samsung = SamsungTV()
    basic = BasicRemote(samsung)
    basic.power_on()
    basic.change_channel(5)
    basic.power_off()

    print("\n--- Smart Remote + LG TV ---")
    lg = LgTV()
    smart = SmartRemote(lg)
    smart.power_on()
    smart.open_app("Netflix")
    smart.voice_command("Play Stranger Things")
    smart.change_channel(10)
    smart.power_off()

    print("\n--- Smart Remote + Samsung TV (mix and match!) ---")
    smart_on_samsung = SmartRemote(SamsungTV())
    smart_on_samsung.power_on()
    smart_on_samsung.open_app("YouTube")
    smart_on_samsung.power_off()

# adapter.py
# Pattern: Adapter (Structural)
# Definition: The Adapter pattern is a structural pattern that converts the
#             interface of one class into another interface that a client
#             expects. It acts as a bridge between two incompatible interfaces,
#             allowing them to work together without modifying either of the
#             original classes — much like a plug adapter for different sockets.
# Scenario: You have old headphones with a 3.5mm audio jack, but your new phone
# only has a USB-C port. An adapter plug bridges the gap so the old headphone
# still works with the new phone — without changing either device.

# ==============================================================
# REAL-WORLD USE CASES:
# 1. Payment gateways — adapt an old PayPal API to fit a new checkout system interface.
# 2. Database migration — adapt old MySQL queries to work with a new PostgreSQL layer.
# 3. Third-party libraries — wrap an external library to match your app's expected interface.
# 4. Legacy systems — make an old XML-based web service work with a modern JSON API.
# ==============================================================

# ==============================================================
# HOW TO EXPLAIN IN AN INTERVIEW:
# "Think of a travel plug adapter — your old headphone jack doesn't
#  fit the new USB-C port, so you plug an adapter in between. That's
#  exactly the Adapter pattern. You have two incompatible interfaces,
#  and the Adapter wraps one of them so the other side can talk to
#  it — without changing either original class. I'd use this when
#  integrating a third-party library or a legacy API into a new
#  system that expects a different interface."
# ==============================================================


class OldHeadphone:
    """The old device — only knows how to use a 3.5mm audio jack."""
    def plug_in_3_5mm(self):
        return "Old headphone: connected via 3.5mm jack — playing music!"


class NewPhone:
    """The new phone — only accepts USB-C devices."""
    def connect(self, usb_c_device):
        return usb_c_device.connect_via_usb_c()


class HeadphoneAdapter:
    """The Adapter — lets the old headphone pretend to be a USB-C device."""
    def __init__(self, old_headphone):
        self.old_headphone = old_headphone

    def connect_via_usb_c(self):
        # Internally delegates to the old headphone's 3.5mm method
        audio_output = self.old_headphone.plug_in_3_5mm()
        return f"[Adapter] USB-C signal received → converting to 3.5mm... {audio_output}"


if __name__ == "__main__":
    print("=== Adapter Pattern: Headphone Adapter ===\n")

    old_headphone = OldHeadphone()
    new_phone = NewPhone()

    print("Trying to use old headphone directly with new phone:")
    print("  (The phone only speaks USB-C — this would fail without an adapter!)\n")

    adapter = HeadphoneAdapter(old_headphone)

    print("Using the adapter:")
    result = new_phone.connect(adapter)
    print(f"  {result}")

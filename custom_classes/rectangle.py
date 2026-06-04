"""
Topic: Custom Classes in Python
Task: Rectangle class that:
  1. Requires length:int and width:int on init
  2. Is iterable
  3. Iteration yields {'length': <VALUE>} first, then {width: <VALUE>} second
"""


class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        # First yield: length in format {'length': <VALUE_OF_LENGTH>}
        yield {'length': self.length}
        # Second yield: width in format {width: <VALUE_OF_WIDTH>}
        yield {'width': self.width}


# ── Demo ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    rect = Rectangle(length=10, width=5)

    print("Iterating over Rectangle instance:")
    for item in rect:
        print(item)

    # Also works with list() / tuple() etc.
    print("\nAs a list:", list(rect))

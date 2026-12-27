"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
"""

import os

ENTRY = "Spread mayo on the outside of two sourdough slices, pile 80g grated cheddar and mozzarella inside, cook low 3 min a side under a lid till deep gold and molten — grate, don't slice, the cheese."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Bread, cheese blend, mayo crust fat, low-and-slow timing, lid + grated-cheese trick.

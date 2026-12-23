"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single text message, in the voice of an empty desk mug
begging its owner for an afternoon refill, to /output/entry.txt.
"""

import os

TEXT = (
    "hi, it's 3pm and i'm your mug. i've been empty so long "
    "the desk plant offered me its water. refill me before "
    "i say yes and become a planter."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    print(TEXT)
    print(f"({len(TEXT)} characters -> {path})")


if __name__ == "__main__":
    main()

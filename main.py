#!/usr/bin/env python3
"""Write the one-line late excuse entry to /output/entry.txt."""

import os

ENTRY = "My neighbour's goat slipped into my stairwell, ate my bus pass, and followed me to work — it owns my route now."


def main() -> None:
    # Guard the stairwell-goat scene: the bus-pass punchline must stay last.
    assert ENTRY.endswith("it owns my route now.")
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == ENTRY, "entry must have no surrounding whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()

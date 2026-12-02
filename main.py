#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one line to /output/entry.txt: the excuse a microwave gives when
it has stopped heating the food but keeps spinning.
"""

import os

ENTRY = "The plate spun for two minutes and the soup is still cold, so I have decided the soup is the problem, not me."

# The house gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space. Refuse to write an invalid line.
assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry fails the gate"


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Exactly the line, no trailing newline: the gate counts characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

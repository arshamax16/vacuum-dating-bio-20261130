"""Funniest Robot Vacuum Dating Bio — make.fun one-liner entry.

Writes the winning bio line to /output/entry.txt (gate: 1-160 chars).
"""

import os

BIO = "I don't ghost. I just get stuck under the bed for three days and pretend I meant to be there."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(BIO) <= 160:
        raise ValueError(f"bio is {len(BIO)} chars, must be 1-160")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()

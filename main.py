"""Umbrella Excuse — entry program.

Writes one funny excuse line — blaming a late arrival on an umbrella
that quit — to /output/entry.txt, creating /output first if needed.
The file contains exactly that line and nothing else.
"""

import os

LINE = (
    "Sorry I am late — my umbrella saw the rain, filed for emotional "
    "leave, and left me to negotiate a peace treaty with the sky alone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

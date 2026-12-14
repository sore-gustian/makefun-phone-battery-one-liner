"""What Your Phone Battery Really Thinks of You.

The battery keeps receipts: full charge, near-death drain, and
the owner acting shocked about it every single day.
"""

import os

LINE = (
    "You charge me to 100, drain me to 2, then act surprised "
    "I have trust issues."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

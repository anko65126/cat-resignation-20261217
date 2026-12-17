"""A formal resignation, left on the kitchen counter."""

import os

LETTER = (
    "I resign: nine years of 6 a.m. yowling, supervised naps, litter "
    "inspections, and you still bought the wrong salmon. "
    "Effective immediately. - Management"
)


def deliver():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    deliver()

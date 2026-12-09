#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single believable excuse for arriving late to work:
one sentence, under 140 characters.
"""

import os

ENTRY = (
    "My 7:40 bus waited while the driver coaxed a runaway golden "
    "retriever off the road, and I stayed because it had my lunch bag "
    "in its mouth."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

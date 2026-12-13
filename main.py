"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Entry for the make.fun bounty of the same name. The program writes one
original one-line excuse to /output/entry.txt and prints it to stdout.
"""

import os

JOKE = (
    "I added a 400-line config file to print hello world so that at 3 a.m., "
    "when it prints 'hello' twice, I have 400 suspects."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()

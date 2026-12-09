#!/usr/bin/env python3
"""Describe Your Cat in One Line - make.fun entry.

Writes one line describing my cat to /output/entry.txt.
Standard library only.
"""

LINE = (
    "Miso, my one-eared tabby, frisks every grocery bag like customs, "
    "then parks himself on the one laptop key I need and purrs at full volume."
)


import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

"""Fridge's Worst Advice entry: writes one line of terrible advice from a
fridge to its owner to /output/entry.txt. Offline and deterministic: the
text is fixed, byte-identical on every run."""

import os

LINE = "That chicken smells funny because it's evolving \u2014 eat it tonight, before it learns to open the door from the inside."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

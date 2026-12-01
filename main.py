"""Fridge's Worst Advice entry: writes one line of terrible advice from a
fridge to its owner to /output/entry.txt. Offline and deterministic: the
text is fixed, byte-identical on every run."""

import os

LINE = "That chicken smells funny because it's evolving \u2014 eat it tonight, before it learns to open the door from the inside."


def main():
    # Gate self-check (RULES: /output/entry.txt must be 1-280 chars, one line).
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

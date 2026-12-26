"""Typing Dots, Then Nothing: one line, at most 140 characters.

Writes the entry line to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "Mum typed for six minutes, then nothing \u2014 I have now confessed "
    "in my head to everything since 2009, including the dent in her car."
)
MAX_LEN = 140
OUTPUT = "/output/entry.txt"


def checked_line():
    # Gate: UTF-8 text of 1 to 140 characters, one line, not only space.
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-blank line")
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(f"entry is {len(LINE)} characters, cap is {MAX_LEN}")
    return LINE


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(checked_line() + "\n")


if __name__ == "__main__":
    main()

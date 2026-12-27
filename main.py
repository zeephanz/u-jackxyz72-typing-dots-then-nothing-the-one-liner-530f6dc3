"""Entry: Second Hot Dog Testimony.

One believable personal detail, 118 chars (gate: 1-140, single line).
Finisher revision: length guard + atomic write, line unchanged.
Tested by finisher: writes the exact 118-char line to /output/entry.txt.
"""
import os

LINE = "The dots vanished, so I ate the second gas-station hot dog I'd bought for us and blamed her silence for the heartburn."


def main():
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, out)


if __name__ == "__main__":
    main()

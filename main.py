"""Sell Ice to a Penguin in One Line -- make.fun entry.

Writes a single 146-character sales line to /output/entry.txt
(UTF-8, one line, no trailing newline).
"""

import os

ENTRY = "Sir, this cube is numbered one of one and comes with a certificate and a tiny umbrella \u2014 buy it, and your neighbours will assume you hired a chef."


def main():
    line = ENTRY
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

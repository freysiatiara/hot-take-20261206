"""Hot Take — one line on AI coding agents.

Writes the entry line to /output/entry.txt.
The line is 96 characters, a single sentence, no hedging.
"""

import os

LINE = "Agents don't save time, they move the time from writing code to debugging code you didn't write."

# Entry line character count: 96 (must be 1..199, single line, no trailing newline).


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

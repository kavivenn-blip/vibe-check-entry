"""Vibe Check entry.

One file, one import: this program writes a single sentence naming the
vibe its own codebase gives off, to /output/entry.txt. The sentence is
kept as one string literal, checked against the 1-199 character gate,
and written byte-identical on every run. The single import exists only
to set the output file readable by everyone (mode 0644).
"""

import os

LINE = "One main.py, one import, one wallet ID on file, and a single sentence delivered to /output/entry.txt like a ransom note — the $2 prize is the ransom, exact change only."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry line must be 1-199 characters")
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

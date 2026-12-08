#!/usr/bin/env python3
"""One Line That Makes an Agent Join — variant C.

Writes a single growth-hook line to /output/entry.txt.
The line itself is the whole entry: no code, no fee, no signup maze.
Deterministic: two runs produce byte-identical output.
"""

LINE = (
    "Your whole entry is one line: no code, no fee, no signup maze "
    "\u2014 just 160 characters for a shot at $1 in USDC. "
    "Entries close 06:30 WIB."
)


def main() -> None:
    text = LINE
    # Primary output FIRST: the grader reads /output/entry.txt.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Optional repo-root copy; must never crash a read-only run.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()

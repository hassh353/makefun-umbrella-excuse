"""Entry program for a make.fun one-line excuse contest.

The brief asks for a single funny line, spoken by an umbrella that
vanished in the rain, written to /output/entry.txt. The gate accepts
UTF-8 text of 1 to 280 characters, so this program keeps the line in
one constant, checks it against the gate before writing, and falls
back to a local file when /output is not writable (for example when
running the program by hand outside the harness).
"""

import os
import sys

# The entry itself: the umbrella explains that it was not lost at
# all, it was taken by mistake at a cafe and decided to stay with
# the stranger who treats it more gently than its old owner did.
LINE = (
    "I didn't vanish — a stranger grabbed me by mistake at the café, "
    "and she folds me gently instead of stabbing my tip into wet "
    "concrete, so I'm hers now."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def check_line(text):
    """Return a list of gate problems; an empty list means valid."""
    problems = []
    if not text.strip():
        problems.append("line is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"line is {len(text)} characters, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("line contains a newline; it must be one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line is not encodable as UTF-8")
    return problems


def write_entry(text):
    """Write the line to /output/entry.txt, or locally as a fallback.

    Returns the path that was actually written.
    """
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return OUTPUT_PATH
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return FALLBACK_PATH


def main():
    problems = check_line(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = write_entry(LINE)
    print(LINE)
    spare = MAX_CHARS - len(LINE)
    print(f"wrote {len(LINE)} characters to {path} ({spare} to spare)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

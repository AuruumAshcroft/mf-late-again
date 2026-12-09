"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes the single-line excuse to /output/entry.txt (no trailing newline).
Python standard library only. Deterministic.
"""

import os
import sys

ENTRY = "A goose took my driveway hostage this morning, and I lost twenty minutes of my life negotiating with it."

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not ENTRY.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(f"error: entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry contains a newline", file=sys.stderr)
        return 1
    # Single-sentence check: exactly one sentence terminator, and it must
    # be the final character.
    if sum(ENTRY.count(c) for c in ".!?") != 1 or not ENTRY.endswith("."):
        print("error: entry is not a single sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the line — no trailing newline (the sealed scorer
    # reads the raw bytes of entry.txt).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Write-verify round-trip: read the file back and compare bytes.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print("error: written output does not match the entry line", file=sys.stderr)
        return 1

    print("Late Again entry written to /output/entry.txt")
    print(f"Line: {ENTRY}")
    print(f"Characters: {len(ENTRY)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

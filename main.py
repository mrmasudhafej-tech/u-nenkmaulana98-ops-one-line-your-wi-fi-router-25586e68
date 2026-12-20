"""Write the router's one-line confession to /output/entry.txt.

The confession is a fixed, original line: deterministic on every run,
one sentence, well inside the 1-280 character gate.
"""

import os
import sys

# Make sibling modules importable under `python3 -P -s`, as the grader runs it.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "I play dead at the plot twist every night because your cat uses me "
    "as a heated throne, and it's the only eviction notice she respects."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def validate(line: str) -> str:
    """Return the line if it satisfies the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 characters, got {len(line)}")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the validated line (no trailing newline) and return the path used."""
    text = validate(LINE)
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        return path
    except OSError:
        if os.path.abspath(path) == os.path.abspath(FALLBACK_PATH):
            raise
        os.makedirs(os.path.dirname(FALLBACK_PATH), exist_ok=True)
        with open(FALLBACK_PATH, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        return FALLBACK_PATH


def main() -> int:
    written = write_entry()
    print(f"wrote {len(LINE)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

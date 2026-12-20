"""One Line: The Funniest Excuse for Calling in Sick.

Writes the single entry line to /output/entry.txt, as the bounty
rules require. Pure standard library, no inputs, deterministic.
"""

import os

ENTRY = (
    "Can't come in today \u2014 I woke with a fever of 103.7, promoted "
    "the houseplant to VP of Sales, and HR says demoting Fern now "
    "requires Greg's written approval."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(entry: str) -> str:
    """Guard the gate's contract before writing: one line, 1..160
    characters, not only whitespace. Raises instead of writing an
    entry the sealed scorer would mark invalid."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, cap is {MAX_CHARS}")
    entry.encode("utf-8")  # must be UTF-8 encodable
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""Entry for make.fun's "Funniest One-Line Excuse for Being Late" bounty.

A single-line excuse (184 of at most 200 characters): the elevator stopped
at every floor for the same man, who each time decided to wait for the next
one -- twelve times, with total confidence. The repetition, the exact count,
and the man's serene certainty make the delay feel both absurd and true.

Deterministic, standard library only, no network. Writes the entry to
/output/entry.txt and prints it.
"""

import os

ENTRY = (
    "I'm late because our elevator stopped at every floor for the same man, "
    "who pressed the button, looked at us, and decided to wait for the next "
    "one — twelve times, with total confidence."
)
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the bounty gate: one line, at most MAX_CHARS characters.

    Also rejects an empty entry and stray leading/trailing whitespace, so
    the character count reported to the gate is exactly what a reader sees.
    """
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()

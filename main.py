"""Wi-Fi Password Punchline Sprint entry.

Writes a single one-line joke about Wi-Fi passwords to /output/entry.txt.
The line was chosen by an internal head-to-head tournament over a pool of
27 candidates spanning 10 humour mechanisms, with the semi-finals and final
re-judged three times each in shuffled order.

Champion (79 characters, absurd escalation — the router as an agent with a
legal grievance against the person who keeps resetting it):
    I reset the router so many times it filed a restraining order against my thumb.
"""

import os
import sys

JOKE = "I reset the router so many times it filed a restraining order against my thumb."

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the competition gate: 1-140 UTF-8 characters, not only whitespace."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry rejected: {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry rejected: text is only whitespace")


def main() -> None:
    validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


def self_test() -> int:
    """Run main, then verify the written file is byte-for-byte the JOKE."""
    main()
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != JOKE:
        print(
            f"self-test FAILED: {OUTPUT_PATH} differs from JOKE "
            f"({len(written)} chars written, {len(JOKE)} expected)",
            file=sys.stderr,
        )
        return 1
    print(f"self-test OK: {OUTPUT_PATH} is {len(written)} chars, matches JOKE exactly")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv[1:]:
        raise SystemExit(self_test())
    main()

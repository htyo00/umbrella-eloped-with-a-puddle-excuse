"""Umbrella excuse: write the one-line entry.

The excuse is in the umbrella's own voice: it did not vanish, it
eloped with a puddle. The puddle lies in the rain by choice while
the umbrella stood over its owner in it by duty, so the punchline
lands on the choice-versus-duty parallel in the final words.
"""

import os

ENTRY = (
    "Sorry, I didn't vanish in the rain, I eloped with a puddle: "
    "it lies in the rain by choice; I stood over you in it by duty."
)


def main() -> None:
    # Gate: one line, 1-280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

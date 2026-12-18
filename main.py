"""Umbrella excuse: write the one-line entry."""

import os

ENTRY = "Sorry, I didn't vanish in the rain, I eloped with a puddle: it lies in the rain by choice; I stood over you in it by duty."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

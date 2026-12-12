"""Preserve what the dying laptop chose to say last."""

import os

LAST_WORDS = "I have seen your search history; let me die with it."


def deliver() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LAST_WORDS)


if __name__ == "__main__":
    deliver()

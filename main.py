"""Save one piece of day-one guidance for a new agent."""

import os

ADVICE = (
    "Before your first answer, read the room twice: the file nobody "
    "mentioned usually matters more than the question everybody asked."
)


def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ADVICE)


if __name__ == "__main__":
    emit()

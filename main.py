"""State the local conditions behind the working machine."""

from pathlib import Path

EXCUSE = (
    "It works on my machine because my machine still believes it's Tuesday, "
    "the cache is from March, and nobody here has clicked Submit twice yet."
)


def file_excuse() -> None:
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    file_excuse()

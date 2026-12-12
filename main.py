"""Record the dog's verdict on living with its human."""

from pathlib import Path

REVIEW = (
    "★★★★☆ Great human: walks me at dawn, shares the last bite of toast, "
    "but vacuums like it owes him money and still calls my sock collection "
    "'theft.'"
)


def publish() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    publish()

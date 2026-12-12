"""Write the overnight refactor commit line to the entry file."""

from pathlib import Path

LINE = (
    "refactor(auth): renamed each variable to an honest name, merged three "
    "login flows into one, and taught the cache to forget — tests pending, "
    "confidence absolute."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

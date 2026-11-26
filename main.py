"""Entry program for the make.fun bounty "Monday Morning Punchlines".

Running it writes the entry's single Monday-morning joke to
/output/entry.txt, the file the competition's gate scorer reads. The
joke is 115 characters long, well inside the competition's
200-character cap, and it is the program's only output.

Only the Python 3 standard library is used.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

JOKE = (
    "Monday called: it wants its motivation back. I told it to file "
    "a ticket — it's still pending, just like my weekend."
)


def write_joke(path: Path, text: str) -> None:
    """Write *text* to *path* as UTF-8, creating /output if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    write_joke(OUTPUT_PATH, JOKE)


if __name__ == "__main__":
    main()

"""Write the dying phone's last line to the entry file."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_LENGTH = 93

# A specific will, not a charger cliche: the 1% anchor opens it, the
# tabs carry it, and the punchline lands on the final word.
last_line = " ".join(
    [
        "At 1%, my last request: close the 47 tabs gently;",
        "they were holding up the whole personality.",
    ]
)


def main() -> None:
    assert len(last_line) == EXPECTED_LENGTH, len(last_line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(last_line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

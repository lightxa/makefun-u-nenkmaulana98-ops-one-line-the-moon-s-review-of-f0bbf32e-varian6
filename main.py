"""One Line: The Moon's Review of Earth.

Writes a single line, at most 140 characters, in the Moon's voice.
The angle is the neighbor who is photographed every night from
Earth's lit cities, called distant, and never once visited.
"""

from pathlib import Path

LINE = (
    "You light every city and photograph me nightly, then call me "
    "distant; four billion years, neighbor, and not one knock."
)


def validate(line: str) -> str:
    """Return the line unchanged if it passes the gate, else raise."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} characters, over 140")
    return line


def main() -> None:
    line = validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

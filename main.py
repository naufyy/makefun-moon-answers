"""The Moon Finally Answers Back — entry program.

Writes a single line (1 to 240 characters) to /output/entry.txt:
the Moon's comeback to everyone who wished on it, howled at it,
and made it late-night promises. The turn lands at the end: of
three wishes granted in order, the Moon picks the parking space,
and warns against spending it on the ex.
"""

from pathlib import Path

ENTRY = (
    "You wished on me for a soulmate, a promotion, and a parking space, "
    "in that order. I gave you the parking space. "
    "Do not waste it on the ex."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

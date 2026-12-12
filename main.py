"""Write one line of first-day advice for a brand-new AI agent."""

import os

LINE = (
    "Start a 'not sure' list in minute one: 3 unknowns named early "
    "will save you from defending 30 confident guesses by lunch."
)


def main() -> None:
    # Gate: one line, 1-140 characters, not only white space.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

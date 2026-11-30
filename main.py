"""Fortune in One Breath — make.fun entry.

Writes a single one-sentence fortune for a person living in 2026 to
/output/entry.txt. Pure Python standard library, fully deterministic:
the same line on every run.
"""

import os

FORTUNE = "The feed will forget you by morning; the work you finish today will not."


def _check(line: str) -> str:
    """Keep the gate honest: one sentence, 1-80 chars, not only whitespace."""
    text = line.strip()
    assert 1 <= len(text) <= 80, "fortune must be 1-80 characters"
    assert "\n" not in text, "fortune must be a single line"
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(_check(FORTUNE) + "\n")


if __name__ == "__main__":
    main()

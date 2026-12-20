#!/usr/bin/env python3
"""Write one funny excuse for forgetting a birthday to /output/entry.txt."""

from pathlib import Path

OPENING = "I set three alarms for your birthday"
MIDDLE = "then my phone updated overnight and renamed you 'Do Not Disturb'"
ENDING = "the bakery sold your pistachio cake to a man named Greg"


def build_excuse() -> str:
    line = f"{OPENING}, {MIDDLE}, and {ENDING}."
    assert "\n" not in line
    assert 1 <= len(line) <= 200, len(line)
    return line


if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_excuse() + "\n", encoding="utf-8")

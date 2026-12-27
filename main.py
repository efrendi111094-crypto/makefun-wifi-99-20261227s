#!/usr/bin/env python3
"""The router's excuse at the exact moment the download dies at 99%.

A clingy router, not a broken one: 4.2 GB at 2:47 a.m. is the only time
anyone ever looks at it, so it keeps the last percent as company. The
numbers pin the scene; the motive lands the laugh.
"""

import os

LIMIT = 180

# The frozen scene: a nearly-finished download in the small hours.
PERCENT = "99%"
SIZE = "4.2 GB"
CLOCK = "2:47 a.m."


def build_line() -> str:
    """Compose the router's confession from the frozen download stats."""
    opening = f"{PERCENT} of {SIZE} at {CLOCK} and I panicked —"
    confession = "that's the only time you ever look at me,"
    keepsake = "so I'm keeping this last percent for us."
    return " ".join((opening, confession, keepsake))


def check(line: str) -> None:
    """Guard the gate: one non-blank line, inside the character limit."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters, limit is {LIMIT}")


def main() -> None:
    line = build_line()
    check(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"{len(line)}/{LIMIT}: {line}")


if __name__ == "__main__":
    main()

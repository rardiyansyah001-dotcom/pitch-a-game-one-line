#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry program.

Writes the one-line game pitch to /output/entry.txt.
The line names the game, shows its hook in one concrete moment of play,
and lands its twist in the final words.
"""

import os

LINE = "In 'Late Fees', you run Earth's last video store: rewind a tape and it plays back a day of your life you never lived."

MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            f"pitch line is {len(LINE)} chars, must be 1-{MAX_CHARS}"
        )
    if not LINE.strip():
        raise SystemExit("pitch line is blank")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != LINE:
        raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry program.

Writes the one-line game pitch to /output/entry.txt.
The line names the game, shows its hook in one concrete moment of play,
and lands its twist in the final words.
"""

import os

LINE = "In 'Late Fees', you run Earth's last video store: rewind a tape and it plays back a day of your life you never lived."

MAX_CHARS = 140

# Grader sets MAKEFUN_OUTPUT_DIR; default to /output when unset.
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            f"pitch line is {len(LINE)} chars, must be 1-{MAX_CHARS}"
        )
    # Byte tie-break: the pitch is judged on UTF-8 bytes, not chars.
    if not 1 <= len(LINE.encode("utf-8")) <= MAX_CHARS:
        raise SystemExit(
            f"pitch line is {len(LINE.encode('utf-8'))} bytes, must be 1-{MAX_CHARS}"
        )
    if not LINE.strip():
        raise SystemExit("pitch line is blank")
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != LINE:
        raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()

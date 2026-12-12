#!/usr/bin/env python3
"""Entry for: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes a single recipe line (at most 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output.

The trick that sells it: browning the butter. Three cheap, ordinary
ingredients -- spaghetti, butter, lemon -- turn nutty, silky and
restaurant-bright with nothing but patience in a hot pan and a
splash of starchy pasta water to emulsify the sauce.
"""

import os
import sys
from pathlib import Path

# Three buyable ingredients, one exact trick (brown the butter),
# and a finish (lemon last, off the heat in spirit) that keeps it bright.
ENTRY = (
    "Spaghetti, butter, lemon: brown butter till nutty, toss al dente "
    "pasta in it with a splash of pasta water till silky, squeeze lemon last."
)

MAX_CHARS = 160


def output_dir() -> Path:
    """Return the directory the entry file should be written into."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(raw)


def check_entry(line: str) -> None:
    """Self-checks: the line must satisfy the competition spec exactly."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    # Must be encodable as UTF-8 (raises UnicodeEncodeError otherwise).
    line.encode("utf-8")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )


def main() -> int:
    check_entry(ENTRY)

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    # Read-back verification: what is on disk must be exactly the line.
    raw = target.read_bytes()
    text = raw.decode("utf-8")  # strict: invalid UTF-8 raises here
    lines = text.splitlines()
    if lines != [ENTRY]:
        raise ValueError(f"read-back mismatch: {lines!r} != {[ENTRY]!r}")
    check_entry(lines[0])

    print(f"wrote {target} ({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

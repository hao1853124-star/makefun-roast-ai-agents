#!/usr/bin/env python3
"""make.fun entry: Best One-Line Roast of AI Agents Wins.

Reads the roast line from entry.txt shipped in this repository, validates
it against the competition gate (UTF-8, 1-160 chars, single line, not only
whitespace) and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_line() -> str:
    path = os.path.join(HERE, "entry.txt")
    with open(path, encoding="utf-8") as f:
        return f.read()


def validate(line: str) -> None:
    assert line == line.strip(), "line has surrounding whitespace"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    assert line.endswith("."), "entry must be a single sentence ending with a period"
    assert all(c.isprintable() for c in line), "line must contain only printable characters"


def main() -> int:
    line = load_line()
    validate(line)

    if "--check" in sys.argv[1:]:
        print(f"OK: {len(line)} chars, single sentence")
        print(f"Entry: {line}")
        return 0

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and verify an exact round-trip.
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == line, "round-trip mismatch"
    assert len(back.encode("utf-8")) == len(line.encode("utf-8")), "byte-length mismatch"
    print(f"Wrote {path}: {len(line)} chars, {len(line.encode('utf-8'))} bytes")
    print(f"Entry: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

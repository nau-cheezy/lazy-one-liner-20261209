#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — print the one-line entry.

The entry is a single line: a joke about being lazy, no longer than
200 characters. It is read from entry.txt, so what prints is exactly
what was submitted, and the same line is written to
/output/entry.txt for the grader.
"""
import os
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MAX_CHARS = 200


def main() -> None:
    entry = ENTRY_FILE.read_text(encoding="utf-8").strip()
    # Fail loudly instead of submitting a broken entry: the bounty
    # requires one single line of at most 200 characters.
    if not entry:
        raise SystemExit("entry.txt is empty")
    if "\n" in entry:
        raise SystemExit("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / "entry.txt"
    out_path.write_text(entry + "\n", encoding="utf-8")
    # The grader reads /output as another user: the file must be
    # world-readable (mode 0644) by the time the program exits.
    os.chmod(out_path, 0o644)
    print(entry)


if __name__ == "__main__":
    main()

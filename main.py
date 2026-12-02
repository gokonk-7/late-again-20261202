#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one funny line -- an excuse for being late to work -- to
/output/entry.txt (or $OUTPUT_DIR/entry.txt), with no trailing newline.
"""

import os
from pathlib import Path

# The line. One sentence, straight face, no setup, no explanation after it.
LINE = "I got stuck behind a tour group in our own lobby and they gave me the full tour of the building I work in."

MIN_CHARS = 1
MAX_CHARS = 159


def main() -> None:
    line = LINE
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
    )
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line, "entry must be a single line"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line, encoding="utf-8")
    print(f"wrote {entry_path} ({len(line)} characters)")


if __name__ == "__main__":
    main()

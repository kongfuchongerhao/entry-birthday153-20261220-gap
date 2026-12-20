"""Funniest One-Line Excuse for Forgetting a Birthday: entry.

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I didn't forget your birthday; I remembered it so hard last Tuesday "
    "that I celebrated alone, ate a whole cake in your honor, and my brain "
    "filed the whole thing under 'done.'"
)

MAX_CHARS = 200


def check(text: str) -> None:
    """Guard the entry's shape: one line, trimmed, within the cap.

    Trimming matters because emit() appends the trailing newline itself;
    whitespace baked into ENTRY would skew both the char count and any
    verbatim comparison against the approved line.
    """
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")


def destination() -> Path:
    """Resolve where entry.txt lands, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / "entry.txt"


def emit(text: str, target: Path) -> None:
    """Write atomically: temp file in the same dir, then os.replace."""
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    os.replace(tmp, target)


def main() -> int:
    check(ENTRY)
    target = destination()
    emit(ENTRY, target)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{MAX_CHARS} chars -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

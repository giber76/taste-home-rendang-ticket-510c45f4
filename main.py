"""Emit the taste-of-home line.

Grandma's rendang trick is patience with a visible endpoint: let the
coconut milk split, so the beef fries in its own fragrant oil until
the sauce turns mahogany and clings. The family detail at the end --
Dad arriving with his plate like a ticket -- is the smell doing its
work before anyone is called.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "entry.txt"
MAX_CHARS = 200


def load_line() -> str:
    """Read the recipe line and reject anything the gate would reject."""
    text = SOURCE.read_text(encoding="utf-8")
    if text != text.strip():
        raise SystemExit("line carries padding or a trailing newline")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must stay on a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise SystemExit("line carries a control character")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"line length {len(text)} breaks the 1-200 gate")
    if not text.strip():
        raise SystemExit("line is blank")
    return text


def destination() -> Path:
    """Where the harness expects the answer, overridable for local runs."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> int:
    # Deterministic by construction: same source line, same bytes out,
    # on every graded run. Nothing here reads the clock or the network.
    line = load_line()
    target = destination()
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise SystemExit("output drifted from the source line")
    print(f"delivered {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Craft notes
-----------
The line is built around one two-stage home mechanism rather than a
single vague tip: parboiling and shaking roughens the potato edges,
then roasting in sizzling duck fat at an exact temperature turns those
ragged edges glassy-crisp while the centres stay fluffy. Each stage
carries its own time and texture word, so the trick is concrete and
doable tonight.

"Home" is never asserted in the abstract. It is proved by a person
acting: Dad steals the crispiest potato under the transparent excuse
of checking it, then checks six more. That small theft is both the
humour and the consequence the line ends on — the potatoes are so
good the quality-control story collapses immediately.
"""

import os
import stat
from pathlib import Path

# One line, at most 200 characters, naming the dish and the trick.
LINE = (
    "Mum's roast potatoes: parboil 8 min, shake rough, roast in "
    "sizzling duck fat at 220\u00b0C for 45 min till glassy-crisp and "
    "fluffy inside\u2014Dad steals the crispiest one 'to check,' "
    "then checks six more."
)


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the gate rules."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line, no newline")
    if len(line) > 200:
        raise ValueError(f"entry line is {len(line)} chars; limit is 200")
    return line


def output_dir() -> Path:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR if set, else /output.

    Falls back to a local ``output/`` folder next to this file when
    /output is not writable (a plain local run outside the harness).
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        if os.access(default, os.W_OK):
            return default
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    line = validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    # Deterministic bytes: UTF-8, no trailing newline, mode 0644.
    target.write_bytes(line.encode("utf-8"))
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)


if __name__ == "__main__":
    main()

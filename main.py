"""Where the GPS Finally Gives Up - make.fun entry.

Writes the GPS's own one-line surrender to <output dir>/entry.txt.
The line is a single plain-text line of at most 200 characters, with
no trailing newline, spoken by the device itself in its flat,
faintly passive-aggressive voice.

The winning line was picked from six candidates by head-to-head
comparison against the judge brief: it is the GPS speaking at the
moment it stops helping (not a description of one), it lands a real
laugh through a small act of betrayal (the device calmly decides
the driver lives at the roundabout now), and it uses a fresh,
specific detail (nine minutes circling a roundabout) instead of the
stale recalculating joke. The gate only accepts UTF-8 text of 1 to
200 characters, so the entry is validated against those bounds
before it is written.
"""

import os
from pathlib import Path

ENTRY = (
    "We have been circling this roundabout for nine minutes. "
    "I have decided you live here now."
)


def validate_entry(text):
    """Check the line against the gate: one line, 1-200 chars."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(output_dir):
    """Write the line as one line with no trailing newline."""
    validate_entry(ENTRY)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    return entry_path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()

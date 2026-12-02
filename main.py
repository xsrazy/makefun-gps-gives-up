"""Write the winning GPS one-liner to entry.txt.

Python 3.13 standard library only. No network access.
Reads MAKEFUN_OUTPUT_DIR (default /output) and writes entry.txt
as a single line with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "We have been circling this roundabout for nine minutes. I have decided you live here now."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1 to 200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

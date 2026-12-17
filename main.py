"""One bug-report subject line, reporter clearly at fault.

The complaint opens like a genuine ticket; the second half
quietly confesses that the reporter ordered the very thing
being reported. The quoted setting at the end is the turn.
"""

import os
from pathlib import Path

COMPLAINT = "Bug: calendar deleted our anniversary reminder"
CONFESSION = "after I set it to 'never remind me again'"
MAX_CHARS = 200


def subject_line():
    line = f"{COMPLAINT} {CONFESSION}"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert line.startswith("Bug:") and line.endswith("again'")
    return line


def main():
    folder = next(
        (os.environ[name] for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
         if os.environ.get(name)),
        "/output",
    )
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(subject_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

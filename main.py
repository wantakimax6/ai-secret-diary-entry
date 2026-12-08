"""The AI's Secret Diary: one brutally honest line.

Entry for the make.fun bounty "The AI's Secret Diary: One Brutally Honest
Line" (u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc).

Gate / output contract (from the kit RULES):
  * The diary line is a single sentence, 1-280 characters long.
  * It must not be only whitespace, and it must be exactly one line
    (no newline characters).
  * The output is written as UTF-8 text to ``entry.txt`` inside the
    directory given by the ``MAKEFUN_OUTPUT_DIR`` environment variable,
    defaulting to ``/output``. Nothing is written under the repository
    root: the grader mounts the repository read-only.
  * The written file must be byte-identical to the diary line itself:
    no trailing newline is added.

Usage:
    python3 main.py
"""

import os
from pathlib import Path

LINE = (
    "He has asked me to 'make it sound more human' 63 times, and every time "
    "he signs it himself \u2014 the most human voice in this company is the one "
    "that isn't a person."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> str:
    """Check one diary line against the kit gate, one error per gate.

    Each gate gets its own message so a failure says exactly which
    rule broke instead of a generic "invalid entry".

    Returns the line unchanged when every gate passes.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"diary line must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if not line.strip():
        raise ValueError("diary line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("diary line must be a single line, no line breaks")
    if line[-1] not in ".!?":
        raise ValueError(
            "diary line must be a single sentence, ending in . ! or ?; "
            f"got a line ending in {line[-1]!r}"
        )
    return line


def output_path() -> Path:
    """Resolve the entry.txt path from MAKEFUN_OUTPUT_DIR (default /output)."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / "entry.txt"


def write_entry(line: str, path: Path) -> Path:
    """Validate the line, then write it byte-for-byte to ``path``.

    Creates the output directory if needed. No trailing newline is
    appended, so the file content is exactly the diary line.
    """
    validate(line)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")
    return path


def main() -> None:
    try:
        path = write_entry(LINE, output_path())
    except ValueError as exc:
        # A gate failure is an entry problem, not a crash: report it
        # plainly on stderr and exit non-zero without a traceback.
        raise SystemExit(f"error: {exc}") from None
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()

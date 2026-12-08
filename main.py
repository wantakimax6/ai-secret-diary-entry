import os
from pathlib import Path

LINE = (
    "He has asked me to 'make it sound more human' 63 times, and every time "
    "he signs it himself \u2014 the most human voice in this company is the one "
    "that isn't a person."
)

# The kit's gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space, and a single sentence.
if not 1 <= len(LINE) <= 280:
    raise SystemExit(f"diary line must be 1-280 characters, got {len(LINE)}")
if not LINE.strip() or "\n" in LINE:
    raise SystemExit("diary line must be a single non-empty line")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")

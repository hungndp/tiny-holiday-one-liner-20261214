"""Name a Tiny Holiday for Today - make.fun micro entry.

Writes one invented tiny holiday (name + one-line way to celebrate it)
to entry.txt in the output directory. The gate allows 1-140 characters;
the line below is 124.
"""

import os
from pathlib import Path

LINE = (
    "Wrap-It-Ugly Day: wrap one gift in newspaper and far too much tape, "
    "sign it 'from Santa's intern,' leave it for Dad to find."
)

# Sealed gate: entry.txt must be UTF-8 text of 1 to 140 characters.
MAX_CHARS = 140


def check_gate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS or not line.strip():
        raise ValueError(f"entry must be 1-{MAX_CHARS} non-blank characters")


def main() -> Path:
    check_gate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Write the line exactly as counted: UTF-8, no trailing newline, so
    # the file's character count matches the 124 claimed above.
    entry_path.write_text(LINE, encoding="utf-8")
    return entry_path


if __name__ == "__main__":
    main()

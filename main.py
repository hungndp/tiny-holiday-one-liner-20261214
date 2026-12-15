"""Tiny Holiday One-Liner — Tupperware Amnesty Day (v3, staged)."""

import os
from pathlib import Path

LINE = (
    "Tupperware Amnesty Day: at 7:20pm, return 6 borrowed tubs to "
    "Mrs. Nguyen, lids mismatched, and watch her match every lid."
)


def validate_gate(line: str) -> str:
    """Enforce the verified RULES gate: 1-140 characters, single line."""
    assert 1 <= len(line) <= 140, f"gate failed: {len(line)} chars"
    assert "\n" not in line and line == line.strip()
    return line


def resolve_output_dir() -> Path:
    """Honor MAKEFUN_OUTPUT_DIR; default to the current directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def write_entry(output_dir: Path, line: str) -> Path:
    """Write entry.txt exactly (UTF-8, no trailing newline added)."""
    target = output_dir / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")
    return target


def main() -> None:
    output_dir = resolve_output_dir()
    written = write_entry(output_dir, validate_gate(LINE))
    assert written.read_text(encoding="utf-8") == LINE


if __name__ == "__main__":
    main()

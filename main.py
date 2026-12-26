#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one line, in the battery's own smug voice, to /output/entry.txt
(falling back to a local output/entry.txt when /output is not writable).
Gate: UTF-8 text, 1 to 140 characters, not only white space, one line.
"""

from pathlib import Path

LINE = (
    "That 12% was decorative: I've run on spite since 40%, "
    "through your 3 a.m. doomscroll, and spite just clocked out."
)

MAX_CHARS = 140
# The joke in one breath: the 12% was a lie, spite was the fuel,
# and spite has just clocked out. 113 characters, inside the gate.


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> Path:
    sealed = Path("/output")
    try:
        sealed.mkdir(parents=True, exist_ok=True)
        probe = sealed / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return sealed / "entry.txt"
    except OSError:
        local = Path(__file__).resolve().parent / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    validate(LINE)
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters -> {path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint — make.fun entry for
u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.

Writes the chosen line to /output/entry.txt (no trailing newline: the sealed
gate counts characters) and prints it to stdout. Python 3 stdlib only.
The line is 102 characters: a role reversal — the AI does the whole job in
ten seconds, the human's remaining job is pretending to supervise it.
"""
from pathlib import Path

ENTRY = "My AI coworker does my entire job in ten seconds, then waits politely while I pretend to supervise it."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

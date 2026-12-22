#!/usr/bin/env python3
"""Funniest one-line excuse your printer gave for jamming again.

Writes one line (1-160 characters), in the printer's own
first-person voice, to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt).
"""
import os
from pathlib import Path

LINE = (
    "i printed the first 9 pages fine, then i saw "
    "'final_FINAL_v3' at 2:17 a.m. and somebody in this room "
    "had to be stopped"
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-160")
    if "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("entry has to stay one clean line")
    if LINE[0] in "\"'" and LINE[-1] == LINE[0]:
        raise SystemExit("no quotation marks around the whole line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

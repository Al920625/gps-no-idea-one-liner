#!/usr/bin/env python3
"""Entri make.fun: The GPS Has No Idea Where You Are.

Program menulis satu baris ke /output/entry.txt.
Dijaga <=160 karakter (batas paling ketat yang pernah terverifikasi
di bounty sejenis).
"""

from pathlib import Path

LINE = "Recalculating: I know exactly where you are, I just have no idea how you ended up there."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

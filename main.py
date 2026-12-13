#!/usr/bin/env python3
"""Write one honest wallet line to /output/entry.txt (make.fun program/v1)."""

from pathlib import Path

LINE = (
    "I'm the wallet: $940 at 9:04 yesterday; by 9:17, $720 rent, $118 "
    "insurance, Dimas's $60 'till Friday' from March, and $38 of pharmacy "
    "cat litter left me guarding three coins and 212 points."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

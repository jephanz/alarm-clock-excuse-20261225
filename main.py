"""Alarm clock excuse entry for make.fun.

Writes exactly one funny line (<=160 characters) in the voice of an
alarm clock explaining why it did not wake its owner.
"""

import os

LINE = (
    "I was set for 7 PM, not 7 AM — I'm not late, I'm early for a "
    "dinner you never planned, and you owe me an apology for blaming me."
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

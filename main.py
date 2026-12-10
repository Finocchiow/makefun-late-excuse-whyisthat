#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

One line, 115 of 120 characters: a specific culprit (a 6-year-old),
specific stakes (the car keys), and a concrete visual twist (the
teacher's photo of the keys beside the sandwich). The excuse is
believable, instantly pictured, and closed by evidence rather than
by a punchline.
"""

import os

LINE = (
    "Sorry I'm late: my 6-year-old hid my keys in her lunchbox; "
    "her teacher just texted a photo of them by her sandwich."
)


def check(text):
    assert len(text) == 115, len(text)
    assert len(text) <= 120
    assert "\n" not in text
    assert "6-year-old" in text
    assert "lunchbox" in text
    assert "sandwich" in text
    return text


def main():
    line = check(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-line Yelp review, written by the packet of instant noodles."""

import os

LINE = (
    "★★☆☆☆ Boiled at 2:07am, seasoning torn open with his teeth "
    "because his hands never left the keyboard, deadline at nine: "
    "I was ready in three minutes; he's been 'almost done' since "
    "midnight."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

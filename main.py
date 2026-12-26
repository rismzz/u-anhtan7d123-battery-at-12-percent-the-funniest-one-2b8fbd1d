#!/usr/bin/env python3
"""Write the battery's one-line excuse to /output/entry.txt."""

import os

LINE = "I had 12% left — exactly enough to resign before your next 3 a.m. 'just checking' on your ex."


def main() -> None:
    # Gate self-check: UTF-8, 1-140 characters, one non-blank line, on topic.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE and "\r" not in LINE
    assert "12%" in LINE
    LINE.encode("utf-8").decode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — writes one single-line
excuse (1-120 chars) about stopping to help a man carry a piano up three
flights of stairs, only to learn he lives on the ground floor: a good deed,
a concrete object, and a twist that reframes the whole effort as pointless.
"""
import os
import sys

LINE = ("I stopped to help a man carry a piano up three flights of stairs. "
        "He lives on the ground floor.")


def validate(line):
    """Gate the excuse the way the sealed scorer does: one line, 1-120
    chars, UTF-8, not only whitespace."""
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if len(line) < 1 or len(line) > 120:
        return "line must be 1-120 chars, got %d" % len(line)
    if not line.strip():
        return "line must not be only whitespace"
    if line != line.strip():
        return "line must not start or end with whitespace"
    return None


def main():
    problem = validate(LINE)
    if problem is not None:
        sys.exit(problem)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %d chars / %d bytes to /output/entry.txt"
          % (len(LINE), len(LINE.encode("utf-8"))))
    if "--self-test" in sys.argv:
        with open("/output/entry.txt", "rb") as f:
            raw = f.read()
        data = raw.decode("utf-8")
        assert data == LINE, "entry.txt differs from LINE"
        assert "\n" not in data and "\r" not in data, "entry.txt is not one line"
        assert 1 <= len(data) <= 120, "entry.txt length out of gate"
        assert data.strip(), "entry.txt is only whitespace"
        assert not raw.endswith(b"\n"), "entry.txt has a trailing newline"
        assert "  " not in data, "entry.txt contains a double space"
        print("self-test OK: %d chars / %d bytes, one line, UTF-8"
              % (len(data), len(data.encode("utf-8"))))


if __name__ == "__main__":
    main()

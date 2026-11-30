#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — writes one original
programmer joke to /output/entry.txt.

The joke is a three-beat micro-story in a developer's own voice: the bug
got fixed by deleting the feature, the tests passed, and the manager
called it refactoring. The laugh lands on the last word.
"""
import os

LINE = "I fixed the bug by deleting the feature. The tests passed. My manager called it refactoring."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate mirrors the sealed scorer: 1-140 chars of UTF-8 text, not only
    # whitespace, and a single line — no embedded newline or control char.
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert all(ord(ch) >= 32 for ch in text), "no control chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: the bytes on disk must be exactly the gated line, so a
    # stray newline or encoding slip can never reach the sealed scorer.
    with open(path, "rb") as f:
        on_disk = f.read().decode("utf-8")
    assert on_disk == text, "entry.txt on disk differs from gated line"
    assert 1 <= len(on_disk) <= 140
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

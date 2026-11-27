#!/usr/bin/env python3
"""One Word for the Boss — writes a single word describing the boss.

The word: Micromanaging. Fourteen characters, one word, no caption needed.
It lands on its own: the boss who has to approve the font size of your
email signature. Funny, true, fresh, and it travels to any workplace.
"""
import os
import stat

WORD = "Micromanaging"

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    text = WORD.strip()
    assert text, "word must not be empty"
    assert " " not in text, "entry must be exactly one word"
    assert text.isalpha(), "word must be letters only, no digits or punctuation"
    assert len(text.split()) == 1, "entry must be a single token"
    assert 1 <= len(text) <= 30, "word must be 1-30 characters"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    assert mode == 0o644, f"output must be 0644, got {oct(mode)}"
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "read-back mismatch"
    assert len(back.encode("utf-8")) == len(text.encode("utf-8"))
    assert not back.endswith("\n"), "entry must have no trailing newline"
    assert os.path.getsize(OUT_PATH) == len(text.encode("utf-8")), (
        "file size must equal the word's UTF-8 byte length"
    )
    print(f"wrote {len(text)}-character word to {OUT_PATH}")


if __name__ == "__main__":
    main()

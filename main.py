#!/usr/bin/env python3
"""One Word for the Boss — writes a single word describing the boss.

The word is the whole entry: one token, no spaces, no explanation.
"""

from pathlib import Path

TARGET_FILE = Path("/output") / "entry.txt"
ENTRY_WORD = "Unbothered"
MAX_CHARS = 30


def tidy_word(word: str) -> str:
    """Return the entry as exactly one clean word, or raise."""
    cleaned = word.strip()
    if not cleaned:
        raise ValueError("entry word must not be blank")
    if any(ch.isspace() for ch in cleaned):
        raise ValueError("entry must be a single word with no spaces")
    if not cleaned.isalpha():
        # A word describing the boss, not a number, a symbol or a code.
        raise ValueError("entry must be letters only")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters")
    return cleaned


def publish_word() -> str:
    """Write the word to the target file and verify it by reading it back."""
    word = tidy_word(ENTRY_WORD)
    TARGET_FILE.parent.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_text(word + "\n", encoding="utf-8")

    # Read-back verification: the file must hold exactly one line, the word.
    read_back = TARGET_FILE.read_text(encoding="utf-8")
    lines = read_back.splitlines()
    if len(lines) != 1 or lines[0] != word:
        raise ValueError(f"read-back mismatch: {read_back!r} != {word!r}")
    if len(read_back.strip()) > MAX_CHARS:
        raise ValueError("entry exceeds the character limit")
    return word


if __name__ == "__main__":
    published = publish_word()
    print(f"Wrote one word to {TARGET_FILE}: {published!r}")

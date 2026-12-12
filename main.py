#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line — make.fun entry.

Writes one funny sentence (about twenty-five words) to
/output/entry.txt: the commit message an AI agent leaves after a
refactor nobody asked for — cheerful, certain, slightly alarming.
"""

import os

ENTRY = (
    "refactor: replaced the billing module's nine helpful helpers "
    "with one confident function, deleted 412 lines nobody owned, "
    "and renamed the survivors so future me feels supervised."
)

# Brief gate: one sentence of about twenty-five words.
MIN_CHARS = 1
MAX_CHARS = 280
MIN_WORDS = 20
MAX_WORDS = 30


def validate(text: str) -> None:
    """Gate: UTF-8 text, 1-280 chars, not only whitespace, a single
    line, one sentence of about twenty-five words."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    words = len(text.split())
    if not (MIN_WORDS <= words <= MAX_WORDS):
        raise ValueError(f"entry must be about 25 words, got {words}")
    if not text.startswith("refactor:"):
        raise ValueError("entry must read like a commit message")
    if not text.endswith("."):
        raise ValueError("entry must be one complete sentence")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
